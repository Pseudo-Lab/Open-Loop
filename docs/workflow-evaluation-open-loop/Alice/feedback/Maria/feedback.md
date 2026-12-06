# Week 10 · Alice의 워크플로에 대한 Maria의 피드백

<!-- 어떤 입력으로 실행했는지, 잘된 점과 막힌 점은 무엇이었는지 줄글로 적으세요. 구체적인 예가 있다면 Result/에 올린 파일을 본문에서 링크하세요. -->

**입력과 환경.** `linkedin-carousel-automated-v2`를 Claude Code에서 저장소 기반으로 실행했습니다(2026-12-06, 커밋 `b77f8a9`). 대상 프로젝트는 OpenLoop이고, 입력은 GitHub README, 프로젝트 페이지 텍스트, 기존 픽스처의 커버 이미지(`projects/openloop/inputs/project-cover.png`)입니다. 워크플로는 페이지 내용을 "수동 복사"하라고 요구하지만, 이번에는 앱 내장 브라우저로 페이지 텍스트를 가져와 사람이 확인하는 방식을 썼습니다. 이 점은 규칙과 다르게 진행한 부분이라 [project-brief.md](Result/project-brief.md)에 기록해 두었습니다.

**잘된 점.** 승인 게이트(브리프 → WHAT/WHY 선택 → 렌더링 → 최종 승인)가 명확해서 사람이 무엇을 결정해야 하는지 바로 알 수 있었습니다. WHAT 3안, WHY 3안 중 하나를 고르는 방식 덕분에 판단이 빨랐고, 골라 둔 문구는 [visual-content.md](Result/visual-content.md)와 [carousel-data.json](Result/carousel-data.json)에 그대로 고정됐습니다. JSON 스키마가 있어 데이터 형식이 흔들리지 않았고, 의존성을 설치한 뒤에는 `render-carousel.py` 한 번으로 SVG 4장과 PDF가 나왔습니다. `validate-carousel.py`도 통과했습니다([output/](Result/output/), [미리보기](Result/preview/contact_sheet.png)). 브랜드 레이아웃이 안정적이고, 고른 문구가 잘리거나 겹치지 않고 들어갔습니다. 캡션 템플릿은 길이·CTA·해시태그 규칙이 구체적이어서 첫 시도에 111단어, 해시태그 8개로 기준을 맞췄습니다([linkedin-post.md](Result/linkedin-post.md)).

**막힌 점.**
1. **Inkscape 필수.** PDF를 만들려면 Inkscape CLI가 있어야 해서 Homebrew로 앱 전체를 설치해야 했습니다. 처음 실행하는 사람에게는 가장 큰 진입 장벽입니다. 렌더링 중 "URI is not an absolute file URI" 경고가 여러 줄 나오는데, 실패가 아닌데도 실패처럼 보여서 헷갈립니다. README에 "무시해도 되는 경고"라고 한 줄 적어 두면 좋겠습니다.
2. **4번 카드에 GitHub 링크가 보이지 않음.** `visual-content.md` 스펙에는 LEARN MORE 카드에 Project Link가 들어가야 한다고 되어 있지만, 렌더러는 URL을 링크 대상으로만 넣고 화면에는 표시하지 않습니다. 템플릿과 렌더러 중 하나를 맞춰야 합니다.
3. **모바일 가독성.** 4번 카드의 BUILDER/RUNNER 이름 글씨가 모바일 크기에서 읽기 어려울 정도로 작습니다. `visual-qa.md`가 모바일 크기 점검을 요구하지만, 자동 검사에는 최소 글씨 크기 항목이 없습니다.
4. **미리보기 도구 부재.** `validate-carousel.py`는 페이지 수와 크기만 확인합니다. 렌더링 결과를 사람이 보려면 SVG를 직접 열거나 PNG로 바꿔야 합니다. 이번에는 컨택트 시트를 직접 만들었는데, 이런 기능이 기본으로 있으면 QA가 훨씬 빨라질 것 같습니다.
5. **커버 이미지 필수.** 커버가 없으면 진행할 수 없는데, 커버를 어디서 구하는지 안내가 없습니다. 이번에는 기존 픽스처 이미지를 재사용했습니다.
6. **WHY 포인트 줄바꿈.** WHY 포인트가 3–6단어 규칙 안이어도 5–6단어면 두 줄로 넘어갑니다. 실제 레이아웃에 맞는 기준은 "4–5단어 권장"에 가깝습니다.

**총평.** 승인 단계 설계와 결정론적 렌더링은 다른 프로젝트에도 그대로 쓸 수 있을 만큼 탄탄합니다. 다만 설치 장벽(Inkscape), 스펙과 렌더러가 다른 부분(링크 표시), 시각 QA 자동화가 다음 개선 우선순위로 보입니다. 상세 체크 결과는 [qa-summary.md](Result/qa-summary.md)에 있습니다.
