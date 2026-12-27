# Science Agent Leaderboard: 영상 해설서

길이 47.7초 · 1080×1350 · 루프 재생. 영어가 익숙하지 않아도 영상을 이해할 수 있도록 장면, 말장난, 키워드를 풀어 설명합니다.

## 한눈에 보기
| # | 시간 | 장면 | 요약 |
|---|---|---|---|
| 1 | 0.0초 – 9.7초 | 오프닝: Run → VALID → INVALID | README의 '파이프라인 고도화'. |
| 2 | 9.7초 – 18.3초 | 관문 여섯 개 | README의 공개 실행 파이프라인(Task 정의 → 독립 실행 환경 → Agent 실행 → 산출물·스키마 검증 → 공식 지표 확인 → 공개 데이터 생성 → Leaderboard 반영). |
| 3 | 18.3초 – 25.3초 | 평가 기준 → VALUE | README '우리가 평가하는 것': 모델 성능이 아니라 Agent 설계 능력을 본다. |
| 4 | 25.3초 – 34.5초 | 지금까지 / 다음 | README '현재 진행 단계'의 완료 항목(공개 Challenge 초안, Evaluation Framework, 독립 실행 Pipeline, Leaderboard MVP)과 '향후 방향'(과학 Task·모델 범위 확장, multi-agent benchmark, AutoResearch 기반 Autonomous Research Agent). |
| 5 | 34.5초 – 41.2초 | SEARCH → RESEARCH | 향후 방향으로 적어둔 AutoResearch 개념 기반 Autonomous Research Agent. |
| 6 | 41.2초 – 46.4초 | 엔드카드 | 프로젝트 이름, 주최, 기수와 본문 링크 안내. |
| 7 | 46.4초 – 47.7초 | 루프 복귀 | 다음 실행(run)이 다시 시작되는 것처럼 영상이 처음으로 이어진다. |

## 장면별 해설
### 1. 오프닝: Run → VALID → INVALID (0.0초 – 9.7초)

- **화면:** "Agent run #01" 실행 카드. 제목 옆의 녹색 점이 상태 표시등이다. 커서가 Run을 누르면 점이 깜빡이고(실행 중), 로그에 exit code 0 ✓ · output written ✓이 찍힌다. 점이 날아가 큰 글자 VALID의 마침표가 된다. 이어서 세 번째 로그 metrics: missing ✗가 뜨고, 앞에 녹색 IN이 끼어들어 INVALID.가 된다. 캡션 "Exit 0 isn’t a result. No metric, no rank."(종료 코드 0은 결과가 아니다. 지표가 없으면 순위도 없다.)
- **의미:** README의 '파이프라인 고도화'. 하위 프로세스가 종료 코드 0을 반환해도 최종 지표가 없으면 실패로 처리한다. 겉으로 성공처럼 보이는 실행을 걸러내는 것이 이 리더보드의 출발점.
- **아래 참고:** 말장난 「VALID → INVALID」

### 2. 관문 여섯 개 (9.7초 – 18.3초)

- **화면:** "Rank agents, not models."(모델이 아니라 에이전트의 순위를 매긴다) 아래 세로 파이프라인. 점이 Define the task → Isolate the run → Run the agent → Validate the schema → Check the metric → Publish to the board를 차례로 통과하고, 지나간 관문이 채워진다. 캡션 "Only fully checked runs reach the board."(모든 검사를 통과한 실행만 보드에 오른다)
- **의미:** README의 공개 실행 파이프라인(Task 정의 → 독립 실행 환경 → Agent 실행 → 산출물·스키마 검증 → 공식 지표 확인 → 공개 데이터 생성 → Leaderboard 반영). 실행마다 별도 작업 공간을 쓰고 이전 실행 상태를 재사용하지 않는다.
- **아래 참고:** 키워드 해설

### 3. 평가 기준 → VALUE (18.3초 – 25.3초)

