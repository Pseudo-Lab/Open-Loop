# Week 10 · Sophie의 워크플로에 대한 Maria의 피드백

<!-- 어떤 입력으로 실행했는지, 잘된 점과 막힌 점은 무엇이었는지 줄글로 적으세요. 구체적인 예가 있다면 Result/에 올린 파일을 본문에서 링크하세요. -->

**입력과 환경.** `prompts/master-prompt.md`의 단계를 Claude Code에서 실행했습니다(2026-12-06, 커밋 `b77f8a9`). 대상은 OpenLoop이고, 입력은 GitHub README와 프로젝트 페이지 텍스트입니다. 페이지는 PDF로 저장하지 않고 앱 내장 브라우저로 텍스트를 가져왔습니다. 1번 게이트에서는 팀원 3명(Alice Chang / Maria Kim, Sophie Son), 커버 훅 "What if every Pseudo Lab project could speak to the world?", README 기준의 워크플로 순서, Discord Room-AK를 직접 정했습니다. 이 결정들은 [project-brief.md](Result/openloop/project-brief.md)의 `decisions`에 저장돼 있습니다. 같은 시간에 Alice 워크플로와 병렬로 돌렸고, Sophie 쪽은 에이전트 작업 기준 약 10분 걸렸습니다(`build.py` 약 7초, `check.py` 1초 미만).

**잘된 점.** 설치가 가볍습니다. Pillow와 Playwright Chromium만 있으면 되고, Inkscape 같은 외부 앱이 필요 없습니다. 카피 승인 전에 빠른 빌드로 넘침과 겹침을 먼저 확인하는 순서가 좋았습니다. 이번에는 첫 빌드에서 바로 통과했습니다. 자동 QA는 대비, 최소 글씨 크기(24px), 텍스트 넘침과 겹침을 실제 브라우저로 측정합니다([qa_report.txt](Result/openloop/qa_report.txt) 9 PASS). `check.py`는 브리프·카드·캡션을 서로 대조합니다([check_report.txt](Result/openloop/check_report.txt) 9 PASS). [contact_sheet.png](Result/openloop/contact_sheet.png)가 기본으로 나와서 시각 검토가 빨랐습니다. 카드마다 큰 숫자나 도식 같은 초점이 하나씩 있어서 정보 전달력이 높고, 마지막 카드에 레포 링크와 참여 방법까지 들어갑니다. 결정 사항을 브리프에 저장해 다음 실행 때 다시 묻지 않게 한 설계도 재사용성 면에서 좋습니다. 산출물: [carousel.pdf](Result/openloop/carousel.pdf), [figma/](Result/openloop/figma/), [linkedin-post.md](Result/openloop/linkedin-post.md), [run-log.md](Result/openloop/run-log.md).

**막힌 점.**
1. **팀원 정보가 크게 다름.** 프로젝트 페이지의 팀원 목록은 "한 명이 하차한" 수준이 아니라 사실상 다른 명단입니다(한글 이름 + 하차 인원 포함). 사람이 이름을 확인하는 게이트가 꼭 필요하다는 게 이번 실행으로 확인됐습니다.
2. **문서와 실제 동작이 다른 부분.** 프롬프트는 `examples/<project>/`에서 작업하라고 하지만 실제로는 어느 폴더에서든 동작합니다. 브리프 템플릿은 `hook_options`·`memorable_line_options`를 쓰는데 예시 브리프는 `audience_hook`·`memorable_line` 단일 필드를 씁니다. 페이지를 PDF 대신 텍스트로 넣었을 때 적을 필드도 없습니다.
3. **템플릿 제약을 코드에서 찾아야 함.** terminal 카드의 이슈는 최대 3개, 칩 너비는 글자 수로 추정, `flow.highlight`의 의미 같은 제약을 알려면 `build.py`를 읽어야 합니다. `compare`·`stat`은 Sim2Real 프로젝트 전용 그림(SIM/REAL 등)에 묶여 있어서, 템플릿 10개 중 다른 프로젝트에 실제로 쓸 수 있는 건 6개 정도입니다.
4. **`check.py`의 검사 강도.** 카드의 숫자는 브리프 어딘가에 같은 문자열("4" 등)만 있으면 통과합니다. 헤드라인 반복 검사는 문장 전체가 똑같을 때만 걸립니다. 팀 확인 PASS 줄에 "set … to true" 안내 문구가 그대로 찍혀 실패처럼 보입니다.
5. **세부 사항.** 캡션 훅 2안을 적을 자리가 템플릿에 없습니다. 프로젝트 페이지 링크에서 `?tab=home`이 빠집니다. 2번 카드는 헤드라인과 패널 사이 여백이 크고, 1번 카드는 네 줄짜리 헤드라인 때문에 루프 패널이 아래로 밀립니다.
6. **게이트 진행.** 카드 문구(2번)와 컨택트 시트(4번)는 수정 없이 승인했고, 캡션 훅은 1안으로 확정했습니다. 2번 카드 여백과 1번 카드 패널 위치도 그대로 두기로 했습니다. 게시 시점의 @멘션과 게시 계정 결정만 남아 있습니다. [run-log.md](Result/openloop/run-log.md)에 기록돼 있습니다.

**총평.** 설치가 가볍고 자동 QA가 강해서 사람이 미적 판단에만 집중할 수 있는 워크플로입니다. 결과물 완성도도 이번 실행에서 가장 높았습니다. 다음 개선 우선순위는 템플릿별 제약을 `visual-content.md`에 문서화하는 것, 프로젝트 전용 템플릿을 일반화하는 것, `check.py`의 숫자·반복 검사를 강화하는 것입니다.
