# LabQuiet · 비교 기준을 바꾸면 예측의 이점은 얼마나 남을까?

[포트폴리오](../README.md) · [공개 앱](https://estona815.github.io/labquiet/) · [검증한 코드](https://github.com/estona815/labquiet/blob/635bd898a9f67e9da10f42275126dd20ea263dcf/index.html) · [재현 스크립트](../scripts/labquiet_replay.py)

LabQuiet는 요일과 시간대별 점유 기록으로 빈자리를 예측한다. 같은 요일의 관측이 적을 때 다른 요일의 정보도 조금 반영한다. 이 방법의 효과를 확인하려고 공개 주차장 기록에 같은 계산을 적용했다.

**가장 큰 차이는 요일을 구분할 때 나타났다.** LabQuiet의 평균 절대 오차는 시간대 평균보다 일곱 곳 모두에서 작았다. 요일과 시간대를 함께 구분하는 단순 평균을 기준으로 바꾸면 세 곳에서만 작았다. 다음 검증에서는 이 단순 평균을 기본 비교 대상으로 삼는다.

| 예측 방법 | 장소별 수용량 대비 평균 절대 오차 |
| --- | ---: |
| LabQuiet | 6.413% |
| 모든 요일의 같은 시간 평균 | 7.210% |
| 같은 요일·시간 평균 | 6.455% |
| 같은 요일·시간의 직전 기록 | 7.146% |

각 장소에서 예측과 실제 점유 대수 차이의 절댓값을 평균하고 해당 장소의 수용량으로 나눴다. 일곱 장소에 같은 가중치를 줬다. 빈자리는 수용량에서 점유 대수를 빼므로 절대 오차가 같다.

## 결과를 직접 확인하는 방법

Python 3.9 이상에서 저장소 루트를 열고 실행한다. 첫 명령은 UCI 원본 ZIP을 메모리에 받아 SHA-256을 확인하고 장소별 오차를 출력한다. 별도 패키지는 필요 없다. ZIP이 있으면 각 명령에 `--archive 파일경로`를 추가해 오프라인으로 실행할 수 있다.

```sh
python3 -B scripts/labquiet_replay.py
python3 -B scripts/labquiet_replay.py --site BHMEURBRD01
```

두 번째 명령의 CSV 출력을 헤더부터 복사해 공개 앱에 붙여넣는다. **Backtest**에서 평가 150건과 오차 17.6, 시간대 기준 23.1을 확인한다. 이 장소에서는 같은 요일·시간 평균의 오차가 17.480칸으로 LabQuiet의 17.618칸보다 작다. 다른 장소를 보려면 첫 명령의 장소 코드를 사용한다.

## 평가 범위

- 원본 35,717행, 30곳 중 앱이 받는 고정 수용량 1~500 조건으로 9곳이 남았다. 점유 대수가 범위를 벗어난 행은 제외했다.
- 평일 9·11·13·15시에서 10분 이내인 가장 가까운 기록을 택했다. 거리가 같으면 이른 기록을 썼다. 빈 시간은 채우지 않았다.
- 예측 대상 주의 월요일 이전 자료만 사용했다. 같은 요일·시간 관측이 3건 이상이어야 평가했다. 평가 가능한 시점이 없는 2곳을 제외하고 7곳의 입력 1,398건에서 동일한 978건을 비교했다.
- LabQuiet는 같은 요일·시간의 점유 대수 합에 모든 요일의 해당 시간 평균 두 건분을 더하고 관측 수에 2를 더한 값으로 나눈다. 이 가중치는 원래 앱 그대로 유지했다.

2016년 버밍엄 주차 기록을 사용한 별도 검증이다. 실제 캠퍼스 좌석 예측 성능이나 학생의 시간 절감 효과는 검증하지 않았다. Devpost 심사본은 변경하지 않았다. OpenAI Codex가 코드 작성, 데이터 대조 및 문서 작성을 지원했다.

Stolfi, D. (2017). [Parking Birmingham](https://doi.org/10.24432/C51K5Z). UCI Machine Learning Repository · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Birmingham City Council / NCP. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). 스크립트가 원자료의 시간을 선별하고 입력 열을 변환한다.
