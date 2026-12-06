# Week 10 · Maria의 워크플로에 대한 Sophie의 피드백

## 어떤 입력으로 실행했는지

Maria의 `project-motion-generator`로 OpenLoop 프로젝트 소개 링크드인 모션 영상을 직접 만들어 보았습니다. 입력은 OpenLoop GitHub README(목표, 마일스톤, 주간 로드맵, 워크플로)와 가짜연구소 프로젝트 페이지 링크였고, 조건은 "영문 먼저", "기수·기간과 로드맵은 꼭 포함", "영상 안에는 URL을 넣지 않음" 세 가지였습니다. Claude Code에서 레포의 `CLAUDE.md` → `PLAYBOOK.md` → `project-motion` 스킬 순서를 그대로 따랐고, 콘셉트·말장난·비트맵과 스틸을 먼저 확인한 뒤 승인하고 전체 렌더(`npm run make`)를 돌렸습니다.

레포에 이미 Maria가 만든 `projects/openloop`(LOCAL ONLY → GLOBAL, OPENREL, LOOP → POOL)가 있어서, 그 폴더는 건드리지 않고 `projects/openloop-season13`이라는 새 슬러그로 만들었습니다. 같은 프로젝트를 다른 사람이 다시 만들었을 때 얼마나 다른 결과가 나오는지도 함께 볼 수 있었습니다.

## 결과물

- 최종 영상 (35.2초, 1080×1350, 60fps, 음악 포함): [OpenLoop-Season-13_final.mp4](Result/OpenLoop-Season-13_final.mp4)
- 링크드인 포스트 초안: [OpenLoop-Season-13_linkedin-post.txt](Result/OpenLoop-Season-13_linkedin-post.txt)
- 썸네일(엔드카드): [OpenLoop-Season-13_thumbnail.png](Result/OpenLoop-Season-13_thumbnail.png) · 주요 장면 모음: [OpenLoop-Season-13_review.png](Result/OpenLoop-Season-13_review.png)
- 영상 해설서(장면별 해설·말장난 해설·키워드): [OpenLoop-Season-13_GUIDE.md](Result/OpenLoop-Season-13_GUIDE.md) · 자동 검수 리포트: [OpenLoop-Season-13_REPORT.md](Result/OpenLoop-Season-13_REPORT.md)
- 영상 소스 코드: [`Maria/project-motion-generator/projects/openloop-season13/`](../../../../../Maria/project-motion-generator/projects/openloop-season13/)

녹색 점을 "하나의 프로젝트 이야기"로 정하고, 말장난은 TRANSLATION → RELATION(번역 그 이상, 관계)과 VIEWERS → REVIEWERS(글로벌 시청자를 GitHub 리뷰어로) 두 개를 썼습니다. 요청한 기수·기간·로드맵은 "Season 13 · 15 weeks" 헤더 아래 KICKOFF(10/5) → BUILD → CURATE → DEVELOP → SCALE → GRAND GATHERING(1/9) 레일로 넣었습니다.

## 잘된 점

가장 좋았던 점은 절차가 분명하다는 것입니다. 입력 확인 → 콘셉트·말장난·비트맵 → 스틸 승인 → 렌더 → 피드백 → 음악 → 포스트 순서가 PLAYBOOK과 스킬에 똑같이 적혀 있어서, 처음 쓰는 사람도 어디까지 왔는지 헷갈리지 않았습니다. 특히 전체 렌더 전에 스틸부터 확인받는 단계 덕분에, 콘셉트를 고치는 비용이 거의 들지 않았습니다.

`npm run make` 한 번으로 렌더(4개 병렬), 루프 이음새 확인(첫 프레임 = 마지막 프레임), 안전 영역 검사, 음악 정렬과 엔딩 sting 착지, 라우드니스 측정, GUIDE.md와 전달 폴더 생성까지 자동으로 끝나는 점도 인상적이었습니다. 이번 실행에서는 2,112프레임 렌더가 약 1분 걸렸고, sting 착지 오차 13ms, −15.8 LUFS, 트루피크 −1.5 dB로 모두 기준 안에 들어왔습니다. 사람은 소리를 직접 듣고 판단하는 일에만 집중하면 되었습니다.

장면 코드(`film.ts`)와 속도(`timeline.ts`)가 분리되어 있는 구조도 좋았습니다. "빠르다", "읽기 전에 넘어간다" 같은 피드백을 장면을 건드리지 않고 홀드 길이만으로 고칠 수 있고, 피드백 유형별로 어디를 고치는지 표로 정리되어 있어서 반복 작업이 쉬웠습니다. 말장난 기준(글자를 빼거나 더하기만으로 성립, 실제 있을 법한 문구)이 명확해서 아이디어의 품질을 판단하기도 쉬웠고, 자동 생성되는 GUIDE.md는 영어가 익숙하지 않은 팀원에게 영상을 설명할 때 바로 쓸 수 있었습니다. 음원 라이선스(재배포 금지, git 제외)와 폰트 대체 같은 함정이 미리 문서화되어 있는 것도 큰 도움이 되었습니다.

