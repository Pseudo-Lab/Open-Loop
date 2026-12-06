# Week 10 · Maria의 워크플로에 대한 Sophie의 피드백

## 실행 내용

Maria의 `project-motion-generator`로 OpenLoop 프로젝트 소개 링크드인 모션 영상을 직접 만들어 보았습니다. 입력은 OpenLoop GitHub README(목표, 마일스톤, 주간 로드맵, 워크플로)와 가짜연구소 프로젝트 페이지 링크였고, 조건은 "영문 먼저", "기수·기간과 로드맵은 꼭 포함", "영상 안에는 URL을 넣지 않음" 세 가지였습니다. Claude Code에서 PLAYBOOK 순서대로 콘셉트·말장난·장면 구성과 스틸(주요 장면 정지 화면)을 먼저 확인해 승인한 뒤, `npm run make`로 전체 영상을 렌더했습니다.

레포에 이미 Maria가 만든 OpenLoop 영상(`projects/openloop`)이 있어서 그 폴더는 그대로 두고, 새 폴더 `projects/openloop-season13`에 따로 만들었습니다. 같은 프로젝트를 다른 사람이 만들면 어떻게 달라지는지 비교해 볼 수 있습니다.

녹색 점을 "하나의 프로젝트 이야기"로 정하고, 말장난은 TRANSLATION → RELATION(번역 그 이상, 관계)과 VIEWERS → REVIEWERS(글로벌 시청자를 GitHub 리뷰어로) 두 개를 썼습니다. 기수·기간·로드맵은 "Season 13 · 15 weeks" 아래 KICKOFF(10/5) → BUILD → CURATE → DEVELOP → SCALE → GRAND GATHERING(1/9) 순서로 넣었습니다.

결과물: [최종 영상](Result/OpenLoop-Season-13_final.mp4) (35.2초, 음악 포함) · [링크드인 포스트](Result/OpenLoop-Season-13_linkedin-post.txt) · [썸네일](Result/OpenLoop-Season-13_thumbnail.png) · [장면 모음](Result/OpenLoop-Season-13_review.png) · [영상 해설서](Result/OpenLoop-Season-13_GUIDE.md) · [검수 리포트](Result/OpenLoop-Season-13_REPORT.md)

## 잘된 점

- **절차가 분명함:** 입력 확인 → 콘셉트 → 스틸 승인 → 렌더 → 음악 → 포스트 순서가 PLAYBOOK과 스킬 문서에 똑같이 정리되어 있어서, 처음 쓰는 사람도 지금 어느 단계인지 헷갈리지 않았습니다. 특히 전체 렌더 전에 스틸부터 확인하는 단계 덕분에, 방향이 틀렸을 때 고치는 비용이 거의 들지 않았습니다.
- **자동화 범위가 넓음:** `npm run make` 한 번으로 영상 렌더, 루프 이음새 확인(첫 프레임과 마지막 프레임이 같은지), 글자가 화면 가장자리에 너무 붙지 않았는지 검사, 음악 시작 지점과 엔딩 사운드 맞추기, 음량 측정, 영상 해설서와 전달 폴더 생성까지 끝났습니다. 렌더는 약 1분이었고, 측정값(엔딩 사운드 오차 13ms, 음량 −15.8 LUFS)도 모두 기준 안이었습니다. 사람은 직접 보고 듣는 판단에만 집중하면 됐습니다.
- **수정이 쉬운 구조:** 장면을 그리는 코드(`film.ts`)와 각 구간을 몇 초 보여줄지 정하는 표(`timeline.ts`)가 나뉘어 있어서, "너무 빠르다", "읽기 전에 넘어간다" 같은 피드백은 장면 코드를 건드리지 않고 표의 숫자만 바꿔 고칠 수 있습니다. 피드백 유형별로 어디를 고치는지도 표로 정리되어 있습니다.
- **명확한 기준과 문서:** 말장난 기준(글자를 빼거나 더하기만으로 성립, 실제 있을 법한 문구)이 분명해서 아이디어가 좋은지 판단하기 쉬웠습니다. 음원 라이선스나 폰트 대체 같은 주의점도 미리 적혀 있었고, 자동으로 만들어지는 영상 해설서는 영어가 익숙하지 않은 팀원에게 영상을 설명할 때 바로 쓸 수 있었습니다.

## 막힌 점과 제안

1. **설치 확인:** 제 노트북에는 Node.js가 없어서, 필요한 프로그램이 다 있는지 점검하는 명령(`npm run doctor`)조차 실행되지 않았습니다. 이 점검 명령 자체가 Node로 만들어져 있어서, 가장 먼저 필요한 Node가 없다는 사실은 알려주지 못합니다. Node, 패키지, 렌더용 브라우저를 설치한 뒤에야 시작할 수 있었습니다. README 맨 위에 사전 설치 목록(Node 20 이상, ffmpeg, Python 패키지 librosa·numpy·pillow)을 적어 두면 좋겠습니다.

