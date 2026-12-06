# Week 10 · Sophie의 워크플로에 대한 Maria의 피드백

<!-- 어떤 입력으로 실행했는지, 잘된 점과 막힌 점은 무엇이었는지 줄글로 적으세요. 구체적인 예가 있다면 Result/에 올린 파일을 본문에서 링크하세요. -->

**입력과 환경.** `prompts/master-prompt.md`의 단계를 Claude Code에서 실행했습니다(2026-12-06, 커밋 `b77f8a9`). 대상은 OpenLoop이고, 입력은 GitHub README와 프로젝트 페이지 텍스트입니다. 페이지는 PDF로 저장하지 않고 앱 내장 브라우저로 텍스트를 가져왔습니다. 1번 게이트에서는 팀원 3명(Alice Chang / Maria Kim, Sophie Son), 커버 훅 "What if every Pseudo Lab project could speak to the world?", README 기준의 워크플로 순서, Discord Room-AK를 직접 정했습니다. 이 결정들은 [project-brief.md](Result/openloop/project-brief.md)의 `decisions`에 저장돼 있습니다. 에이전트 작업 기준 약 10분 걸렸습니다(`build.py` 약 7초, `check.py` 1초 미만).

**잘된 점.** 설치가 가볍습니다. Pillow와 Playwright Chromium만 있으면 됩니다. 카피 승인 전에 빠른 빌드로 넘침과 겹침을 먼저 확인하는 순서가 좋았습니다. 이번에는 첫 빌드에서 바로 통과했습니다. 자동 QA는 대비, 최소 글씨 크기(24px), 텍스트 넘침과 겹침을 실제 브라우저로 측정합니다([qa_report.txt](Result/openloop/qa_report.txt) 9 PASS). `check.py`는 브리프·카드·캡션을 서로 대조합니다([check_report.txt](Result/openloop/check_report.txt) 9 PASS). [contact_sheet.png](Result/openloop/contact_sheet.png)가 기본으로 나와서 시각 검토가 빨랐습니다. 카드마다 큰 숫자나 도식 같은 초점이 하나씩 있어서 정보 전달력이 높고, 마지막 카드에 레포 링크와 참여 방법까지 들어갑니다. 결정 사항을 브리프에 저장해 다음 실행 때 다시 묻지 않게 한 설계도 재사용성 면에서 좋습니다.

특히 중간에 결과물을 확인하는 단계가 있어서 좋았습니다. 카피를 승인하기 전과 빌드 후에 컨택트 시트를 보며 중간 결과를 확인할 수 있어, 마지막에 한꺼번에 고칠 일이 줄어듭니다. 또 AI가 자동 QA를 통과한 결과물에서도 사람이 보기에 이상할 수 있는 부분을 직접 짚어 확인을 요청한 점이 좋았습니다. 예를 들어 2번 카드에서 헤드라인과 설명 박스 사이 여백이 크다는 점을 짚고 이대로 둘지 확인해 달라고 물었습니다. 자동 검사로는 잡히지 않는 미적 판단을 사람에게 넘기는 방식이 잘 작동했습니다.

산출물: [carousel.pdf](Result/openloop/carousel.pdf), [figma/](Result/openloop/figma/), [linkedin-post.md](Result/openloop/linkedin-post.md), [run-log.md](Result/openloop/run-log.md).