- **화면:** "What we evaluate"(우리가 평가하는 것) 아래 칩 네 개: Correctness(정답 정확도) · Tool use(도구 활용) · Cost(비용) · Reproducibility(재현성). 그 아래 EVALUATE.에서 E·A·T가 떨어지고 VALUE.만 남아 녹색이 된다. 캡션 "Not just the answer. The design behind it."(정답만이 아니라, 그 뒤의 설계까지)
- **의미:** README '우리가 평가하는 것': 모델 성능이 아니라 Agent 설계 능력을 본다.
- **아래 참고:** 말장난 「EVALUATE → VALUE」 · 키워드 해설

### 4. 지금까지 / 다음 (25.3초 – 34.5초)

- **화면:** "Built so far"(지금까지 만든 것): 점이 Public challenge · Evaluation framework · Isolated run pipeline · Leaderboard MVP를 하나씩 체크한다. 이어 "Next"(다음): More science tasks & models · Multi-agent benchmarks · Autonomous research agents를 점선 원으로 건너간다.
- **의미:** README '현재 진행 단계'의 완료 항목(공개 Challenge 초안, Evaluation Framework, 독립 실행 Pipeline, Leaderboard MVP)과 '향후 방향'(과학 Task·모델 범위 확장, multi-agent benchmark, AutoResearch 기반 Autonomous Research Agent).

### 5. SEARCH → RESEARCH (34.5초 – 41.2초)

- **화면:** 점이 화면을 덮어 어두워지고 SEARCH.가 나타난다. 앞에 녹색 RE가 끼어들어 RESEARCH.가 된다. 캡션 "Next: from agents that search to agents that research."(다음 목표: 검색하는 에이전트에서 연구하는 에이전트로)
- **의미:** 향후 방향으로 적어둔 AutoResearch 개념 기반 Autonomous Research Agent. '고려 중'인 방향이라 캡션에 Next를 붙였다.
- **아래 참고:** 말장난 「SEARCH → RESEARCH」

### 6. 엔드카드 (41.2초 – 46.4초)

- **화면:** 점이 가짜연구소 로고 가운데로 들어가고 로고가 펼쳐지며 브랜드 사운드가 착지한다. 제목 Science Agent *Leaderboard*, Pseudo Lab, Season 13(13기), Link in post ↓(링크는 본문에).
- **의미:** 프로젝트 이름, 주최, 기수와 본문 링크 안내.

### 7. 루프 복귀 (46.4초 – 47.7초)

- **화면:** 로고가 접히고 화면이 밝아지며, 점이 실행 카드의 상태 표시등 자리로 돌아간다. Run 버튼과 커서도 제자리로.
- **의미:** 다음 실행(run)이 다시 시작되는 것처럼 영상이 처음으로 이어진다.

## 말장난 해설
### 1. VALID → INVALID
**장면:** 오프닝 (영상 약 6초)

**화면에서 일어나는 일:** VALID.는 그대로 오른쪽으로 밀리고, 앞에 녹색 I·N이 튀어 들어와 INVALID.가 된다. 마침표(녹색 점)는 단어 끝을 따라간다.

| 단어 | 읽기 | 뜻 |
|---|---|---|
| valid | 밸리드 | 유효한, 인정되는 |
| invalid | 인밸리드 | 무효인, 인정되지 않는 |
| exit code 0 | 엑싯 코드 제로 | 프로그램이 오류 없이 끝났다는 신호. 보통 '성공'으로 읽힌다 |

**그래서 무슨 뜻인가:** 두 글자를 넣었을 뿐인데 '유효'가 '무효'가 된다. 프로그램은 성공으로 끝났지만(exit 0) 공식 지표가 없으니 결과로 인정되지 않는다.

**이 프로젝트와의 연결:** README에 적힌 실제 문제: 종료 코드 0을 반환해도 최종 지표가 생성되지 않은 실행이 성공으로 집계될 수 있었고, 지금은 지표가 없거나 유효하지 않으면 실패로 처리한다.

