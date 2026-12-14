#!/bin/sh
# 사전 설치 점검 (macOS · Linux). Node가 없어도 실행된다.
#   sh scripts/check-setup.sh
# 다른 Python을 쓰려면: PYTHON=/opt/miniconda3/bin/python3 sh scripts/check-setup.sh
# 모두 통과하면 마지막에 npm run doctor (Chromium·폰트까지 확인)를 이어서 실행한다.

cd "$(dirname "$0")/.." || exit 1
fail=0
ok()   { printf '✔ %s\n' "$1"; }
bad()  { printf '✘ %s\n    → %s\n' "$1" "$2"; fail=$((fail + 1)); }
warn() { printf '△ %s\n    → %s\n' "$1" "$2"; }

case "$(uname -s)" in
  Darwin) PKG="brew install" ;;
  *)      PKG="sudo apt install" ;;
esac

# 1. Node.js 20+
if command -v node >/dev/null 2>&1; then
  NODE_MAJOR=$(node -p 'process.versions.node.split(".")[0]' 2>/dev/null)
  if [ "${NODE_MAJOR:-0}" -ge 20 ]; then ok "Node.js $(node -v)"; else bad "Node.js $(node -v) (20 이상 필요)" "https://nodejs.org 에서 LTS 설치 (또는 $PKG node)"; fi
else
  bad "Node.js 없음" "https://nodejs.org 에서 LTS 설치 (또는 $PKG node). 설치 후 터미널을 다시 열기"
fi

# 2. npm 패키지
if [ -d node_modules/esbuild ]; then ok "npm 패키지"; else bad "npm 패키지 없음" "npm install && npx playwright install chromium"; fi

# 3. ffmpeg · ffprobe
if command -v ffmpeg >/dev/null 2>&1 && command -v ffprobe >/dev/null 2>&1; then ok "ffmpeg · ffprobe"; else bad "ffmpeg 없음" "$PKG ffmpeg"; fi

# 4. Python 3 + 패키지. 어떤 Python이 잡히는지 경로를 함께 보여준다.
PY="${PYTHON:-python3}"
if command -v "$PY" >/dev/null 2>&1; then
  PY_PATH=$("$PY" -c 'import sys; print(sys.executable)' 2>/dev/null)
  if "$PY" -c 'import librosa, numpy, PIL' >/dev/null 2>&1; then
    ok "Python + librosa/numpy/pillow  [$PY_PATH]"
  else
    bad "Python 패키지 없음  [$PY_PATH]" "$PY -m pip install librosa numpy pillow
    → 패키지가 설치된 다른 Python이 있다면: export PYTHON=<그 python 경로>"
  fi
  # 같은 이름의 Python이 여러 개면 알려준다 (PATH 순서에 따라 바뀔 수 있음)
  if [ -z "$PYTHON" ] && command -v which >/dev/null 2>&1; then
    COUNT=$(which -a python3 2>/dev/null | sort -u | wc -l | tr -d ' ')
    if [ "${COUNT:-0}" -gt 1 ]; then
      warn "python3가 ${COUNT}개 있음 (지금은 $PY_PATH 사용)" "터미널 설정에 따라 바뀔 수 있으니 export PYTHON=$PY_PATH 로 고정하면 안전"
    fi
  fi
else
  bad "Python 3 없음 ('$PY')" "$PKG python3 (또는 Anaconda). 이미 있다면 PYTHON=<python 경로> 로 지정"
fi

# 5. 시즌 곡 (없어도 영상은 만들어짐)
if [ -f music/season-track.mp3 ]; then ok "시즌 곡 music/season-track.mp3"; else warn "시즌 곡 없음" "music/README.md의 Pixabay 링크에서 받아 music/season-track.mp3로 저장 (없으면 무음 영상까지만)"; fi

echo
if [ "$fail" -gt 0 ]; then
  echo "${fail}개를 해결한 뒤 다시 sh scripts/check-setup.sh"
  exit 1
fi
echo "사전 점검 통과 → npm run doctor 로 Chromium·폰트까지 확인합니다"
echo
exec npm run doctor
