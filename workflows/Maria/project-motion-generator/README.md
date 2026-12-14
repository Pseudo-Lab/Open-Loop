# project-motion-generator

가짜연구소 프로젝트 소개 모션 영상 엔진. 녹색 점 하나로 이어지는 4:5 루프 영상 + 시즌 음악 + 엔딩 사운드 로고.

## 처음 쓰는 사람: 3단계

### 미리 설치할 것
| 도구 | 용도 | macOS | Windows (PowerShell) |
|---|---|---|---|
| Node.js 20 이상 | 영상 렌더·스크립트 | `brew install node` 또는 [nodejs.org](https://nodejs.org) | `winget install OpenJS.NodeJS.LTS` |
| ffmpeg | 영상·음악 합치기 | `brew install ffmpeg` | `winget install Gyan.FFmpeg` |
| Python 3 + librosa·numpy·pillow | 음악 분석·장면 모음 이미지 | `python3 -m pip install librosa numpy pillow` | `python -m pip install librosa numpy pillow` |
| 시즌 곡 `music/season-track.mp3` | 배경음악 (레포에 없음) | `music/README.md`의 Pixabay 링크에서 받기 | 같음 |

- Windows에서 `winget`으로 설치한 뒤에는 **PowerShell을 새로 열어야** 명령이 잡힙니다.
- Windows에서 `python`을 쳤을 때 Microsoft Store가 열리면 실제 Python이 아닙니다. `winget install Python.Python.3.12`로 설치하세요.
- Windows에서 `npm`이 `npm.ps1 cannot be loaded because running scripts is disabled`로 실패하면, PowerShell 기본 실행 정책 때문입니다. 한 번만 실행하세요: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` (또는 `npm` 대신 `npm.cmd`)
- Windows에서는 레포를 **짧은 경로**(예: `C:\dev`)에 받으세요. 깊은 폴더에 받으면 경로 길이 제한(260자)에 걸려 일부 파일이 받아지지 않을 수 있습니다.
- 시즌 곡이 없으면 **음악 없는 영상**만 나옵니다. 렌더 전에 받아 두세요.

**1. 받기 · 설치 · 점검**

이 워크플로는 [Open-Loop](https://github.com/Pseudo-Lab/Open-Loop) 레포의 `workflows/Maria/project-motion-generator` 폴더에 있습니다.
```bash
git clone https://github.com/Pseudo-Lab/Open-Loop.git
cd Open-Loop/workflows/Maria/project-motion-generator
```
먼저 **사전 점검**을 돌립니다. Node가 없어도 실행되고, 빠진 것과 설치 명령을 알려 줍니다. 모두 통과하면 이어서 `npm run doctor`까지 실행합니다.
```bash
sh scripts/check-setup.sh                                          # macOS · Linux
powershell -ExecutionPolicy Bypass -File scripts\check-setup.ps1  # Windows
```
빠진 게 있으면 설치한 뒤 패키지를 받습니다. 한 줄이라도 실패하면 거기서 멈추도록 `&&`로 이어 붙였습니다.
```bash
npm install && npx playwright install chromium && npm run doctor
```
Windows PowerShell 5.1(기본 `powershell`)은 `&&`를 지원하지 않으니 이렇게 입력하세요.
```powershell
npm install; if ($?) { npx playwright install chromium }; if ($?) { npm run doctor }
```
- `npm run doctor`는 **어떤 Python을 쓰는지 경로까지** 보여 줍니다. Python이 여러 개인 컴퓨터(예: Anaconda + Homebrew)에서는 패키지가 없는 쪽이 잡혀 렌더 중간에 멈출 수 있습니다. 그럴 땐 패키지가 깔린 Python을 직접 지정하세요.
  ```bash
  export PYTHON=/opt/miniconda3/bin/python3       # macOS · Linux (터미널 설정 파일에 넣으면 고정)
  $env:PYTHON = "C:\Python312\python.exe"         # Windows PowerShell
  ```
  모든 스크립트(`npm run make`, `npm run doctor`)가 이 Python을 씁니다.
- `Missing script: "doctor"`가 뜨면 이 폴더 밖에서 실행한 것입니다. `pwd`로 확인하세요.

**2. Codex 또는 Claude Code로 영상 만들기**

**Codex**에서 작업 폴더를 선택할 때는 복제한 `Open-Loop` 안의 **`workflows/Maria/project-motion-generator`** 폴더를 열고 새 대화를 시작하세요. 터미널에서는 1단계에서 이동한 폴더에서 `codex`를 실행하면 됩니다. Codex는 이 폴더의 [AGENTS.md](./AGENTS.md)를 자동으로 읽습니다.

새 대화에서 이렇게 물어보세요.

```text
이 프로젝트에서 전체 렌더 전에 무엇을 승인받아야 해?
```

**스틸 이미지 4장을 먼저 보여 주고 사용자 승인을 받은 뒤 전체 영상을 렌더한다**는 답이 나오면 지침이 적용된 것입니다.

**Claude Code**도 같은 폴더에서 `claude`를 실행하세요. Claude Code는 `CLAUDE.md`와 `.claude/skills/project-motion`을 읽습니다. 아래 질문으로 스킬을 확인하세요.

```
지금 쓸 수 있는 스킬 중에 project-motion 있어? 이름 그대로 알려줘.
```
이름이 **정확히 `project-motion`**이어야 합니다. `pseudolab-project-motion` 같은 다른 이름이 나오면 폴더 밖에서 열었거나, 계정에 남아 있는 **예전 버전 스킬**이 대신 걸린 것입니다 — 그 경우 옛 레포 이름(`pseudolab-motion`)을 들고 엉뚱한 설치 안내를 하니, 폴더를 다시 확인하고 예전 스킬은 지우세요.

두 도구 모두 아래 틀로 요청합니다. **다섯 가지를 처음에 같이 주면** 되묻지 않고 바로 기획에 들어갑니다. 웹 채팅만 쓴다면 기획과 스틸 검토를 진행하고, 전체 렌더(`npm run make`)는 1단계의 점검을 마친 로컬 환경에서 실행하세요.
```
<프로젝트 README 링크 또는 계획서 붙여넣기>

이 프로젝트를 소개하는 링크드인 모션 영상을 만들어줘.
- 언어: 영문 먼저 (국문은 나중에 별도 버전)
- 꼭 들어갈 것: <기수·기간 / 로드맵 / 참여 방법 중 필수인 것>
- 포스트용 링크: <GitHub·프로젝트 페이지>   # 영상 안에는 URL을 넣지 않음
- 팀 구성: <Builder · Runner 이름>              # 포스트 본문 멘션용
콘셉트·말장난·비트맵이랑 스틸부터 보여줘.
```
진행 순서는 **기획 → 스틸 4장 확인 → 렌더 → 피드백 → 음악 → 해설서**이고, **스틸 단계에서 한 번 멈춰 승인을 받습니다.** 피드백은 그대로 말하면 됩니다: "전체 1.2배 느리게", "이 장면 읽기 전에 넘어가", "여기가 너무 정적이야", "글씨가 작아".

알아둘 것
- Claude는 **소리를 못 듣습니다.** 음악·sting은 수치(착지 오차·LUFS)로만 검수하니, 최종 확인은 이어폰과 폰 스피커로 직접 하세요.
- 시즌 곡이 없으면 무음 `video.mp4`까지만 나옵니다 (위 1단계 참고).
- 기획을 건너뛰고 바로 렌더하려 하면 `PLAYBOOK.md 순서대로 진행해`라고 하면 됩니다.

**3. 직접 하기 (2번으로 충분합니다 — 엔진을 직접 만지거나 디버깅할 때)**
```bash
npm run new -- my-project      # projects/_template 복사
# projects/my-project/film.ts(장면) · timeline.ts(속도) · project.ts(문구·해설·음악 시점) 수정
npm run build -- my-project && npm run stills -- my-project stills && python3 scripts/sheets.py out/my-project   # PYTHON을 지정했다면 그 Python으로
npm run make -- my-project     # 빌드 → 스틸 → 영상 → 음악 → REPORT.md · GUIDE.md
```
**브라우저 미리보기:** `npm run build -- <slug>`만 해도 `out/<slug>/index.html`이 만들어집니다. 브라우저로 열면 렌더 전에 모션·전환·속도를 재생하고 타임라인을 드래그하며 볼 수 있습니다. ffmpeg·Python 없이 Node만 있으면 됩니다.

## 결과물
**확인·업로드할 파일은 `out/<slug>/deliver/` 한 폴더에**: `<프로젝트명>_final.mp4` · `_thumbnail.png`(엔드카드) · `_linkedin-post.txt` · `_review.png` · `_GUIDE.md` · `_REPORT.md` (예: `Science-Agent-Leaderboard_final.mp4`)

`out/`은 git에서 제외됩니다. 결과를 다른 폴더(예: 피드백 `Result/`)에 공유하려면 `--copy-to`를 붙이세요. 전달 폴더의 파일이 그대로 복사됩니다.
```bash
npm run make -- <slug> --copy-to ../../../docs/some-folder/Result
```

`out/<slug>/` 전체: `final.mp4`(음악 포함) · `video.mp4`(무음) · `stills/` · `review.png` · `phone.png`(휴대폰 크기) · `GUIDE.md`(장면·말장난·키워드 해설) · `REPORT.md`(타임라인·음향 검수)

| 폴더 | 내용 |
|---|---|
| `engine/` | 스프링, 글자 morph, 타임라인 워프, 브랜드 토큰·로고·그리기, 런타임, 오디오(sting 작곡) |
| `projects/<slug>/` | 프로젝트별 장면(film.ts), 속도(timeline.ts), 메타(project.ts) |
| `scripts/` | build · render · make-video · analyze/align-music · mix-track · make |
| `music/` | 시즌 곡 분석 결과(season.json). 음원 파일 자체는 git 제외 |

결과물: `out/<slug>/final.mp4`(음악 포함), `video.mp4`, `review.png`, `phone.png`, `stills/`, `index.html`(미리보기), `REPORT.md`.

## 폰트
Hepta Slab, IBM Plex Sans, Fraunces Italic (모두 SIL OFL) — `assets/fonts/`에 포함.

## 라이선스 주의
- 시즌 곡(Pixabay Content License)은 영상에 넣어 쓰는 것은 가능하지만 음원 단독 재배포는 금지 → 레포에 포함하지 않음.
- 엔딩 sting과 엔진 코드는 직접 작성.
