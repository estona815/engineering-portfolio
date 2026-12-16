# 권준 · Kwon Jun

### QA·테스트 / AI 업무자동화 신입

**오류가 생기는 조건을 재현하고, 원본과 결과를 연결하는 도구를 만듭니다.**

메카트로닉스를 전공하며 웹 시제품과 장치 시뮬레이터를 제작했습니다. 입력 조건·상태·예외를 정리하고, AI 도구와 협업한 구현을 재현 절차와 검토 기록으로 설명합니다.

한국폴리텍대학 서울정수캠퍼스 메카트로닉스과 · **2027년 2월 졸업예정**  
서울 근무·졸업 전 조기취업 가능 · 입사일 협의

**[이력서](docs/RESUME_QA_KO.md)** · [프로젝트 안내](docs/PROJECT_INDEX.md) · [수상·선정 근거](docs/ACHIEVEMENTS.md) · [English](README.en.md)

**[QA 재현 실습 · 출발 시각에 소수점이 찍힌 이유](case-studies/devpost-qa.md#clock-replay)**

Shiftleaf에서 이동 시간으로 `15.000000001`분을 입력하자 출발 시각이 `09:24.99999999900001`로 표시됐습니다. 수정 후에는 입력한 값을 보존하고 정수 분 단위로 고치도록 안내합니다. [Playwright 테스트](scripts/shiftleaf_regression.py)가 수정 전후를 비교하고 기존 체크 표시와 자정 전후의 날짜 안내까지 확인합니다.

[**SlipSort · 예약일 변경과 출입구 변경 구분하기**](case-studies/slipsort.md) · 수상 후 합성 안내문 72장으로 비교한 Swift 판정 코드와 남은 오류 3건

[**Devpost 검증 사례 11건과 비현금 후원사상 2건**](case-studies/devpost-qa.md) · [11개 앱 자동 검증](case-studies/devpost-qa.md#demo-checks) · [QueueCast 실행](https://estona815.github.io/queuecast/#pilot) · [재현용 소스 ZIP](https://github.com/estona815/queuecast/archive/b4acd26f808244e69a2b58b0df53ee9b26923a60.zip)

**[한 번의 조작으로 결과가 바뀌는 데모 5개](case-studies/devpost-qa.md#extensions)** · [InkBridge](https://estona815.github.io/inkbridge/current.html)에서 Scratch 65 + 66을 누르면 같은 두 설계의 전류 유지율 순위가 뒤집힙니다.

**[원단 길이 351.94cm가 왜 부족할까?](case-studies/devpost-qa.md#fabric)** 21개 표본을 모두 통과해도 그 사이에서 원단이 부족해집니다. [실행 화면](https://estona815.github.io/motifmargin/)에서 측정 간격이 만든 오차를 확인할 수 있습니다.

**QueueCast에서 하루를 빼도 결론이 같을까?** 뉴욕시 311 민원 건수에 가상의 210명 근무표를 적용해 하루 최대 한 명의 근무조를 변경했습니다. 자정에 미처리 업무를 이관하면 2025년 4분기 이관량이 13건 줄지만, 10월 22일만 집계에서 빼면 35건 늘어납니다. 매시간 이관하면 어느 하루를 빼도 795~877건 줄었습니다. 실제 기관의 운영 효과는 측정하지 않았습니다.

<details>
<summary>브라우저 결과를 Python으로 대조하는 방법</summary>

1. 실행 화면의 뉴욕 2025년 4분기 예시에서 210명을 유지하고 **What if only one person can switch shifts?**를 엽니다.
2. **Handoff for this pilot only**에서 **At midnight**를 고릅니다. 한 명만 옮기는 안의 분기 이관량 차이를 확인합니다.
3. 위 ZIP을 풀고 `pilot_audit.py`가 있는 폴더에서 `python3 -B pilot_audit.py --json`을 실행합니다. 첫 번째 뉴욕 분기의 `staff = 210`, `hours = 24` 항목에서 `pilot_saved`는 13입니다. `reversals`에는 하루씩 제외했을 때 결론이 뒤집힌 날짜 7개가 나옵니다.

예측에 사용한 과거 기록은 그대로 두고 평가에서만 하루를 제외했습니다. Codex가 구현과 검증 코드 작성을 지원했습니다.

</details>

[**LabQuiet · 공개 기록 978건으로 비교 기준 바꿔 보기**](case-studies/labquiet.md)　주차장 7곳 모두에서 시간대 평균보다 오차가 작았지만, 요일도 구분하는 단순 평균보다 나은 곳은 3곳이었습니다. Python 명령 한 줄로 결과를 재현할 수 있습니다.

## 대표 성과 · 전주시장상

**전주시 「2026 인구혁신 프로젝트」 시민 정책 제안 공모 최우수상(전주시장상)**  
**「J-Shift 90」** — 은퇴숙련·지역제조·청년주거를 묶는 90일 기술정착 패스 · **2026.10.30 발표**

서로 연결된 지역 문제를 하나의 정책 제안으로 구조화해 외부 심사에서 최우수상으로 선정됐습니다. 문제를 정의하고 확인 가능한 제안과 결과물로 정리한 경험입니다.

[정책 제안 사례](case-studies/j-shift-90.md) · [공식 발표와 수상 근거](docs/ACHIEVEMENTS.md)

## 대표 개발 프로젝트 · 먼저 볼 세 가지

| 보여드릴 역량 | 프로젝트에서 확인할 동작 | 바로 보기 |
|---|---|---|
| **공익 AI 콘텐츠** | **여성긴급전화1366 세종센터 · 2026년 여성폭력 추방주간 기념 AI 콘텐츠 공모전 당선** (2026.11.25 개별 통지, 세부 상격 미확인) |
| 결함 재현과 수정 확인 | 같은 입력으로 결함 함수와 수정 함수를 비교하고, 현재 관측한 실패를 보고서로 기록 | [Company Workbench](case-studies/company-workbench.md) |
| 원본 대조와 수정 내용 보존 | OCR 원문·수정문·검토 상태를 연결하고, 새 OCR 요청 실패 시 이전 교정 유지 | [GlyphCheck](case-studies/glyphcheck.md) |
| 장치의 상태와 예외 설명 | 정상 배출·걸림·재시도를 전환하며 상태와 이벤트 로그 확인 | [NUTRONICS](case-studies/nutronics.md) |

## 01 Company Workbench
### 결함 재현과 CSV 재고 검수를 위한 웹 도구

**개인 시제품 · React / TypeScript / Vite**

테스트 결과나 재고 차이만 보면 어떤 입력과 규칙에서 나온 결과인지 놓치기 쉽습니다. FaultLab은 결함과 수정 함수를 같은 조건에서 비교하고, StockBridge는 차이가 생긴 원본 CSV 행까지 연결합니다.

**핵심 판단:** 충돌하는 중복 행을 자동 합산하면 오류 원인이 가려질 수 있어 검토 대상으로 보류합니다. 입력이 바뀌면 이전 결과와 검토 상태도 다시 확인하도록 구성했습니다.

**담당:** 문제 선정, AI 도구와 협업한 시제품 제작·검토, 재현 절차와 검증 자료 정리.

**최근 확인:** 2026-11-03 기존 엔진·저장 경계 회귀 테스트 **112/112 통과**. [실행 근거](docs/VALIDATION.md)

[사례와 재현 절차](case-studies/company-workbench.md) · [소스와 테스트](https://github.com/estona815/contextpatch-ai-datahub-2026/tree/portfolio/company-workbench-20260929/employer-workbench)

## 02 GlyphCheck · 줄대조
### 원본 이미지와 수정 내용을 연결하는 OCR 검수 도구

**개인 시제품 · Python / JavaScript / Tesseract.js**

한·영 인쇄문 OCR 결과를 원본 영역과 함께 확인하고 수정합니다. 원문·수정문·원본 hash·검토 상태를 JSON에 남겨 결과의 출처를 추적할 수 있습니다.

**핵심 판단:** 문장을 편집하면 이전 검토 완료 상태를 해제합니다. 새 OCR 요청이 실패했을 때는 사용자가 이미 수정한 내용을 유지합니다.

**제작 방식:** 개인 프로젝트이며 설계·구현·테스트·문서에 Codex를 활용했습니다. 기존 OCR 엔진을 통합한 검수 흐름이 중심입니다.

**최근 확인:** 2026-11-03 기존 프런트 논리 회귀 **13/13 통과**. [실행 범위](docs/VALIDATION.md)

[사례와 검토 절차](case-studies/glyphcheck.md) · [소스](https://github.com/estona815/glyphcheck)

## 03 NUTRONICS
### 스마트 영양제 디스펜서의 동작·예외 시뮬레이터

**졸업 팀 프로젝트 · HTML / CSS / JavaScript**

팀이 제작한 장치의 동작을 발표 중 직접 비교할 수 있도록 웹과 시뮬레이터를 구성했습니다. 배출 대기열·현재 상태·이벤트 로그와 제작 자료를 연결합니다.

**핵심 판단:** 정상 동작과 함께 걸림·재시도 흐름을 보여주어 장치가 어떤 상태인지 설명합니다.

**담당:** 웹·시뮬레이터·검증 자료·발표 준비. 기구·회로·제어는 팀 역할에 따라 분담했습니다. 공개 시연은 발표용 시뮬레이션입니다.

[시뮬레이터 열기](https://estona815.github.io/smart-pill-sim-website/website/simulator.html) · [사례](case-studies/nutronics.md) · [소스](https://github.com/estona815/smart-pill-sim-website)

## 외부 평가와 수상

| 분야 | 확인된 결과 |
|---|---|
| **국제 AI 아트 수상** | **International AI Awards 2026 · Best AI Art · Silver Prize / Silver Winner** — The Weather Archive (2026.11.21) |
| **정책 제안 수상** | **전주시 2026 인구혁신 프로젝트 시민 정책 제안 공모 최우수상(전주시장상) · J-Shift 90** |
| 개발 해커톤 후원사상 | [SlipSort · VisitWeave 비현금 후원사상 2건](docs/ACHIEVEMENTS.md#devpost-awards) |
| 개발 해커톤 | **Build Beyond Hackathon · FitShadow · Top 20 Finalists** |
| 플랫폼 심사 | **앱인토스 「싸괄」·「대신」 앱 버전 승인** |
| 아이디어 | **코레일유통 2026 대국민 아이디어 공모전 수상** |
| 시각작품 | **2026 수성 건축·조경 시각작품 국제 공모전 일반 부문 장려상 · 숨 쉬는 단면** |
| 창작소설 | **2026 Lucasverse Fanfiction Contest 1위 · Authorized Driver** |
| 콘텐츠 | **한국산림복지진흥원 「산림복지 10년, 숲이 나를 바꾼 순간」 콘텐츠 공모전 입선 · 숲 한 칸** |
| 표어 | **상명대학교 국어문화원 2026년 우리말 표어 공모전 행운상** |

[공식 발표·통지 근거와 전체 이력](docs/ACHIEVEMENTS.md)

## 확인 자료

프로젝트별 담당, AI 활용, 실행 환경과 검증 범위는 각 사례에 기재했습니다.

[검증 기록](docs/VALIDATION.md) · [AI 활용과 기여 기준](docs/EVIDENCE.md) · [장치·데이터 운영 이력서](docs/RESUME_ROBOT_OPS_KO.md)

<details>
<summary>다른 프로젝트와 보관 자료</summary>

- [직무별로 더 보기](docs/ROLE_GUIDE.md)
- [프로젝트 안내와 공개 저장소 목록](docs/PROJECT_INDEX.md)
- [ContextPatch AI](case-studies/contextpatch-ai-datahub-2026.md) · [TuberBot Market](case-studies/tuberbot-market.md) · [SOUNDMARK EDGE](case-studies/soundmark-edge.md)
- [코드 표본](samples/README.md) · [기존 프로젝트 기록](docs/PROJECTS.md) · [개발 타임라인](docs/TIMELINE.md)

</details>

문서 갱신 2026-12-17 · 기술 테스트의 실행일·범위는 각 검증 기록에 따릅니다.

