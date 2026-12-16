"""Replay historical parking counts with the LabQuiet formula. Python 3.9+.
Input: Stolfi (2017), Parking Birmingham, doi:10.24432/C51K5Z.
Use --site SITE to emit only the selected CSV. No local writes.
"""
import argparse
import csv
import hashlib
import io
import urllib.request
from collections import defaultdict
from datetime import datetime, timedelta
from fractions import Fraction
from pathlib import Path
from statistics import mean
from zipfile import ZipFile

URL = 'https://archive.ics.uci.edu/static/public/482/parking+birmingham.zip'
SHA = 'af7d1b1b5bb85aa6cbf0e5212d06e76470a7fbe6c42c86ea01bf4c36d3a56ad8'


def locations(raw):
    if hashlib.sha256(raw).hexdigest() != SHA:
        raise ValueError('Source changed. Review the archive before comparing results.')
    with ZipFile(io.BytesIO(raw)) as archive:
        table = csv.reader(io.StringIO(archive.read('dataset.csv').decode()))
    next(table)
    sites = defaultdict(list)
    for name, capacity, used, timestamp in table:
        sites[name].append((datetime.fromisoformat(timestamp), int(capacity), int(used)))
    for name, rows in sorted(sites.items()):
        caps = {c for _, c, _ in rows}
        if len(caps) != 1 or not 1 <= min(caps) <= 500:
            continue
        chosen = {}
        for t, c, used in rows:
            if t.weekday() >= 5 or not 0 <= used <= c:
                continue
            for hour in [9, 11, 13, 15]:
                distance = abs((t - t.replace(hour=hour, minute=0, second=0)).total_seconds())
                if distance <= 600:
                    key = t.date(), hour
                    candidate = distance, t, used
                    if key not in chosen or candidate < chosen[key]:
                        chosen[key] = candidate
        yield name, min(caps), sorted((d, h, x[2]) for (d, h), x in chosen.items())


def errors(rows):
    for day, hour, actual in rows:
        monday = day - timedelta(days=day.weekday())
        past = [(d, v) for d, h, v in rows if d < monday and h == hour]
        slot = [v for d, v in past if d.weekday() == day.weekday()]
        if len(slot) < 3:
            continue
        hourly = Fraction(sum(v for _, v in past), len(past))
        estimate = (sum(slot) + 2 * hourly) / (len(slot) + 2)
        predictions = estimate, hourly, Fraction(sum(slot), len(slot)), slot[-1]
        yield [abs(p - actual) for p in predictions]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path, help='Use a local UCI ZIP offline')
    parser.add_argument('--site', help='Print one eligible site as LabQuiet CSV')
    args = parser.parse_args()
    if args.archive:
        raw = args.archive.read_bytes()
    else:
        with urllib.request.urlopen(URL, timeout=30) as response:
            raw = response.read(500000)
    normalized = []
    total = 0
    if not args.site:
        print('site capacity scored pooled hourly weekday_hour last')
    for name, capacity, rows in locations(raw):
        scored = list(errors(rows))
        if not scored:
            continue
        if args.site:
            if name == args.site:
                print('date,hour,occupied,capacity')
                for day, hour, used in rows:
                    print(day, hour, used, capacity, sep=',')
                return
            continue
        values = [mean(col) for col in zip(*scored)]
        normalized.append([100 * v / capacity for v in values])
        total += len(scored)
        print(name, capacity, len(scored), *(f'{float(v):.3f}' for v in values))
    if args.site:
        parser.error('Unknown or ineligible site')
    print('Equal-site MAE (% of capacity)', total,
          *(f'{float(mean(col)):.3f}' for col in zip(*normalized)))


if __name__ == '__main__':
    main()