2. **Python이 두 개일 때 렌더가 멈춤:** 이 도구는 영상은 Node로 만들고, 장면 모음 이미지와 음악 분석은 Python으로 처리합니다. 그런데 제 Mac에는 Python이 두 개 있었습니다. 하나는 원래 쓰던 Anaconda의 Python(필요한 패키지가 설치됨)이고, 다른 하나는 Node를 설치할 때 함께 생긴 Homebrew의 Python(패키지가 없음)입니다. 컴퓨터는 `python3`를 실행할 때 미리 정해진 폴더 목록(PATH)을 앞에서부터 찾아서 먼저 나오는 Python을 씁니다. Node 설치 후 Homebrew 폴더가 목록 앞쪽에 오면서 패키지가 없는 Python이 선택되었고, 그래서 렌더가 장면 모음 이미지를 만드는 단계에서 "Pillow 패키지가 없다"는 오류로 멈췄습니다. 앞 단계에서는 잘 되던 것이 터미널 설정에 따라 갑자기 안 되는 것이라 원인을 찾기 어려웠고, Anaconda 폴더를 목록 맨 앞에 두어 해결했습니다. 점검 명령이 "어떤 Python을 쓰는지"(경로)를 함께 보여주거나, 사용할 Python을 직접 지정할 수 있는 설정이 있으면 같은 문제를 바로 알아챌 수 있을 것 같습니다.

3. **시즌 곡:** 음원 라이선스 때문에 배경음악 파일(`music/season-track.mp3`)을 각자 받아야 한다는 점은 이해했지만, 이것을 렌더 단계에서야 알게 되어 첫 결과물은 무음 영상이었습니다. 곡을 받은 뒤 렌더를 한 번 더 돌려 음악을 넣었습니다. 입력 확인 단계(PLAYBOOK §0)에 "시즌 곡을 받아 두었는지"를 체크 항목으로 넣으면 한 번에 끝낼 수 있겠습니다.

4. **결과물 공유:** 결과가 저장되는 `out/` 폴더 전체가 git에서 제외되어 있어서 영상, 해설서, 썸네일이 git에 올라가지 않습니다. 이번에도 결과 파일을 이 피드백 폴더의 `Result/`로 직접 복사했습니다. 결과를 원하는 폴더로 복사해 주는 옵션이 있으면 공유까지 자동으로 끝낼 수 있겠습니다.

5. **기타:**
   - 이미 있는 프로젝트의 두 번째 버전이나 국문 버전을 만들 때 폴더 이름을 어떻게 지을지(예: `openloop-v2`, `openloop-ko`) 규칙이 있으면 좋겠습니다.
   - 포스트 초안의 팀원 이름이 빈칸으로 남아 마지막에 직접 채웠습니다. 입력 단계에서 팀 구성도 함께 받으면 좋겠습니다.
   - 꼭 넣을 정보가 많아 35.2초가 되어 기준(30초 안팎)을 조금 넘었습니다. 정보가 많을 때 어디를 줄일지(예: 로드맵은 단계 이름만, 날짜는 엔드카드로) 가이드가 있으면 판단이 빨라질 것 같습니다.

## 정리

사람이 개입한 곳은 콘셉트와 스틸 승인, 음원 다운로드, 소리 확인, 팀 정보 입력 정도였고, 나머지는 문서와 스크립트만으로 진행되었습니다. 설치 확인, Python 경로, 시즌 곡 체크(1~3번)만 보완하면 처음 쓰는 사람이 막히는 지점이 대부분 사라지고, 다른 팀원도 문서만 보고 같은 품질의 영상을 재현할 수 있는 워크플로라고 생각합니다.

---

# Week 10 · Sophie's Feedback on Maria's Workflow (English)

## What I Did

I used Maria's `project-motion-generator` to make a LinkedIn motion video introducing the OpenLoop project. The inputs were the OpenLoop GitHub README (goals, milestones, weekly roadmap, workflow) and the Pseudo Lab project page link, with three conditions: "English first", "always include the season, period and roadmap", and "no URLs inside the video". In Claude Code I followed the PLAYBOOK order: I first reviewed and approved the concept, wordplay, scene plan and stills (freeze frames of key scenes), then rendered the full video with `npm run make`.

The repo already had Maria's own OpenLoop video (`projects/openloop`), so I left that folder as it was and made mine in a new folder, `projects/openloop-season13`. This makes it possible to compare how the same project turns out when someone else makes it.

