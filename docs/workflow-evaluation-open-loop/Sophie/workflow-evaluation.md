# Week 10 · Sophie의 워크플로 평가

리뷰어: [Alice](feedback/Alice/feedback.md) (ChatGPT/Codex, Windows) · [Maria](feedback/Maria/feedback.md) (Claude Code, macOS) · 공통 테스트 프로젝트: OpenLoop

## KOREAN

### 1. 실행 결과 요약

| | Alice | Maria |
| --- | --- | --- |
| 환경 | ChatGPT/Codex · Windows | Claude Code · macOS |
| 브리프 · 카피 · 사람 검토 단계 | 완료 | 완료 |
| 카드 렌더링 (build.py) | Python 실행 환경이 없어 실행 불가. JavaScript로 레이아웃을 직접 재구성해 HTML 미리보기 제작 | Pillow + Playwright Chromium만으로 설치, build.py 약 7초 |
| 자동 QA | 미검증 | 자동 QA 9개 · 교차 검사 9개 모두 통과 |
| 시각 검토에서 발견한 문제 | 1페이지 텍스트 넘침, 3페이지 숫자 과다 | 2번 카드 헤드라인과 박스 사이 여백 (AI가 먼저 지적) |

같은 워크플로가 실행 환경에 따라 결과가 크게 갈렸다. Python이 있는 환경에서는 약 10분 만에 끝까지 돌았지만, Python이 없는 환경에서는 렌더링과 자동 QA가 통째로 빠졌다.

### 2. 유지할 점

- **사람 검토 단계(게이트)와 브리프에 결정 저장:** 1번 게이트에서 결정한 팀원, 훅, 순서, 채널이 브리프에 남아 다시 묻지 않았다. (Maria)
- **카피 승인 전 빠른 빌드:** 넘침과 겹침을 미리 잡아, 승인한 카피가 그대로 카드에 맞는다. (Maria)
- **AI가 이상해 보이는 부분을 먼저 짚기:** 검토 부담이 크게 줄었다. (Maria)
- **가벼운 설치와 강한 자동 QA:** 사람이 미적 판단에만 집중할 수 있다. (Maria)
- **정보 추출부터 브랜드 적용, QA까지 이어지는 구조:** 콘텐츠와 디자인의 일관성을 확보한다. (Alice)

### 3. 개선할 점과 Week 11 반영 내용

| 피드백 | 출처 | Week 11 반영 |
| --- | --- | --- |
| 작업 폴더가 `examples/` 외에도 가능하다고 명시 | Maria | README, 마스터 프롬프트, build.py 사용법에 "어떤 폴더든 가능" 명시 |
| 브리프 템플릿과 예시의 항목 구조 통일 | Maria | 템플릿과 두 예시(OpenLoop, Science Agent Leaderboard)를 같은 항목·순서로 통일. 기록되지 않은 값은 지어내지 않고 "not recorded"로 표시 |
| 프로젝트 페이지 입력 방식을 적을 칸 | Maria | `project_page_format` 항목 추가 (pdf / text / browser capture / none) |
| 템플릿별 제약 문서화 + 빌드 전 입력 검사 | Maria | `visual-content.md`에 템플릿별 제약 표 추가, `AGENTS.md` 신규 작성. build.py가 그리기 전에 입력을 검사해 어느 카드의 어느 항목을 고쳐야 하는지 알려 줌 |
| `compare`·`stat` 범용화 | Maria | 이번에는 "프로젝트 전용"으로 표시하고 사용 시 경고. 범용화는 향후 과제(B) |
| check.py 강화 | Maria | 카드 숫자를 `key_numbers`와 정확히 비교, 비슷한 헤드라인 경고(WARN), 고치는 방법은 실패·경고 시에만 출력 |
| OS별 설치 및 오류 대응 가이드 | Alice | README에 macOS/Windows 설치 방법과 오류 대응 표 추가. Chromium 다운로드가 막힌 환경을 위한 `CHROME_PATH` 옵션 추가 |
| GPT/Codex 환경 지원 | Alice | Codex가 자동으로 읽는 `AGENTS.md`와 Claude Code용 `CLAUDE.md` 추가, 문서를 특정 AI에 묶이지 않는 표현으로 수정, ChatGPT 웹 사용 시 한계 안내. Windows 한국어 환경에서 `’`, `×` 같은 문자가 깨지지 않도록 UTF-8 처리 |
| 카드별 핵심 메시지·숫자 하나 | Alice | 카피 규칙에 "카드당 핵심 숫자 하나" 추가. `flow` 카드에서 단계 라벨과 사실 항목에 숫자가 함께 쓰이면 build.py가 경고 |
| 브라우저 기반 미리보기 | Alice | 향후 과제(A) |
| 자동 줄바꿈, 템플릿 요소 선택 적용 | Alice | 향후 과제(C). 이번에는 빌드 전 입력 검사로 넘침 위험을 먼저 알려 주는 데까지 반영 |

