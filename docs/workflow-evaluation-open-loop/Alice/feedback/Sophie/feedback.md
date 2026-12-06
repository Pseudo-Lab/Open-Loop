# Week 10 · Alice의 워크플로에 대한 Sophie의 피드백

## 실행 내용

Alice의 현재 워크플로인 `linkedin-carousel-automated-v2`로 OpenLoop 프로젝트 소개 링크드인 캐러셀(넘겨 보는 4장짜리 정사각형 이미지 묶음)과 포스트 문구를 직접 만들어 보았습니다. 실행 환경은 Claude Code(레포를 내려받아 실행하는 방식)였고, SKILL.md에 적힌 순서를 그대로 따랐습니다.

입력은 워크플로가 요구하는 네 가지였습니다. GitHub README, 가짜연구소 프로젝트 페이지 주소, 프로젝트 페이지 내용 전체(제가 직접 복사해 붙여넣음), 표지 이미지입니다. 표지 이미지는 제가 가진 것이 없어서 Alice 폴더에 이미 들어 있는 OpenLoop 표지(`projects/openloop/inputs/project-cover.png`)를 그대로 썼습니다.

진행 순서는 다음과 같았습니다.
1. 두 자료를 대조해 프로젝트 요약(project brief)을 만들고 승인
2. 슬라이드 문구 후보 중에서 고르기. 1장(WHAT)의 한 줄 소개는 4개 후보 중 "Bringing open-source projects to global audiences.", 2장(WHY)의 제목은 4개 후보 중 "Global reach needs more than translation"을 골랐고, 나머지 문구는 제안된 그대로 승인
3. 렌더 스크립트로 SVG 4장과 PDF 생성
4. 포스트 문구 작성(112단어, 해시태그 8개)
5. 검수 기록 작성

실제 게시는 하지 않았습니다.

결과물: [캐러셀 PDF](Result/carousel-final.pdf) · 슬라이드 미리보기 [1 WHAT](Result/preview/page-1.png) · [2 WHY](Result/preview/page-2.png) · [3 HOW](Result/preview/page-3.png) · [4 LEARN MORE](Result/preview/page-4.png) · [링크드인 포스트](Result/linkedin-post.md) · [프로젝트 요약](Result/project-brief.md) · [확정 문구와 후보](Result/visual-content.md) · [렌더 입력 데이터](Result/carousel-data.json) · [검수 기록](Result/qa-summary.md) · [자료 출처](Result/source-information.md) · 편집용 SVG [01](Result/01-what.svg) · [02](Result/02-why.svg) · [03](Result/03-how.svg) · [04](Result/04-learn-more.svg)

## 잘된 점

- **사람이 정할 곳에서 확실히 멈춤:** 프로젝트 요약 승인, 문구 선택, 최종 게시 승인 세 곳에서 반드시 멈추게 되어 있어서, 사실 확인과 문구 선택은 제가 하고 나머지 반복 작업은 AI와 스크립트가 맡는 구조가 분명했습니다. 문구 후보도 3~4개씩 나오고 그중 하나를 추천해 주어서, 처음부터 직접 쓰는 것보다 고르기가 훨씬 쉬웠습니다.
- **사실을 지어내지 않는 규칙이 실제로 작동함:** "이름은 추측하지 말 것", "목표를 이미 이룬 것처럼 쓰지 말 것" 같은 규칙 덕분에, 프로젝트 페이지에 팀원 이름이 한글로만 있다는 점이 그냥 넘어가지 않고 저에게 확인 질문으로 돌아왔습니다. 두 자료를 대조하는 과정에서 README와 페이지가 서로 다른 부분(팀원 목록, 워크플로 순서, 일부 주차의 날짜와 온·오프라인 여부)도 찾아서 요약에 기록했는데, 이것은 OpenLoop 문서 자체를 고칠 때도 쓸모가 있습니다.
- **렌더가 빠르고 결과가 완성도 있음:** 문구가 확정된 뒤에는 명령 한 번으로 약 18초 만에 SVG 4장과 PDF 1개가 나왔고, 함께 들어 있는 검사 스크립트도 "정사각형 4장, PDF 4쪽"을 바로 확인해 주었습니다. 결과물은 가짜연구소 디자인(색, 글꼴, 로고, Season 13 표시)을 그대로 따르고, 글자가 잘리거나 겹치는 곳도 없었습니다. Figma에서 손으로 작업하던 v1에 비하면 디자인 시간이 거의 들지 않습니다.
- **문서 구조가 정리되어 있음:** 필요한 입력 4가지, 각 단계에서 만들 파일, 문구 길이 기준(예: WHY 제목 3~6단어), 포스트 형식(90~120단어, 해시태그 8개, 고정 마무리 문구)이 템플릿으로 정해져 있어서 결과물의 형식이 매번 같게 나올 것 같습니다. OpenLoop 예시 데이터가 있어서 처음 쓰는 사람이 완성된 모습을 미리 볼 수 있는 점도 좋았습니다.

