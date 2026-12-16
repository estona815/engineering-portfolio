# 권준 · Devpost 프로젝트 검증 사례

[포트폴리오 홈](../README.md) · [전체 프로젝트](../docs/PROJECT_INDEX.md) · 2026년 12월 16일 기준

**같은 강의실을 두 번 확인하게 되는 오류부터, 실험 조건 하나로 설계 순위가 바뀌는 경우까지.** 아래 세 예시는 설치나 로그인 없이 브라우저에서 재현할 수 있습니다. 수상 내역은 별도로 표시했습니다.

## 후원사상 2건

| 프로젝트 | 해결하려는 문제 | Devpost 수상 통지와 대회별 명단 |
| --- | --- | --- |
| [SlipSort](https://devpost.com/software/slipsort) | 예약 안내문에서 읽은 일정과 원문을 대조하고 확인한 내용만 캘린더용으로 내보냅니다. | [DSH Hacks V2](https://dsh-hacks-v2.devpost.com/project-gallery) · **Tin Computer Growth Plan** · 최대 100개 적격 팀 대상 |
| [VisitWeave](https://devpost.com/software/visitweave) | 방문 전 작성한 질문에 근거가 된 메모를 연결해 사용자가 직접 확인하고 고칠 수 있게 합니다. | [UnivaBio](https://univabio.devpost.com/project-gallery) · **Tin Computer Growth Credits (TOP 100 PROJECTS)** |

두 상 모두 서비스 크레딧을 제공하는 비현금 후원사상입니다. 지급 여부는 확인되지 않았습니다.

## 1. Shiftleaf · 공백 하나로 완료한 단계가 사라지는 문제

[실행하기](https://estona815.github.io/shiftleaf/) · [검증한 코드](https://github.com/estona815/shiftleaf/tree/c808c5ee0128a959a192c586502d93c998ceed42) · [출품 설명](https://devpost.com/software/shiftleaf)

수업 변경 안내를 체크리스트로 만드는 도구입니다. 방 이름을 비교할 때는 공백을 정리했지만, 완료 여부를 복원할 때는 원문을 그대로 비교해 같은 방을 다시 확인하라고 안내했습니다.

1. 기본 예시에서 **Done, next**를 눌러 방 확인을 마칩니다.
2. **Edit plans**에서 변경 후 강의실 Library 104의 두 단어 사이에 공백을 하나 더 넣고 **Make my card**를 누릅니다.
3. **Leave by 09:25**가 유지됩니다. 이번에는 104를 105로 바꿉니다. **Find Library 105**부터 다시 시작합니다.

같은 방인지 판정할 때와 진행 상태를 복원할 때 동일한 공백 및 유니코드 정규화 규칙을 사용합니다. Chromium과 WebKit에서 확인했으며 실제 학생의 시간 절감 효과는 측정하지 않았습니다.

## 2. QueueCast · 근무시간이 다른 배치안을 공정하게 비교하기

[실행하기](https://estona815.github.io/queuecast/) · [검증한 코드](https://github.com/estona815/queuecast/tree/6207961bc0f36813812d60edb57083fc850e374c) · [출품 설명](https://devpost.com/software/queuecast)

뉴욕의 2025년 4분기, 210명 예시에서 **What happened when 01:00 occurred twice?**를 열고 **Split evenly**를 선택합니다. 서머타임 종료로 두 번 나타난 새벽 1시의 요청 796건을 398건씩 나눴다고 가정합니다.

| 두 번째 1시의 근무 인원 | 기준 배치 | 대안 배치 | 대안의 분기 처리 용량 초과 건수 감소 |
| --- | ---: | ---: | ---: |
| 첫 근무조 전원 연장 | 28명 | 30명 | 1,668건 |
| 같은 인원만 연장 | 28명 | 28명 | 1,644건 |

두 결과의 차이인 24건은 모형에서 추가로 일한 두 사람이 한 시간에 12건씩 처리한 양과 같습니다. [뉴욕시 공개 데이터](https://data.cityofnewyork.us/d/erm2-nwe9)는 요청 집계를 제공합니다. 시간별 분할과 인력 배치는 가정이며 실제 대기시간이나 비용 절감은 측정하지 않았습니다.

## 3. InkBridge · 같은 손상을 짝지어 설계 순위가 바뀌는 이유 찾기

[실험 열기](https://estona815.github.io/inkbridge/compare.html#twice) · [검증한 코드](https://github.com/estona815/inkbridge/tree/7ad74c6cd7e7ceb7250ea1ced40ea29b92fb6259) · [출품 설명](https://devpost.com/software/inkbridge)

같은 면적을 인쇄한 두 배치 A와 B에 같은 위치의 흠집 두 개를 적용합니다. **All four sites printed on A, B and C**를 선택하고 **Only A breaks**와 **Only B breaks**의 사례를 비교합니다.

| 비교 범위 | A만 단절 | B만 단절 |
| --- | ---: | ---: |
| 공통 인쇄 위치 376건 | 36 | 20 |
| 흠집 하나로도 끊기는 사례를 세 배치에서 함께 제외한 331건 | 5 | 20 |

제외된 45건 중 31건은 A만 끊겼고 14건은 두 배치가 모두 끊겼습니다. 그래서 두 흠집이 함께 있어야 끊기는 경우로 한정하면 순위가 바뀝니다. 슬라이더로 각 위치를 다시 확인할 수 있습니다. 합성 격자의 연결성만 비교했으며 실제 소재의 내구성은 시험하지 않았습니다.

---

**제작과 검증** · 위 세 사례는 출품 후 검증한 버전을 기준으로 작성했습니다. Codex가 코드와 검증 스크립트, 설명을 생성했습니다. 실행 사이트는 이후 갱신될 수 있어 각 항목에 검증 당시의 커밋을 연결했습니다.
