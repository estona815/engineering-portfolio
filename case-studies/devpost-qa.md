# 권준 · Devpost 프로젝트 검증 사례

[포트폴리오 홈](../README.md) · [전체 프로젝트](../docs/PROJECT_INDEX.md) · 2026년 12월 17일 기준

**같은 강의실을 두 번 확인하게 되는 오류부터, 실험 조건 하나로 설계 순위가 바뀌는 경우까지.** 아래 열한 예시는 설치나 로그인 없이 브라우저에서 재현할 수 있습니다. 수상 내역은 별도로 표시했습니다.

## 후원사상 2건

| 프로젝트 | 해결하려는 문제 | Devpost 수상 통지와 대회별 명단 |
| --- | --- | --- |
| [SlipSort](https://devpost.com/software/slipsort) | 예약 안내문에서 읽은 일정과 원문을 대조하고 확인한 내용만 캘린더용으로 내보냅니다. | [DSH Hacks V2](https://dsh-hacks-v2.devpost.com/project-gallery) · **Tin Computer Growth Plan** · 최대 100개 적격 팀 대상 |
| [VisitWeave](https://devpost.com/software/visitweave) | 방문 전 작성한 질문에 근거가 된 메모를 연결해 사용자가 직접 확인하고 고칠 수 있게 합니다. | [UnivaBio](https://univabio.devpost.com/project-gallery) · **Tin Computer Growth Credits (TOP 100 PROJECTS)** |

두 상 모두 서비스 크레딧을 제공하는 비현금 후원사상입니다. 지급 여부는 확인되지 않았습니다.

[SlipSort 수상 후 실험](slipsort.md)에서 예약과 출입구의 변경 안내를 비교하고 세 버전의 판정을 재현할 수 있습니다.

<a id="demo-checks"></a>
## 열한 사례를 한 번에 확인하기

| 앱 | 재현할 동작 | 기대 결과 |
|---|---|---|
| [Shiftleaf](https://estona815.github.io/shiftleaf/) | 기본 카드의 Done, next를 더블클릭 | 한 단계만 완료되고 출발 시각에 초점 유지 |
| [QueueCast](https://estona815.github.io/queuecast/#pilot) | 뉴욕 210명 배치에서 인계 주기 비교 | 전면 변경 시 시간당 인계 조건에서는 분기 1,644건 감소, 자정 인계에서는 452건 증가 |
| [InkBridge](https://estona815.github.io/inkbridge/compare.html#uncertain) | 두 번째 긁힘 비율을 0~100%에서 0~25%로 제한 | 최선과의 최대 격차가 가장 작은 배치가 41·53·55에서 52·53·55로 변경 |
| [PairProbe](https://estona815.github.io/pairprobe-constructed-2026/cards.html#fixed) | 3번 답을 0.07에서 0.7로 수정 | 자릿값 풀이의 3번 불일치 안내가 사라짐 |
| [DecayBench](https://estona815.github.io/decaybench/gap.html) | 15분에 유지율 73.53%, 73.55%, 73.58% 비교 | 가운데 값만 불가능 |
| [PinMirror](https://estona815.github.io/pinmirror/) | 비교 기록에서 불일치 개수만 변경 | 저장된 행과 맞지 않는다는 경고 |
| [MotifMargin](https://estona815.github.io/motifmargin/) | 높이 150cm, 원단 길이 351.94cm 입력 | 표본은 모두 통과하지만 전체 구간에서 0.06cm 부족 |
| [Pulse Interval Lab](https://estona815.github.io/pulse-interval-lab/area.html) | 첫 격자를 5µs 이동 | 조건을 만족하는 점의 비율이 60%에서 40%로 변해도 면적 비율은 45.07% 유지 |
| [CrateFair](https://estona815.github.io/cratefair-genhacks-2026/packing.html) | 67%, es, 수준 4에서 기부 수량을 1권에서 2권으로 변경 | 최소 이동 1권에서 3권으로 증가, 포장 명세 유지 |
| [Repeat Window](https://estona815.github.io/repeat-window/) | Pulse + Pad에서 누적 시간 제한을 켜고 WAV 저장 | 64회 반복 오차가 42.67ms에서 8ms로 감소하고 19,197프레임 저장 |
| [Facade Ray](https://estona815.github.io/facade-ray/) | 차광막을 3.90m로 설정하고 먼 지점의 경계 광선을 재현 | 반올림한 각도와 원래 각도의 판정 차이 확인 |

[실행 스크립트](../scripts/demo_checks.py)는 [고정 버전 목록](../scripts/demo_assets.json)에 지정한 공개 파일 34개를 GitHub에서 받고 SHA-256을 대조합니다. 브라우저는 검증된 파일을 메모리에서 읽습니다. 버전이나 내용이 바뀌어 검증에 실패하면 실행을 중단합니다. 위 링크는 이후 갱신될 수 있습니다.

```sh
python3 -m pip install playwright==1.60.0
python3 -m playwright install chromium webkit
python3 -B scripts/demo_checks.py --webkit
```

현재 배포 파일까지 대조하려면 마지막 명령에 `--compare-live`를 추가합니다. 내용이 달라진 파일이 있으면 주소를 출력하고 실패로 종료합니다. 이때도 동작 검사는 고정 버전으로 실행합니다.

Chromium만 설치했다면 마지막 명령에서 `--webkit`을 빼면 됩니다. 기존 11개 사례와 아래 5개 추가 동작을 검사합니다. 실제 사용자 효과와 수상 여부는 이 검사로 판단할 수 없습니다.

<a id="extensions"></a>
## 추가 데모 5개

| 실행 화면 | 해 볼 일 | 확인할 결과 |
|---|---|---|
| [InkBridge](https://estona815.github.io/inkbridge/current.html) | Scratch 65 + 66 선택 | B(52, 53, 55)의 전류 유지율은 47.2%에서 100%로 오르고 대안(Alternative, 52, 53, 66)은 99.2%에서 48.7%로 하락 |
| [DecayBench](https://estona815.github.io/decaybench/continuous.html) | Try 20 선택 | 온도를 연속값으로 두면 유지율 범위의 폭이 16분의 8.987%p에서 20분의 8.836%p로 감소 |
| [PinMirror](https://estona815.github.io/pinmirror/missing.html) | 추천 위치 B2에서 6 → 6 선택 | 다른 라벨이 비어 있어도 개수를 확정할 수 있다는 안내 표시 |
| [MotifMargin](https://estona815.github.io/motifmargin/placement.html) | 첫 무늬 위치를 14cm에서 8.76cm로 조정 | 재단 끝이 346.76cm에서 320.00cm로 이동해 340cm 원단에 들어옴 |
| [Repeat Window](https://estona815.github.io/repeat-window/listen.html) | 제한 모드에서 Start listening → A → Stop | 재생 기록 초기화 후 X 응답 버튼 두 개가 모두 잠김 |

InkBridge는 고정 전압과 동일한 연결 저항을 가정합니다. 냉각과 재단 수치는 예시 입력으로 계산했습니다. Repeat Window는 재생 제어와 샘플 수만 검사하며 청취자의 구별 능력은 측정하지 않았습니다.

## 1. Shiftleaf · 공백 하나로 완료한 단계가 사라지는 문제

[실행하기](https://estona815.github.io/shiftleaf/) · [검증한 코드](https://github.com/estona815/shiftleaf/tree/c808c5ee0128a959a192c586502d93c998ceed42) · [출품 설명](https://devpost.com/software/shiftleaf)

수업 변경 안내를 체크리스트로 만드는 도구입니다. 방 이름을 비교할 때는 공백을 정리했지만, 완료 여부를 복원할 때는 원문을 그대로 비교해 같은 방을 다시 확인하라고 안내했습니다.

1. 기본 예시에서 **Done, next**를 눌러 방 확인을 마칩니다.
2. **Edit plans**에서 변경 후 강의실 Library 104의 두 단어 사이에 공백을 하나 더 넣고 **Make my card**를 누릅니다.
3. **Leave by 09:25**가 유지됩니다. 이번에는 104를 105로 바꿉니다. **Find Library 105**부터 다시 시작합니다.

같은 방인지 판정할 때와 진행 상태를 복원할 때 동일한 공백 및 유니코드 정규화 규칙을 사용합니다. Chromium과 WebKit에서 확인했으며 실제 학생의 시간 절감 효과는 측정하지 않았습니다.

### 오류 목록에서 바로 수정하기

과목명에 66자를 입력하고 변경된 강의실에 보이지 않는 구분 문자를 넣으면, 이전에는 두 항목 모두 “Check the text”로 표시됐습니다. 이제 목록에 과목명 길이 제한과 숨은 문자의 위치가 각각 표시됩니다. 항목을 선택하면 그 입력란으로 이동합니다. [키보드 재현 코드](https://github.com/estona815/shiftleaf/blob/adaf719e79d07ff39ccda40a454bf0621ae2b13a/error_summary.py)는 360px와 1280px에서 수정 후 카드 저장까지 확인합니다. macOS WebKit에서는 버튼 이동에 Option+Tab을 사용했습니다. 실제 화면 낭독기 사용성은 별도 검증이 필요합니다.

<a id="clock-replay"></a>
### 출발 시각 오류를 두 버전에서 재현하기

같은 강의실 확인을 마친 상태에서 이동 시간을 바꿔 봅니다. 두 브라우저의 숫자 입력란은 정수에 아주 가까운 소수를 허용했습니다. 이 값을 그대로 09시 40분에서 빼자 시각에 소수점이 남았습니다.

| 확인할 동작 | 관찰한 결과 |
| --- | --- |
| [수정 전](https://github.com/estona815/shiftleaf/blob/2ded2939e043699f91dd581fc4e9b4cc04c3d77c/index.html)에 `15.000000001`분 입력 | `Leave by 09:24.99999999900001` 표시 |
| [수정 후](https://github.com/estona815/shiftleaf/blob/5594eec23e61107f1a30e9a35b429f6ef30f66db/index.html)에 같은 값 입력 | 입력을 보존하고 오류 목록에서 해당 필드로 이동 |
| `15.0`으로 정정 | 강의실 확인을 유지하고 `Leave by 09:25` 표시 |
| 수업 00시 10분, 이동 25분 | 전날 23시 45분이라고 안내 |

입력 문자열에서 소수점과 지수의 위치를 함께 검사합니다. 계산하기 전에 소수부가 사라지는 경우도 있어 숫자로 변환한 결과만으로는 부족합니다.

#### Run the regression

Python 3와 가상 환경을 준비한 뒤 포트폴리오 루트에서 실행합니다. 처음 설치할 때 브라우저 다운로드가 필요합니다.

```sh
python3 -m pip install playwright==1.60.0
python3 -m playwright install chromium
python3 -B scripts/shiftleaf_regression.py
```

For WebKit, also run `python3 -m playwright install webkit` and append `--webkit` to the test command. The test downloads only the two pinned source pages, verifies their hashes and disables browser networking. It exits with an error if the original defect cannot be reproduced or the corrected flow fails.

[테스트 코드](../scripts/shiftleaf_regression.py) · [수정 내역](https://github.com/estona815/shiftleaf/compare/2ded2939e043699f91dd581fc4e9b4cc04c3d77c...5594eec23e61107f1a30e9a35b429f6ef30f66db)

<a id="touch-replay"></a>
### 터치 두 번에 두 단계가 사라지는 오류

강의실 위치를 확인한 뒤 출발 시각을 읽으려는 상황입니다. 첫 단계의 완료 버튼을 같은 자리에서 빠르게 두 번 누르면 WebKit 26.4에서 출발 안내가 사라지고 모든 항목이 완료로 표시됐습니다. 마우스 더블클릭 테스트만으로는 이 오류가 드러나지 않았습니다.

| 같은 화면 좌표에 두 번 탭 | 수정 전 | 수정 후 |
| --- | --- | --- |
| Chromium 148 | Leave by 09:25 | Leave by 09:25 |
| WebKit 26.4 | All checked. | Leave by 09:25 |

두 번째 클릭에서 WebKit이 보고한 클릭 횟수는 1이었습니다. 수정본은 터치 시작 좌표와 시각을 비교합니다. 체크리스트에서 300ms 미만의 간격으로 16 CSS 픽셀 이내를 다시 누르면 한 번으로 처리합니다. 의도적으로 빠르게 누른 경우에도 다음 단계를 진행하려면 한 번 더 눌러야 할 수 있습니다.

[수정 전후 코드](https://github.com/estona815/shiftleaf/compare/6265e05b525886252f2c6f7f028fbb09ad2fb58c...3186c37ecd53704fe41021b1f63b622af7ef64e2) · [재현 스크립트](../scripts/touch_replay.py)

위에서 설치한 두 브라우저로 저장소 루트에서 `python3 -B scripts/touch_replay.py`를 실행합니다. 스크립트는 두 버전의 파일 해시를 확인하고 320·390·820px 화면에서 같은 위치를 연속으로 누릅니다. 첫 동작 뒤 버튼이 움직일 수 있어 두 번째 탭에도 첫 좌표를 사용합니다. 수정본에서는 출발 시각에 초점이 남는지, 400ms 뒤 다시 누르면 완료되는지, Enter와 Space로 되돌릴 수 있는지 확인합니다. Playwright가 터치 입력을 모사했으며 실기기와 보조공학 기기에서는 검증하지 않았습니다.

## 2. QueueCast · 근무시간이 다른 배치안을 공정하게 비교하기

[실행하기](https://estona815.github.io/queuecast/) · [검증한 코드](https://github.com/estona815/queuecast/tree/6207961bc0f36813812d60edb57083fc850e374c) · [출품 설명](https://devpost.com/software/queuecast)

뉴욕의 2025년 4분기, 210명 예시에서 **What happened when 01:00 occurred twice?**를 열고 **Split evenly**를 선택합니다. 서머타임 종료로 두 번 나타난 새벽 1시의 요청 796건을 398건씩 나눴다고 가정합니다.

| 두 번째 1시의 근무 인원 | 기준 배치 | 대안 배치 | 대안의 분기 처리 용량 초과 건수 감소 |
| --- | ---: | ---: | ---: |
| 첫 근무조 전원 연장 | 28명 | 30명 | 1,668건 |
| 같은 인원만 연장 | 28명 | 28명 | 1,644건 |

두 결과의 차이인 24건은 모형에서 추가로 일한 두 사람이 한 시간에 12건씩 처리한 양과 같습니다. [뉴욕시 공개 데이터](https://data.cityofnewyork.us/d/erm2-nwe9)는 요청 집계를 제공합니다. 시간별 분할과 인력 배치는 가정이며 실제 대기시간이나 비용 절감은 측정하지 않았습니다.

**평가에서 하루를 빼는 것과 그날의 기록 없이 근무표를 다시 짜는 것은 결과가 같을까요?** [한 명만 바꾸는 실험](https://github.com/estona815/queuecast/tree/e72e14461db3e2af9bd785de2502ec9841b8aa18)에서 **At midnight**를 고르고 **Does the midnight result depend on one clock change?**를 엽니다. 11월 2일을 뺀 같은 91일을 비교합니다. 원래 근무표에서는 13건 줄지만 이후 여섯 일요일을 다시 계산하면 57건 늘어납니다. 12월 7일과 14일이 각각 36건과 34건의 차이를 만듭니다. 하루 전체를 교체했으므로 시계 변경만의 영향은 분리할 수 없습니다.

## 3. InkBridge · 같은 손상을 짝지어 설계 순위가 바뀌는 이유 찾기

[실험 열기](https://estona815.github.io/inkbridge/compare.html#twice) · [검증한 코드](https://github.com/estona815/inkbridge/tree/7ad74c6cd7e7ceb7250ea1ced40ea29b92fb6259) · [출품 설명](https://devpost.com/software/inkbridge)

같은 면적을 인쇄한 두 배치 A와 B에 같은 위치의 흠집 두 개를 적용합니다. **All four sites printed on A, B and C**를 선택하고 **Only A breaks**와 **Only B breaks**의 사례를 비교합니다.

| 비교 범위 | A만 단절 | B만 단절 |
| --- | ---: | ---: |
| 공통 인쇄 위치 376건 | 36 | 20 |
| 흠집 하나로도 끊기는 사례를 세 배치에서 함께 제외한 331건 | 5 | 20 |

제외된 45건 중 31건은 A만 끊겼고 14건은 두 배치가 모두 끊겼습니다. 그래서 두 흠집이 함께 있어야 끊기는 경우로 한정하면 순위가 바뀝니다. 슬라이더로 각 위치를 다시 확인할 수 있습니다. 합성 격자의 연결성만 비교했으며 실제 소재의 내구성은 시험하지 않았습니다.

## 4. PairProbe · 같은 답안에서 질문 하나로 두 해석 구별하기

[실험 열기](https://estona815.github.io/pairprobe-constructed-2026/cards.html#errors) · [검증 코드](https://github.com/estona815/pairprobe-constructed-2026/blob/c92f044bfce00b600dd643f4ffa3034355da5271/fresh.py) · [출품 설명](https://devpost.com/software/pairprobe)

소수 비교 답안 여섯 개 중 하나가 빠지고, 나머지 중 최대 하나가 잘못 기록됐다고 가정합니다. 학생이 자릿값을 이해했는지, 소수점 아래 숫자를 거꾸로 읽었는지 구별하려면 무엇을 물어야 할까요?

1. **Place value**에서 **Use correct taps**를 누릅니다. 6번 답을 **0.05**로 바꾸고 2번 카드를 제외합니다. 두 풀이 모두 기록과 한 번씩 어긋납니다.
2. **Always ask 0.0 vs 0.00**을 고르고 **Equal**을 누릅니다. 두 풀이 모두 같은 답을 예측하므로 어느 쪽인지 알 수 없습니다.
3. **Choose for these two rules**로 바꾸면 0.4와 0.04를 비교합니다. **0.4**를 누르면 자릿값 풀이만 남습니다. **Equal**을 누르면 두 풀이 모두 맞지 않습니다. 원래 답안은 그대로입니다.

다섯 가지 풀이로 합성 답안 1,458개를 검사했습니다. 두 풀이가 남은 24개 중 가장 좋은 고정 질문은 18개를 구별했고, 남은 풀이에 따라 질문을 고르면 24개 모두 구별했습니다. **빠진 문제를 다시 물어도 24개 모두 구별됩니다.** 새 질문의 장점은 다른 숫자로 확인할 수 있다는 점입니다. 실제 수업에서의 학습 효과는 측정하지 않았습니다.

[실험 ZIP](https://github.com/estona815/pairprobe-constructed-2026/archive/c92f044bfce00b600dd643f4ffa3034355da5271.zip)을 풀고 `python3 -B fresh.py`를 실행하면 994개 질문을 비교한 결과가 나옵니다.

추가 질문이 어려울 때는 [8문항 인쇄 실험](https://estona815.github.io/pairprobe-constructed-2026/cards.html#fixed)을 엽니다. 2번이 비어 있고 3번이 잘못 기록된 예시입니다. 7번까지는 두 풀이가 맞지만 8번에서 0.4를 선택하면 자릿값 풀이만 남습니다. 각 규칙을 일관되게 적용하고 누락과 오기록이 각각 하나 이하일 때의 결과입니다. [검증한 버전](https://github.com/estona815/pairprobe-constructed-2026/blob/416b8d913a8d7698b165f02ad667768ca531549a/cards.html)

## 5. DecayBench · 범위 안의 값이 불가능한 경우

[실험 열기](https://estona815.github.io/decaybench/gap.html) · [출품 설명](https://devpost.com/software/decaybench)

온도계가 시작 시 80°C, 2분에 55°C, 15분에 31°C를 표시했다고 가정합니다. 실내와 시료의 온도 차이가 매분 얼마나 남는지 비교합니다.

1. **73.53%**에서는 실내 온도 30°C, **73.58%**에서는 29°C가 관측값을 설명합니다.
2. 중간값 **73.55%**에서는 가능한 조합이 없습니다. 30°C 방에서는 2분 값이 너무 높고 29°C 방에서는 15분 값이 너무 낮습니다.
3. **73.58%**를 유지하고 **16 min**을 누르면 29°C 조건도 사라집니다.

시작 온도와 실내 온도에 정수만 허용한 모의실험입니다. 양 끝값만 기록하면 중간의 빈 구간을 놓치므로 양 끝과 그 사이를 함께 검사했습니다.

## 6. PinMirror · 저장한 비교 기록의 내부 모순 찾기

[실험 열기](https://estona815.github.io/pinmirror/) · [출품 설명](https://devpost.com/software/pinmirror)

1. **Clear sketch for my own entry**를 눌러 도면은 123456으로 두고 스케치에 213456을 입력합니다. **Front**를 선택합니다.
2. **Check a saved comparison**에서 **Keep current report**를 누릅니다. 두 자리의 라벨이 뒤바뀌어 불일치가 2건입니다.
3. 저장된 텍스트에서 `Differences: 2`만 `Differences: 0`으로 바꿉니다. 여섯 행에서 다시 계산한 결과와 달라 경고가 나타납니다.

이 검사는 가상 도면의 라벨과 요약 수치가 일치하는지만 확인합니다. 작성자의 관찰 방향이나 파일의 진위는 판정할 수 없습니다.

<a id="fabric"></a>
## 7. MotifMargin · 표본 사이에서 원단이 부족해지는 경우

[실행](https://estona815.github.io/motifmargin/) · [계산식과 재현 코드](https://github.com/estona815/motifmargin/tree/97cd7ff488146e7947098bdbd6fd354e04a8ce17#a-repeat-between-measurements) · [출품 설명](https://devpost.com/software/motifmargin)

1. **Measurements**에서 완성 높이를 150cm로 설정합니다. 위아래 여유는 각각 5cm, 무늬 반복 길이는 32cm로 둡니다.
2. **Edit roll**을 눌러 351.94cm를 입력합니다. 31.90~32.10cm에서 0.01cm 간격으로 고른 21개 값은 전부 통과하지만 전체 구간을 고려하면 0.06cm가 부족합니다.
3. 원단 길이를 352cm로 바꾸면 **Range covered**로 바뀝니다.

왜 그럴까요? 두 입력 눈금 사이인 31.995cm를 가정하면 무늬 다섯 번은 159.975cm로 첫 장의 길이 160cm에 못 미칩니다. 여섯 번 뒤에 두 번째 장을 놓으면 총 351.97cm가 필요합니다. 이 계산은 무늬 간격이 한 롤 안에서 일정하다고 가정합니다.

## 8. Pulse Interval Lab · 표본의 시작점에 따라 바뀌는 다수결

[실행](https://estona815.github.io/pulse-interval-lab/area.html) · [검증한 코드](https://github.com/estona815/pulse-interval-lab/blob/48488fad8278b3861f66b3ac164d413b84eb36fc/area.html) · [출품 설명](https://devpost.com/software/pulse-interval-lab)

**Try +5 µs**를 눌러 첫 번째 시간 격자의 시작점만 옮깁니다. 모형의 임계값을 충족하는 점은 15개 중 9개에서 10개 중 4개로 바뀝니다. 측정값 표시와 조건을 만족하는 영역의 면적 비율은 그대로입니다. **Reset**을 누르면 처음의 9개 점이 다시 표시됩니다.

테스트는 요약 숫자와 그림의 원·사각형 개수를 따로 셉니다. 45.07%는 가능한 시간쌍에 같은 면적 가중치를 적용한 값입니다. 실제 신경 활동을 측정한 확률로 사용할 수 없습니다.

## 9. CrateFair · 책을 한 권 더 받을 때 필요한 재배치

[실행](https://estona815.github.io/cratefair-genhacks-2026/packing.html) · [검증한 코드](https://github.com/estona815/cratefair-genhacks-2026/tree/6a3df271c084919017b7984daf7cb676112a0c17) · [출품 설명](https://devpost.com/software/cratefair)

**What should we ask donors for?**에서 목표를 67%, 언어를 es, 수준을 4로 설정합니다. **How many of this kind could help?**를 열어 **Copies to accept**를 1에서 2로 바꿉니다.

한 권을 받으면 기존 책 한 권만 옮기면 됩니다. 두 권을 받으면 Willow에서 Alder로 두 권을 보내고 Alder에서 Birch로 한 권을 옮겨야 합니다. 자동 검사는 최소 이동 수가 1에서 3으로 바뀌는지, 미리보기가 기존 포장 명세를 그대로 유지하는지 확인합니다. 합성 예시이며 실제 작업 시간이나 이동 거리는 측정하지 않았습니다.

**같은 이동 비용에서 누가 더 받는가** · 목표를 90%, 언어를 en, 수준을 1로 바꾸고 두 권을 선택합니다. 이전에는 두 권 모두 Alder로 갔습니다. 이제 Alder가 3/5에서 4/5가 되면 남은 한 권은 2/3인 Birch로 갑니다. 두 경우 모두 기존 책 이동은 0권입니다. [독립 비교 코드](https://github.com/estona815/cratefair-genhacks-2026/blob/6a3df271c084919017b7984daf7cb676112a0c17/equal_moves.py)는 최소 이동 조건을 만족하는 교실별 배분 수량을 열거해 결과를 대조합니다.

**한 권을 받을 때 두 화면의 안내가 일치하는가** · 단권 안내는 먼저 찾은 교실을 선택했고 수량별 미리보기는 같은 이동 비용에서 충족률이 낮은 교실을 우선했습니다. [두 화면을 비교하는 테스트](https://github.com/estona815/cratefair-genhacks-2026/blob/7dc1de0c0a0f5a9edd177df0b86b6733b57612ce/one_copy.py)에서 한 권을 수용할 수 있는 합성 사례 2,661건 중 수혜 교실이 다른 경우가 334건이었습니다. 두 화면에 같은 배분 규칙을 적용한 뒤 이 사례들에서 불일치가 사라졌습니다.

## 10. Repeat Window · 화면의 시간 차이가 저장된 파일에도 남는가

[실행](https://estona815.github.io/repeat-window/) · [파형 실험](https://github.com/estona815/repeat-window/blob/c4a128003e3308993e5d69be83d880b617d7851b/timing.py)

**Pulse + Pad**를 선택하고 탐색 범위를 ±5ms로 둡니다. 각 설정에서 **Save selected WAV**로 내려받은 파일을 비교합니다. 재생을 시작할 필요는 없습니다.

| 적용한 제한 | 스테레오 프레임 | 64회 연속 반복 후 원본보다 빨라진 시간 |
|---|---:|---:|
| 없음 | 19,184 | 42.67ms |
| 누적 10ms | 19,197 | 8ms |
| 누적 10ms와 채널별 경계 변화 제한 | 19,200 | 0ms |

저장 파일에서 헤더와 실제 오디오 바이트 수를 따로 확인합니다. 24kHz에서 원본보다 3프레임 짧아지면 64회 반복 시 192프레임, 즉 8ms 차이가 납니다. 이 합성 예시에서 시간 차이가 줄어도 한 채널의 경계 변화가 커질 수 있습니다. 음질 선호도는 측정하지 않았습니다.

**다시 저장해도 같은 파일일까?** 방금 저장한 WAV를 열면 처음 500ms가 편집 구간으로 잡힙니다. **Use entire WAV · 0 ms tolerance**를 누르고 다시 저장합니다. [브라우저 재저장 검사](https://github.com/estona815/repeat-window/blob/eacef52630bd74af219fba6e64192de8664d96df/roundtrip.py)에서 위 세 설정의 첫 저장본과 두 번째 저장본은 각각 바이트 단위로 일치했습니다. 측정 대상은 앱이 만든 합성 WAV이며, 외부 파일의 메타데이터는 보존하지 않습니다.

## 11. Facade Ray · 표시용 반올림이 판정을 바꾸는 경우

[실행](https://estona815.github.io/facade-ray/) · [검증한 코드](https://github.com/estona815/facade-ray/tree/3100344aee128445cc25f19debc676322502af89)

**Screen interception**에서 차광막 높이를 3.90m로 바꿉니다. 보행 거리 비교를 열고 **Trace exact far ray**를 누르면 12m 지점에서 유리 상단의 반사광이 눈에 닿습니다. 화면에 보이는 19.29005°를 직접 입력하면 광선이 유리 상단을 벗어납니다.

같은 버튼으로 원래 정밀도를 복원하고 차광막을 4.60m로 조정하면 반사광이 차단됩니다. **Restore start**를 누르면 처음 설정한 거리 8m와 관찰 조건으로 돌아가고 바꾼 차광막 높이는 유지되는지 확인합니다. 이 계산은 단면상의 경로만 다룹니다.

---

**제작과 검증** · 위 열한 사례는 출품 후 검증한 버전을 기준으로 작성했습니다. Codex가 코드와 검증 스크립트, 설명을 생성했습니다. 실행 사이트는 이후 갱신될 수 있어 각 항목에 검증 당시의 커밋을 연결했습니다.