**막힌 점.**
1. **문서와 실제 동작이 다른 부분.** 실행 문서, 양식, 예시가 조금씩 어긋나 있어서 처음 쓰는 사람이 헷갈릴 수 있습니다.
   - **작업 폴더 위치:** `master-prompt.md`는 결과물을 `examples/<project>/`에 만들라고 하지만, `build.py`와 `check.py`는 폴더 경로만 받으면 어디서든 동작합니다. 이번에도 `Result/` 폴더에서 바로 만들었는데 문제가 없었습니다. 문서만 보면 `examples/` 안에서만 해야 하는 줄 알고 결과물을 만든 뒤 옮기는 수고를 하게 됩니다.
     - **개선 제안:** 문서에 "어느 폴더든 가능, 예시는 `examples/`"라고 한 줄 적습니다.
   - **브리프 양식과 예시의 차이:** 브리프 템플릿은 훅과 기억에 남는 문장을 후보 목록(`hook_options`, `memorable_line_options`)으로 적고 사람이 고르게 되어 있습니다. 그런데 참고용 완성 예시(`examples/openloop/project-brief.md`)에는 후보 없이 고른 값 하나만(`audience_hook`, `memorable_line`) 있습니다. 항목 이름도 구조도 달라서 어느 쪽을 따라야 할지 헷갈립니다.
     - **개선 제안:** "후보 목록 + 최종 선택값"을 둘 다 적는 구조로 템플릿과 예시를 통일합니다.
   - **프로젝트 페이지 입력 방식:** 워크플로는 프로젝트 페이지를 PDF로 저장해 넣는 것을 전제로 하고, 양식에도 `project_page_pdf` 칸만 있습니다. 이번에는 브라우저로 페이지 글을 가져와 썼는데, 이 사실을 적을 칸이 없어 주석으로 따로 달아야 했습니다.
     - **개선 제안:** 칸을 "프로젝트 페이지 출처"로 넓혀 PDF, 복사한 텍스트, 브라우저 캡처 중 무엇으로 넣었는지 적을 수 있게 합니다.
2. **템플릿 제약을 코드에서 찾아야 함.** terminal 카드의 이슈는 최대 3개, 칩 너비는 글자 수로 추정, `flow.highlight`의 의미 같은 제약을 알려면 `build.py`를 읽어야 합니다. `compare`·`stat`은 Sim2Real 프로젝트 전용 그림(SIM/REAL 등)에 묶여 있어서, 템플릿 10개 중 다른 프로젝트에 실제로 쓸 수 있는 건 6개 정도입니다.
   - **개선 제안:** `workflows/Sophie/`에 `AGENTS.md`(또는 `CLAUDE.md`)를 두면 Codex·Claude Code가 작업을 시작할 때 자동으로 읽습니다. 여기에 템플릿별 제약을 표로 정리해 두면 에이전트가 `build.py`를 읽지 않아도 됩니다. 예: "`terminal`: issues 최대 3개", "`flow.highlight`: 강조할 단계의 인덱스", "`compare`·`stat`: Sim2Real 전용". 같은 표를 `templates/visual-content.md`의 템플릿 카탈로그에도 넣어 사람도 볼 수 있게 하면 좋겠습니다. 더 나아가 `build.py`가 빌드 전에 `content.json`을 검사해서 "terminal 카드 issues는 최대 3개입니다"처럼 바로 알려 주면, 문서를 읽지 않아도 실수를 막을 수 있습니다. `compare`·`stat`은 그림과 라벨(SIM/REAL)을 `content.json`에서 받도록 바꾸거나, 그 전까지는 카탈로그에 "프로젝트 전용"으로 따로 표시하는 방법이 있습니다.
3. **`check.py`의 검사 강도.** 카드의 숫자는 브리프 어딘가에 같은 문자열("4" 등)만 있으면 통과합니다. 헤드라인 반복 검사는 문장 전체가 똑같을 때만 걸립니다. 팀 확인 PASS 줄에 "set … to true" 안내 문구가 그대로 찍혀 실패처럼 보입니다.
   - **개선 제안:** 숫자는 브리프 전체가 아니라 `key_numbers`의 `value` 목록과 정확히 맞는지 비교합니다. 헤드라인 반복은 완전히 같은 문장뿐 아니라 단어가 많이 겹치는 경우(예: 70% 이상)도 경고로 표시합니다. 안내 문구는 FAIL일 때만 출력하도록 바꿉니다.

**총평.** 설치가 가볍고 자동 QA가 강해서 사람이 미적 판단에만 집중할 수 있는 워크플로입니다. 중간 확인 단계와 AI가 의심 지점을 먼저 짚어 주는 방식도 사람의 검토 부담을 줄여 줍니다. 다음 개선 우선순위는 세 가지입니다. 첫째, 템플릿별 제약을 `AGENTS.md`와 `visual-content.md`에 문서화합니다. 둘째, 프로젝트 전용 템플릿(`compare`·`stat`)을 다른 프로젝트에도 쓸 수 있게 일반화합니다. 셋째, `check.py`의 숫자·반복 검사를 강화합니다.