## 막힌 점과 제안

1. **설치 확인이 렌더 단계에서야 됨:** 렌더 스크립트를 돌리려면 Python 3.10 이상과 Inkscape(SVG를 PDF로 바꿔 주는 무료 그림 프로그램)가 필요합니다. 그런데 제 Mac에서 기본으로 쓰는 Python은 Anaconda의 3.8이라 기준보다 오래된 버전이었고, Inkscape는 아예 없었습니다. 그래서 이 작업만을 위한 별도 Python 환경(다른 프로젝트에 영향을 주지 않는 독립된 설치 공간)을 Python 3.10으로 새로 만들고, Inkscape를 Homebrew로 설치한 뒤에야 렌더할 수 있었습니다. README에 필요한 프로그램은 적혀 있지만 설치 명령(예: `brew install --cask inkscape`)이나 지금 설치되어 있는지 확인하는 방법은 없습니다. 렌더 스크립트가 시작할 때 Inkscape가 있는지 검사해 주기는 하지만, 그 시점은 요약 승인과 문구 선택이 다 끝난 뒤라서 그때 막히면 앞에서 쓴 시간이 아깝습니다. 1단계(입력 확인)에서 Python 버전과 Inkscape 설치 여부를 먼저 점검하고, README 맨 위에 운영체제별 설치 명령을 적어 두면 좋겠습니다.

2. **표지 이미지가 무엇인지 처음에는 이해가 안 됨:** 표지 이미지는 꼭 필요한 입력으로 되어 있는데, 저는 처음에 이것이 무엇을 말하는지 몰랐습니다. 실제로는 1장(WHAT)의 오른쪽 상자에 들어가는 프로젝트 대표 그림입니다. 저는 가진 이미지가 없어서 Alice가 넣어 둔 OpenLoop 표지를 재사용했는데, 다른 프로젝트였다면 여기서 멈췄을 것입니다. 입력 안내에 "1장 오른쪽에 들어가는 대표 그림, 가로로 긴 이미지 권장(가로:세로 약 2:1), 프로젝트 페이지 썸네일이나 GitHub README의 배너를 써도 됨"처럼 한 줄 설명과 예시를 붙이고, 이미지가 없을 때 어떻게 할지도 적어 두면 좋겠습니다.

3. **팀원 영문 이름을 따로 물어봐야 함:** 슬라이드와 포스트에는 영문 이름이 들어가야 하는데, 프로젝트 페이지에는 팀원 이름이 대부분 한글로만 있고, README의 팀 표는 `@Alice`만 적혀 있고 나머지는 "TBD"였습니다. 워크플로 규칙상 이름을 추측할 수 없어서 영문 이름을 따로 확인받았습니다. 또 페이지에는 Runner가 세 명(손지혜, Woohyun Yun, 김성현)인데 최종 명단은 두 명이어서, 누구를 넣을지도 한 번 더 정해야 했습니다. 입력 템플릿(`example-input.md`)에 "팀원 영문 이름과 역할" 칸을 추가하면 이 확인 단계를 줄일 수 있겠습니다. OpenLoop README의 팀 표를 채워 두는 것도 방법입니다.

4. **눈으로 확인할 미리보기 이미지가 나오지 않음:** 워크플로는 렌더된 각 장을 눈으로 확인하라고 하지만, 결과물은 SVG와 PDF뿐이라 한눈에 보기 어려웠습니다. 편집용 SVG는 글자가 실제 글꼴 정보로 들어 있어서, 해당 글꼴이 컴퓨터에 설치되어 있지 않으면 다르게 보일 수 있습니다. 그래서 PDF를 한 쪽씩 나눈 뒤 Inkscape로 PNG 이미지로 바꿔서 확인했습니다(`Result/preview/`). 이때 PDF의 특정 쪽을 지정하는 옛 방식의 옵션은 현재 Inkscape 1.4에서는 인식되지 않아서 다른 방법을 찾아야 했습니다. 렌더 스크립트가 PNG 미리보기 4장을 함께 만들어 주면 검수와 공유(예: GitHub에서 바로 보기)가 훨씬 쉬워질 것 같습니다.

