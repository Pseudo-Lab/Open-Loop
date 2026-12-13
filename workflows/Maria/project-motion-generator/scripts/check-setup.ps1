# 사전 설치 점검 (Windows PowerShell). Node가 없어도 실행된다.
#   powershell -ExecutionPolicy Bypass -File scripts\check-setup.ps1
# 다른 Python을 쓰려면: $env:PYTHON = "C:\path\to\python.exe" 후 다시 실행
# 모두 통과하면 마지막에 npm run doctor (Chromium·폰트까지 확인)를 이어서 실행한다.

$ErrorActionPreference = "Continue"
Set-Location (Join-Path $PSScriptRoot "..")
$fail = 0
function Ok($m)        { Write-Host "OK   $m" }
function Bad($m, $fix) { Write-Host "FAIL $m"; Write-Host "     -> $fix"; $script:fail++ }
function Warn($m, $fix){ Write-Host "WARN $m"; Write-Host "     -> $fix" }
function Has($cmd)     { [bool](Get-Command $cmd -ErrorAction SilentlyContinue) }

# 1. Node.js 20+
if (Has "node") {
  $major = [int]((node -p "process.versions.node.split('.')[0]") 2>$null)
  if ($major -ge 20) { Ok "Node.js $(node -v)" } else { Bad "Node.js $(node -v) (20 이상 필요)" "winget install OpenJS.NodeJS.LTS" }
} else {
  Bad "Node.js 없음" "winget install OpenJS.NodeJS.LTS (설치 후 PowerShell을 다시 열기)"
}

# 2. npm 패키지
if (Test-Path "node_modules\esbuild") { Ok "npm 패키지" } else { Bad "npm 패키지 없음" "npm install; npx playwright install chromium" }

# 3. ffmpeg · ffprobe
if ((Has "ffmpeg") -and (Has "ffprobe")) { Ok "ffmpeg · ffprobe" } else { Bad "ffmpeg 없음" "winget install Gyan.FFmpeg (설치 후 PowerShell을 다시 열기)" }

# 4. Python 3 + 패키지. 어떤 Python이 잡히는지 경로를 함께 보여준다.
$py = if ($env:PYTHON) { $env:PYTHON } else { "python" }
if (Has $py) {
  $pyPath = (& $py -c "import sys; print(sys.executable)") 2>$null
  if ($pyPath -match "WindowsApps") {
    Bad "Python이 Microsoft Store 바로가기임 [$pyPath]" "winget install Python.Python.3.12 로 실제 Python 설치"
  } else {
    & $py -c "import librosa, numpy, PIL" 2>$null | Out-Null
    if ($LASTEXITCODE -eq 0) { Ok "Python + librosa/numpy/pillow  [$pyPath]" }
    else { Bad "Python 패키지 없음  [$pyPath]" "$py -m pip install librosa numpy pillow  (다른 Python을 쓰려면 `$env:PYTHON = '<python.exe 경로>')" }
  }
} else {
  Bad "Python 3 없음 ('$py')" "winget install Python.Python.3.12 (이미 있다면 `$env:PYTHON = '<python.exe 경로>')"
}

# 5. 시즌 곡 (없어도 영상은 만들어짐)
if (Test-Path "music\season-track.mp3") { Ok "시즌 곡 music\season-track.mp3" }
else { Warn "시즌 곡 없음" "music\README.md의 Pixabay 링크에서 받아 music\season-track.mp3로 저장 (없으면 무음 영상까지만)" }

Write-Host ""
if ($fail -gt 0) { Write-Host "$fail 개를 해결한 뒤 다시 실행하세요"; exit 1 }
Write-Host "사전 점검 통과 -> npm run doctor 로 Chromium·폰트까지 확인합니다"
Write-Host ""
npm run doctor
exit $LASTEXITCODE