## 막힌 점과 제안

**1. 실행 환경 준비.** 제 노트북에는 Node.js가 없어서 `npm run doctor`조차 실행되지 않았습니다(`npm: command not found`). doctor는 Node가 있어야 돌아가기 때문에, 가장 먼저 필요한 Node 설치 여부는 알려주지 못합니다. Homebrew로 Node를 설치하고 `npm install`, Playwright Chromium을 받은 뒤에야 시작할 수 있었습니다. README 맨 위에 "사전 설치: Node 20+, ffmpeg, Python(librosa·numpy·pillow)"를 한 줄로 적어 두거나, Node 없이도 도는 셸 스크립트로 1차 확인을 하면 좋겠습니다.

**2. Python 경로 충돌.** Homebrew 경로를 PATH 앞에 두자 `python3`가 Homebrew Python을 가리키게 되었고, Pillow가 없어서 `make`가 `sheets.py` 단계에서 멈췄습니다. 제 환경은 Anaconda에 패키지가 설치되어 있었기 때문에 PATH 순서를 바꿔서 해결했습니다. doctor가 확인하는 Python과 make가 실제로 쓰는 Python이 같다는 보장이 없으니, `PYTHON` 환경 변수로 경로를 지정할 수 있게 하거나 doctor가 사용하는 Python 경로를 함께 출력해 주면 좋겠습니다.

**3. 시즌 곡 다운로드.** 라이선스 때문에 `music/season-track.mp3`를 각자 받아야 한다는 점은 이해했지만, 이것을 렌더 단계에서야 알게 되어 첫 결과물은 무음 영상이었습니다. 곡을 받은 뒤 다시 make를 돌려 음악을 넣었습니다. 입력 확인(PLAYBOOK §0) 단계에 "시즌 곡을 받아 두었는지"를 체크 항목으로 넣으면 한 번에 끝낼 수 있을 것 같습니다.

**4. 이미 있는 프로젝트를 다시 만들 때.** `projects/openloop`이 이미 있어서, 기존 것을 수정할지 새 버전을 만들지 판단이 필요했습니다. 이번에는 새 슬러그로 만들었지만, 같은 프로젝트의 두 번째 버전이나 국문 버전의 이름 규칙(예: `<slug>-v2`, `<slug>-ko`)과 기존 결과물을 존중하는 방식이 PLAYBOOK에 한 줄 있으면 좋겠습니다.

**5. 결과물 공유.** `out/` 폴더 전체가 `.gitignore`에 들어 있어서 영상, GUIDE.md, 썸네일이 git에 올라가지 않습니다. 이번에도 전달 폴더의 파일을 이 피드백 폴더의 `Result/`로 직접 복사했습니다. `deliver.ts`에 복사할 대상 폴더를 인자로 줄 수 있으면 공유 단계까지 자동화될 것 같습니다.

**6. 포스트의 팀 정보.** 포스트 초안에 팀원 이름이 `[Runner names to verify]` 자리표시자로 남아 있어서 마지막에 직접 채웠습니다. 입력 단계에서 팀 구성(역할과 이름)도 함께 받으면 포스트를 완성된 상태로 받을 수 있습니다.

**7. 영상 길이.** 기수·기간·로드맵을 모두 넣고 읽는 시간을 넉넉히 주다 보니 35.2초가 되어 PLAYBOOK의 기준(30초 안팎)을 조금 넘었습니다. 꼭 들어갈 정보가 많은 프로젝트에서 어디를 줄일지(예: 로드맵은 단계 이름만, 날짜는 엔드카드로) 가이드가 있으면 판단이 빨라질 것 같습니다.

## 정리

사람이 개입한 곳은 콘셉트와 스틸 승인, 시즌 곡 다운로드, 소리 확인, 포스트의 팀 정보 입력 정도였고, 나머지는 문서와 스크립트만으로 진행되었습니다. 환경 준비만 해결되면 다른 팀원이 문서만 보고도 같은 품질의 영상을 재현할 수 있는 워크플로라고 생각합니다. 위의 1~3번(설치 확인, Python 경로, 시즌 곡 체크)을 먼저 보완하면 처음 쓰는 사람이 막히는 지점이 대부분 사라질 것 같습니다.