5. **작은 디자인 관찰:** 결과물은 전체적으로 깔끔했지만, 휴대폰 크기로 볼 때 눈에 띈 점이 있었습니다.
   - WHY/HOW 제목과 1장의 한 줄 소개는 글자 사이 간격이 매우 좁아서 단어가 조금 붙어 보입니다(예: "projects to").
   - 다음 장을 가리키는 화살표가 WHY 장과 HOW 장에서 위치가 조금 다릅니다.
   - 마지막 장의 "RUNNER" 표시는 두 명일 때도 단수형입니다.
   - GitHub 주소는 PDF 4쪽에서 클릭 링크로만 들어가 있고, 슬라이드에 글자로는 보이지 않습니다. 주소는 포스트 본문에 있으니 큰 문제는 아니지만, 템플릿 설명(LEARN MORE에 GitHub 링크 표시)과는 조금 다릅니다.

6. **기타:**
   - PDF로 바꾸는 동안 Inkscape가 경고 메시지를 많이 출력합니다(GitHub 링크 주소 관련). 결과는 정상인데 처음 보면 실패한 것처럼 보이므로, "이 경고는 무시해도 됨"이라고 README에 적어 두면 좋겠습니다.
   - README 예시대로 하면 결과가 Alice 워크플로 폴더 안의 `output/`에 저장됩니다. 이 폴더는 git에서 제외되어 있어서 공유하려면 결과를 직접 다른 곳에 복사해야 합니다(이번에도 이 피드백 폴더의 `Result/`로 옮겼습니다).

## 정리

사람이 개입한 곳은 프로젝트 페이지 복사, 팀원 영문 이름 확인, 요약 승인, 문구 두 개 선택 정도였고, 나머지 요약 작성, 문구 후보 제안, 렌더, 포스트 작성, 검수는 문서와 스크립트만으로 진행되었습니다. 설치 점검을 앞당기는 것과 표지 이미지·팀원 이름 안내(1~3번)만 보완하면 처음 쓰는 사람이 막히는 지점이 대부분 사라지고, 미리보기 이미지(4번)까지 나오면 다른 팀원도 문서만 보고 같은 품질의 캐러셀을 빠르게 만들 수 있는 워크플로라고 생각합니다.

---

# Week 10 · Sophie's Feedback on Alice's Workflow (English)

## What I Did

I used Alice's current workflow, `linkedin-carousel-automated-v2`, to make a LinkedIn carousel introducing the OpenLoop project (a set of four square images that readers swipe through) along with the post text. I ran it in Claude Code (the route where you download the repo and run it locally) and followed the steps in SKILL.md exactly as written.

The inputs were the four things the workflow requires: the GitHub README, the Pseudo Lab project page URL, the full project page content (which I copied and pasted by hand), and a cover image. I didn't have a cover image, so I used the OpenLoop cover already in Alice's folder (`projects/openloop/inputs/project-cover.png`).

The steps were:
1. Compare the two sources, write a project summary (project brief), and approve it
2. Choose the slide wording from the suggested options. For slide 1 (WHAT) I picked "Bringing open-source projects to global audiences." out of four options, and for the slide 2 (WHY) headline I picked "Global reach needs more than translation" out of four options; the rest of the wording was approved as suggested
3. Generate four SVGs and a PDF with the render script
4. Write the post text (112 words, 8 hashtags)
5. Write the QA record

Nothing was actually published.

Results: [Carousel PDF](Result/carousel-final.pdf) · Slide previews [1 WHAT](Result/preview/page-1.png) · [2 WHY](Result/preview/page-2.png) · [3 HOW](Result/preview/page-3.png) · [4 LEARN MORE](Result/preview/page-4.png) · [LinkedIn post](Result/linkedin-post.md) · [Project brief](Result/project-brief.md) · [Final wording and options](Result/visual-content.md) · [Render input data](Result/carousel-data.json) · [QA record](Result/qa-summary.md) · [Sources](Result/source-information.md) · Editable SVGs [01](Result/01-what.svg) · [02](Result/02-why.svg) · [03](Result/03-how.svg) · [04](Result/04-learn-more.svg)

## What Worked Well

