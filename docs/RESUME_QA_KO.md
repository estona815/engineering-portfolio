# 권준 · Kwon Jun

**QA·테스트 / AI 업무자동화 신입**

[포트폴리오](../README.md) · [GitHub](https://github.com/estona815) · [수상·선정 근거](ACHIEVEMENTS.md)

입력 조건·상태·예외를 정리하고, 오류를 재현하거나 원본과 결과를 대조하는 도구를 만듭니다. 메카트로닉스를 전공하며 개인·학교 프로젝트에서 AI 도구와 협업해 웹 시제품을 제작하고 검토했습니다.

## 핵심 성과

**Devpost 개발 해커톤 비현금 후원사상 2건(2026.11)** · [SlipSort](https://devpost.com/software/slipsort)는 예약 안내 원문과 추출한 일정을, [VisitWeave](https://devpost.com/software/visitweave)는 방문 전 질문과 근거 메모를 대조하는 도구입니다. [공식 수상 명칭과 근거](ACHIEVEMENTS.md#devpost-awards)

**전주시장상 · 정책 제안 최우수상(2026.10)** — 「J-Shift 90」. 은퇴 숙련 인력·지역 제조·청년 주거를 연결한 90일 기술정착 정책 제안입니다. [사례·공식 근거](../case-studies/j-shift-90.md)

**International AI Awards 2026 · Best AI Art Silver Prize(2026.11)** — 「The Weather Archive」. 전자상장과 주최 측 수상 통지를 확인했습니다. [수상 근거](ACHIEVEMENTS.md)

**Build Beyond Hackathon · [FitShadow](https://devpost.com/software/fitshadow-tolerance-ghost-lab) · Top 20 Finalists 선정(2026.09)**

## 학력과 근무 조건

한국폴리텍대학 서울정수캠퍼스 메카트로닉스과 전문학사 과정 · **2027년 2월 졸업예정**  
서울 근무 · 졸업 전 조기취업 가능 · 입사일·근무 일정 협의

## 프로젝트로 보여드릴 역량

- **테스트:** 동일 입력의 수정 전후 비교, 기대값과 관측값 대조, 경계 조건과 상태 변화 확인.
- **데이터 검수:** 원본 행 추적, 빈값·충돌 중복 보류, 수정 후 재검토, 결과 내보내기.
- **구현과 문서화:** React·TypeScript·Vite, HTML/CSS/JavaScript, Python을 활용한 시제품 및 재현 절차. 프로젝트별 AI 활용 범위 공개.

## 주요 프로젝트

### Shiftleaf · 체크리스트의 연속 터치 오류 | Python · Playwright | 2026.12

- **재현** · 같은 위치를 빠르게 두 번 누르면 WebKit에서 두 단계가 모두 완료돼 출발 시각이 사라졌습니다. Chromium은 한 단계만 진행했습니다.
- **수정** · 터치 시작 좌표와 시각을 비교해 16 CSS 픽셀 이내에서 300ms 미만 간격으로 들어온 두 번째 탭을 걸러냈습니다. 이 조건에 해당하는 의도적인 연속 입력도 생략될 수 있습니다.
- **회귀 검증** · 두 엔진의 320·390·820px 화면에서 출발 시각과 초점 유지, 후속 탭과 키보드 입력을 확인했습니다. Playwright로 터치를 모사했습니다.

Codex가 구현·검증 코드와 문서 작성을 지원했습니다. [수정 전후 비교](../case-studies/devpost-qa.md#touch-replay) · [재현 스크립트](../scripts/touch_replay.py) · [11개 앱 검증 결과](VALIDATION.md#devpost-replay)

### Company Workbench | 개인 시제품 | 2026

문제 선정, AI 도구와 협업한 제작·검토, 재현 절차와 검증 자료를 정리했습니다.

- **FaultLab:** 수량·할인·중복 주문·만료 경계 등 여섯 시나리오에서 결함 함수와 수정 함수를 같은 입력으로 비교합니다.
- **StockBridge:** SKU·지역별 CSV 재고를 대조하고, 빈 수량과 충돌 중복을 구분해 보류하며 원본 행까지 추적합니다.
- 입력 변경 시 이전 결과와 검토 상태를 다시 확인하고, 현재 입력에 연결된 근거를 내보내도록 구성했습니다.

[사례·코드·재현 절차](../case-studies/company-workbench.md)

### GlyphCheck · 줄대조 | 개인 시제품 | 2026

Codex의 설계·구현·테스트·문서 지원을 받아 만든 한·영 OCR 검수 도구입니다.

- 원본 이미지 영역·인식문·수정문을 같은 검토 흐름에 연결합니다.
- 편집 시 검토 완료 상태를 해제하고, 새 OCR 요청 실패 시 이전 교정 내용을 유지합니다.
- JSON에 원문·수정문·원본 hash·검토 여부를 남깁니다. 사전학습 OCR 엔진을 활용합니다.

[사례·코드·검토 절차](../case-studies/glyphcheck.md)

### NUTRONICS | 졸업 팀 프로젝트 | 2026

4인 팀에서 **웹·시뮬레이터·검증 자료·발표 준비**를 담당했습니다.

- 정상 배출·걸림·재시도 과정을 상태와 이벤트 로그로 설명하는 발표용 웹을 구성했습니다.
- 제작 자료와 동작 설명을 연결했습니다. 공개 결과물은 발표용 시뮬레이션입니다.

[사례·시연](../case-studies/nutronics.md)

## 외부 평가와 수상

| 시기 | 구분 | 결과 |
|---|---|---|
| 2026.11 | 개발 해커톤 후원사상 | DSH Hacks V2 · SlipSort · **Tin Computer Growth Plan** |
| 2026.11 | 개발 해커톤 후원사상 | UnivaBio · VisitWeave · **Tin Computer Growth Credits (TOP 100 PROJECTS)** |
| **2026.11** | **공익 AI 콘텐츠** | 여성긴급전화1366 세종센터 · 2026년 여성폭력 추방주간 기념 AI 콘텐츠 공모전 **당선** (세부 상격 미확인) |
| **2026.11** | **국제 AI 아트 수상** | **International AI Awards 2026 · Best AI Art · Silver Prize** — The Weather Archive |
| **2026.10** | **정책 제안 수상** | **전주시 2026 인구혁신 프로젝트 시민 정책 제안 공모 최우수상(전주시장상) · J-Shift 90** |
| 2026.09 | 개발 해커톤 | Build Beyond Hackathon · FitShadow · **Top 20 Finalists** |
| 2026.07 | 플랫폼 심사 | 앱인토스 「싸괄」 **20260703-3** · 「대신」 **20260718-7 버전 승인** |
| 2026.08 | 아이디어 수상 | 코레일유통 대국민 아이디어 공모전 수상 |
| 2026.10 | 시각작품 수상 | 수성 건축·조경 시각작품 국제 공모전 일반 부문 장려상 · 숨 쉬는 단면 |
| 2026.10 | 창작소설 수상 | Lucasverse Fanfiction Contest **1위** · Authorized Driver |
| 2026.10 | 콘텐츠 입선 | 한국산림복지진흥원 「산림복지 10년, 숲이 나를 바꾼 순간」 콘텐츠 공모전 **입선** · 숲 한 칸 |
| 2026.10 | 표어 수상 | 상명대학교 국어문화원 우리말 표어 공모전 **행운상** |

기타 심사선정과 교육생 선발은 [전체 근거](ACHIEVEMENTS.md)에 기재했습니다. 개인·학교 프로젝트의 담당과 검증 범위는 각 사례에서 확인할 수 있습니다.

공개판 · Devpost 항목 갱신 2026-12-17 · [AI 활용과 기여 기준](EVIDENCE.md)