### 2. EVALUATE → VALUE
**장면:** 평가 기준 (영상 약 22초)

**화면에서 일어나는 일:** EVALUATE의 첫 E, 가운데 A·T가 떨어지고 V·A·L·U·E가 모여 VALUE가 된다.

| 단어 | 읽기 | 뜻 |
|---|---|---|
| evaluate | 이밸류에이트 | 평가하다 |
| value | 밸류 | 가치 |

**그래서 무슨 뜻인가:** EVALUATE 안에 이미 VALUE가 들어 있다. 평가란 결국 무엇이 가치 있는지 가려내는 일. 캡션 "Not just the answer. The design behind it." = '정답만이 아니라, 그 뒤의 설계까지'.

**이 프로젝트와의 연결:** 이 프로젝트는 정답률 하나가 아니라 Workflow·Tool usage·Cost·Reproducibility, 즉 Agent 설계의 가치를 평가한다.

> 💡 e-VALU-a-t-E: 철자 순서를 바꾸지 않고 빼기만으로 VALUE가 나온다.

### 3. SEARCH → RESEARCH
**장면:** SEARCH → RESEARCH (영상 약 37초)

**화면에서 일어나는 일:** SEARCH.가 오른쪽으로 밀리고 앞에 녹색 R·E가 들어와 RESEARCH.가 된다.

| 단어 | 읽기 | 뜻 |
|---|---|---|
| search | 서치 | 찾다, 검색 |
| research | 리서치 | 연구. 어원상 re-(다시) + search(찾다), 거듭 찾아 파고든다는 뜻 |
| AutoResearch | 오토리서치 | Andrej Karpathy가 제시한, 에이전트가 스스로 연구를 수행하는 개념 |

**그래서 무슨 뜻인가:** 검색(SEARCH)에 RE를 붙이면 연구(RESEARCH)가 된다. 답을 찾아오는 에이전트에서 스스로 연구하는 에이전트로 가자는 방향.

**이 프로젝트와의 연결:** README '향후 방향': AutoResearch 개념을 기반으로 한 Autonomous Research Agent 구조 적용을 고려하고 있다.

> 💡 아직 '고려 중'인 계획이므로 영상 캡션에 Next를 붙였고, 포스트에서도 목표로 표현한다.

## 키워드 해설
### 관문 여섯 개

점이 지나가는 여섯 단계는 README '공개 실행 파이프라인'을 줄인 것이다. 하나라도 통과하지 못한 실행은 보드에 오르지 않는다.

| 키워드 | 읽기 | 뜻 | 다루는 주차 |
|---|---|---|---|
| Isolate the run | 아이솔레이트 더 런 | 실행마다 별도 작업 공간과 실행 ID를 쓰고, 이전 실행의 대화·세션 상태를 재사용하지 않는다 | 관문 2 |
| Validate the schema | 밸리데이트 더 스키마 | 에이전트가 낸 산출물이 정해진 형식(스키마)을 지켰는지 검사 | 관문 4 |
| Check the metric | 체크 더 메트릭 | 공식 지표가 실제로 생성되고 유효한지 확인. 없으면 실패 | 관문 5 |

### 평가 기준

칩 네 개는 README '우리가 평가하는 것'의 주요 평가 요소다.

| 키워드 | 읽기 | 뜻 | 다루는 주차 |
|---|---|---|---|
| Correctness | 커렉트니스 | 정답 정확도 | 칩 |
| Tool use | 툴 유즈 | 도구 활용 | 칩 |
| Cost | 코스트 | 비용 효율성 | 칩 |
| Reproducibility | 리프로듀서빌리티 | 재현성: 같은 조건에서 다시 돌려도 같은 결과가 나오는가 | 칩 |
| MVP | 엠브이피 | Minimum Viable Product, 핵심 기능만 갖춘 첫 버전 | Built so far |