- **It reliably stops where a person should decide:** The workflow always stops at three points (approving the project brief, choosing the wording, and final approval to publish), so the split was clear: I checked facts and chose wording, and the AI and scripts handled the repetitive work. It also offers 3–4 wording options and recommends one, which made choosing much easier than writing from scratch.
- **The rule against making up facts actually works:** Thanks to rules like "never guess names" and "don't present goals as if they were already achieved", the fact that team member names appear only in Korean on the project page wasn't glossed over; it came back to me as a question. While comparing the two sources, it also found and recorded where the README and the project page disagree (the team list, the order of the workflow, and the dates and online/offline format of some weeks), which is useful for fixing the OpenLoop documents themselves.
- **Fast rendering and polished results:** Once the wording was final, one command produced four SVGs and one PDF in about 18 seconds, and the included check script immediately confirmed "four square images, four PDF pages". The results follow the Pseudo Lab design (colors, fonts, logo, Season 13 mark), with no text cut off or overlapping. Compared with v1, where the design was done by hand in Figma, it takes almost no design time.
- **Well-organized documents:** The four required inputs, the files to produce at each step, the wording length rules (e.g., a WHY headline of 3–6 words), and the post format (90–120 words, 8 hashtags, a fixed closing line) are all set in templates, so the results should come out in the same format every time. The OpenLoop example data also lets a first-time user see what the finished result looks like in advance.

## Blockers and Suggestions

1. **The setup check only happens at the render step:** The render script needs Python 3.10 or later and Inkscape (a free drawing program that converts SVG to PDF). But the Python my Mac uses by default is Anaconda's 3.8, older than required, and Inkscape wasn't installed at all. So I had to create a separate Python environment just for this job with Python 3.10 (an independent install space that doesn't affect other projects) and install Inkscape with Homebrew before I could render. The README lists the required programs, but gives no install commands (e.g., `brew install --cask inkscape`) and no way to check whether they're already installed. The render script does check for Inkscape when it starts, but by then the brief has been approved and the wording chosen, so getting stuck at that point wastes the time already spent. It would help to check the Python version and Inkscape in step 1 (checking inputs), and to put install commands for each operating system at the top of the README.

2. **At first I didn't understand what the cover image was:** The cover image is a required input, but at first I didn't know what it meant. It is actually the project's main picture, shown in the box on the right of slide 1 (WHAT). I didn't have one, so I reused the OpenLoop cover Alice had included; for any other project I would have been stuck here. It would help to add a one-line explanation and an example to the input instructions, such as "the main picture shown on the right of slide 1; a wide image is recommended (width:height about 2:1); the project page thumbnail or the GitHub README banner works", and to say what to do if there is no image.

3. **English names of team members had to be asked for separately:** The slides and post need English names, but the project page lists most team member names only in Korean, and the README's team table lists only `@Alice`, with the rest marked "TBD". The workflow's rules don't allow guessing names, so I had to confirm the English names separately. Also, the page lists three Runners (손지혜, Woohyun Yun, 김성현) while the final list had two, so I had to decide once more who to include. Adding a "team members' English names and roles" field to the input template (`example-input.md`) would cut down this confirmation step. Filling in the team table in the OpenLoop README would also help.

4. **No preview images to check by eye:** The workflow says to check each rendered slide by eye, but the outputs are only SVGs and a PDF, which are hard to view at a glance. The editable SVGs store text with real font information, so they can look different if those fonts aren't installed on the computer. So I split the PDF into single pages and converted them to PNG images with Inkscape to check them (`Result/preview/`). The older option for choosing a specific PDF page isn't recognized by the current Inkscape 1.4, so I had to find another way. If the render script also produced four PNG previews, checking and sharing (e.g., viewing directly on GitHub) would be much easier.

5. **Small design observations:** The results were clean overall, but a few things stood out when viewed at phone size.
   - The WHY/HOW headlines and the slide 1 sentence use very tight letter spacing, so words look slightly squeezed together (e.g., "projects to").
   - The arrow pointing to the next slide sits in a slightly different position on the WHY slide and the HOW slide.
   - The "RUNNER" label on the last slide stays singular even with two runners.
   - The GitHub address is included only as a clickable link on page 4 of the PDF and isn't visible as text on the slide. The address is in the post, so it's not a big problem, but it differs slightly from the template description (show the GitHub link on LEARN MORE).

6. **Other:**
   - Inkscape prints a lot of warning messages while converting to PDF (about the GitHub link address). The result is fine, but at first glance it looks like a failure, so it would help to note in the README that "these warnings can be ignored".
   - Following the README example saves the results in `output/` inside Alice's workflow folder. This folder is excluded from git, so to share the results you have to copy them elsewhere yourself (this time I moved them into this feedback folder's `Result/`).

## Summary

A person only stepped in to copy the project page, confirm the team members' English names, approve the brief, and choose two pieces of wording; the rest (writing the brief, suggesting wording options, rendering, writing the post, and QA) ran on the documents and scripts alone. If the setup check is moved earlier and guidance on the cover image and team names is added (items 1–3), most of the points where first-time users get stuck would disappear. With preview images as well (item 4), I think this is a workflow other teammates could use to make carousels of the same quality quickly, just by following the documents.