모든 변경 후 `regress.py`로 기존 예시 4개(카드 16장)를 다시 빌드해 픽셀 차이가 없음을 확인했다.

### 4. 향후 과제

크거나, 모든 카드의 모양을 바꾸거나, 아직 검증할 수 없는 항목은 [future-imp/Sophie](../../future-imp/Sophie/README.md)에 정리했다.

- A. 설치 없이 브라우저에서 미리보기
- B. `compare`·`stat` 범용화
- C. 자동 줄바꿈과 템플릿 요소 선택 적용
- D. Windows + ChatGPT/Codex 환경에서 실제 검증 (다음 단계: Alice에게 재테스트 요청)

### 5. 배운 점

- 사람이 판단하는 단계 설계는 두 리뷰어 모두에게 잘 작동했다. 가장 큰 차이는 **실행 환경**에서 나왔다. 워크플로의 재현성은 프롬프트보다 설치 경로에 더 크게 좌우된다.
- 문서와 실제 동작이 조금만 어긋나도(작업 폴더, 브리프 항목 이름) 리뷰어는 바로 알아챈다. 규칙은 문서에만 두지 말고 코드(build.py, check.py)로 검사하는 편이 안전하다.

---

## ENGLISH

### 1. Run summary

| | Alice | Maria |
| --- | --- | --- |
| Environment | ChatGPT/Codex · Windows | Claude Code · macOS |
| Brief, copy and human review steps | Done | Done |
| Card rendering (build.py) | Couldn't run without Python. Rebuilt the layouts in JavaScript by hand for an HTML preview | Setup with only Pillow + Playwright Chromium; build.py about 7 seconds |
| Automated QA | Not verified | All 9 automated QA checks and 9 cross-document checks passed |
| Issues found in visual review | Text overflow on page 1, too many numbers on page 3 | Gap between headline and box on card 2 (flagged by the AI first) |

The same workflow gave very different results depending on the environment. With Python it ran end to end in about 10 minutes. Without Python, rendering and automated QA were lost entirely.

### 2. What to keep

- **Human review gates, with decisions saved in the brief:** the team, hook, order and channel decided at gate 1 stayed in the brief and weren't asked again. (Maria)
- **A quick build before copy approval:** overflow and overlap are caught early, so the approved copy fits the cards as is. (Maria)
- **The AI flags suspicious spots first:** this noticeably reduced the review load. (Maria)
- **Light setup and strong automated QA:** a person can focus on aesthetic judgment. (Maria)
- **One flow from extraction through brand and QA:** keeps content and design consistent. (Alice)

### 3. What to improve, and what changed in Week 11

| Feedback | From | Week 11 change |
| --- | --- | --- |
| State that any working folder works, not only `examples/` | Maria | Stated in the README, the master prompt and build.py's usage line |
| Unify the brief template and the examples | Maria | The template and both examples (OpenLoop, Science Agent Leaderboard) now have the same fields in the same order. Values that weren't recorded are marked "not recorded", not invented |
| A field for how the project page was provided | Maria | New `project_page_format` field (pdf / text / browser capture / none) |
| Document template limits and check the input before building | Maria | Per-template limits table in `visual-content.md`; new `AGENTS.md`. build.py checks the input before drawing and names the card and field to fix |
| Generalize `compare` and `stat` | Maria | Marked "project-specific" for now, with a warning when used. Generalizing is future item B |
| Strengthen check.py | Maria | Card numbers compared exactly with `key_numbers`; similar headlines give a WARN; fix instructions printed only on FAIL/WARN |
| OS-specific setup and troubleshooting | Alice | macOS/Windows setup and a troubleshooting table in the README. New `CHROME_PATH` option for networks that block the Chromium download |
| Support GPT/Codex | Alice | Added `AGENTS.md` (read by Codex automatically) and `CLAUDE.md` for Claude Code; assistant-neutral wording; a note on ChatGPT-web limits. UTF-8 file handling so characters like `’` and `×` don't break on Windows with a Korean locale |
| One key message or number per card | Alice | New copy rule "one key number per card". build.py warns when a `flow` card has numbers in both the step labels and the facts |
| Browser-based preview | Alice | Future item A |
| Auto text wrapping and optional template elements | Alice | Future item C. For now, the input check warns about overflow risks before building |

After all changes, `regress.py` rebuilt the 4 examples (16 cards) with no pixel differences.

### 4. Future work

Items that are large, would change how every card looks, or can't be verified yet are in [future-imp/Sophie](../../future-imp/Sophie/README.md):

- A. Browser preview without installing anything
- B. Make `compare` and `stat` reusable
- C. Auto text wrapping and optional template elements
- D. Verified runs on Windows with ChatGPT/Codex (next step: ask Alice to re-test)

### 5. Lessons

- The human-judgment gates worked for both reviewers. The biggest difference came from the **environment**: how reproducible the workflow is depends more on the setup path than on the prompt.
- Reviewers notice even small gaps between the docs and actual behavior (working folder, brief field names). Rules are safer when the code checks them (build.py, check.py), not only the docs.