The green dot became "one project story", and I used two wordplays: TRANSLATION → RELATION (beyond translation: relations) and VIEWERS → REVIEWERS (global viewers becoming GitHub reviewers). The season, period and roadmap appear under "Season 13 · 15 weeks" in the order KICKOFF (10/5) → BUILD → CURATE → DEVELOP → SCALE → GRAND GATHERING (1/9).

Results: [Final video](Result/OpenLoop-Season-13_final.mp4) (35.2 s, with music) · [LinkedIn post](Result/OpenLoop-Season-13_linkedin-post.txt) · [Thumbnail](Result/OpenLoop-Season-13_thumbnail.png) · [Scene overview](Result/OpenLoop-Season-13_review.png) · [Video guide](Result/OpenLoop-Season-13_GUIDE.md) · [QA report](Result/OpenLoop-Season-13_REPORT.md)

## What Worked Well

- **Clear process:** The order (check inputs → concept → approve stills → render → music → post) is laid out the same way in the PLAYBOOK and the skill document, so even a first-time user always knows which step they are on. Checking stills before the full render was especially useful: when the direction was wrong, fixing it cost almost nothing.
- **Broad automation:** A single `npm run make` rendered the video, checked the loop seam (whether the first and last frames match), checked that no text sat too close to the screen edges, lined up the music start and the ending sound, measured loudness, and created the video guide and delivery folder. Rendering took about one minute, and every measurement (ending sound off by 13 ms, loudness −15.8 LUFS) was within the standard. I only had to focus on judgments that need watching and listening.
- **Easy-to-edit structure:** The code that draws the scenes (`film.ts`) is separate from the table that sets how many seconds each section is shown (`timeline.ts`). Feedback such as "too fast" or "it moves on before I can read it" can be fixed by changing numbers in the table, without touching the scene code. Another table shows where to make the change for each type of feedback.
- **Clear standards and documentation:** The wordplay rules (it must work just by removing or adding letters, and be a phrase that could plausibly exist) are clear, so it was easy to judge whether an idea was good. Cautions such as music licensing and font substitution are written down in advance, and the automatically generated video guide can be used right away to explain the video to teammates who are less comfortable with English.

## Blockers and Suggestions

1. **Installation check:** My laptop didn't have Node.js, so even the command that checks whether all the required programs are installed (`npm run doctor`) wouldn't run. That check command is itself built with Node, so it can't tell you that Node, the very first requirement, is missing. I could only start after installing Node, the packages and the browser used for rendering. It would help to list the prerequisites at the very top of the README (Node 20 or later, ffmpeg, and the Python packages librosa, numpy and pillow).

2. **Rendering stops when there are two Pythons:** This tool makes the video with Node and handles the scene overview image and music analysis with Python. My Mac, however, had two Pythons: the Anaconda Python I had always used (with the needed packages installed), and a Homebrew Python that was installed along with Node (without those packages). When the computer runs `python3`, it searches a preset list of folders (PATH) from the front and uses the first Python it finds. After Node was installed, the Homebrew folder moved toward the front of that list, so the Python without the packages was picked, and the render stopped at the scene-overview step with a "Pillow package not found" error. Something that worked in earlier steps suddenly failed depending on terminal settings, so the cause was hard to find. I fixed it by putting the Anaconda folder at the front of the list. If the check command also showed which Python is being used (its path), or if there were a setting to choose the Python directly, this problem would be easy to spot right away.

3. **Season track:** I understood that, because of music licensing, each person has to download the background music file (`music/season-track.mp3`) themselves. But I only found this out at the render step, so my first result was a silent video. After getting the track, I ran the render again to add the music. Adding "Have you downloaded the season track?" to the input check (PLAYBOOK §0) would let this be done in one pass.

4. **Sharing results:** The whole `out/` folder where results are saved is excluded from git, so the video, guide and thumbnail are not uploaded to git. This time too, I copied the result files by hand into this feedback folder's `Result/`. An option to copy the results to a chosen folder would automate sharing as well.

5. **Other:**
   - A naming rule for folders would help when making a second version or a Korean version of an existing project (e.g., `openloop-v2`, `openloop-ko`).
   - Team member names were left blank in the draft post, so I filled them in at the end. It would be good to collect the team members in the input step as well.
   - There was a lot of required information, so the video came to 35.2 seconds, slightly over the standard (around 30 seconds). A guide on what to cut when there is a lot of information (e.g., show only stage names in the roadmap and move dates to the end card) would make that decision faster.

## Summary

A person only stepped in to approve the concept and stills, download the music, check the sound, and enter team information; everything else ran on the documents and scripts alone. If the installation check, the Python path and the season-track check (items 1–3) are improved, most of the points where first-time users get stuck would disappear. I think this is a workflow that other teammates could use to reproduce videos of the same quality just by following the documents.
