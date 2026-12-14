import { existsSync } from "node:fs";
import { spawnSync } from "node:child_process";
import { fileURLToPath, pathToFileURL } from "node:url";
import type { Project } from "../engine/project";

// fileURLToPath: 경로에 공백·한글이 있거나(%20로 깨짐) Windows(/C:/... 형태)여도 실제 경로로 바꿈. 끝에 경로 구분자 포함
export const ROOT = fileURLToPath(new URL("..", import.meta.url));
export const CHROME = [
  "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome",
  "/opt/pw-browsers/chromium-1194/chrome-linux/chrome",
].find(existsSync); // 없으면 playwright 기본 브라우저 사용

export function slugArg(): string {
  const slug = process.argv[2];
  if (!slug || !existsSync(`${ROOT}projects/${slug}/project.ts`)) {
    throw new Error(`usage: <script> <project-slug>  (projects/<slug>/project.ts must exist)`);
  }
  return slug;
}
export async function loadProject(slug: string): Promise<Project> {
  return (await import(pathToFileURL(`${ROOT}projects/${slug}/project.ts`).href)).default as Project;
}
export function run(cmd: string, args: string[], opts: { quiet?: boolean } = {}): string {
  // PYTHONUTF8: Windows의 Python은 기본 출력이 한국어 코드페이지(cp949)라 ✔ 같은 글자에서 멈출 수 있음 → UTF-8로 고정
  const env = { ...process.env, PYTHONUTF8: "1", PYTHONIOENCODING: "utf-8" };
  const r = spawnSync(cmd, args, { encoding: "utf8", env, stdio: opts.quiet ? "pipe" : ["ignore", "pipe", "inherit"], maxBuffer: 1 << 28 });
  if (r.status !== 0) throw new Error(`${cmd} ${args.slice(0, 3).join(" ")}… failed\n${r.stderr ?? ""}`);
  return r.stdout ?? "";
}
/**
 * 파이프라인이 쓰는 Python. 여러 개가 깔린 컴퓨터에서 엉뚱한 Python(패키지 없음)이 잡히지 않도록
 * PYTHON 환경변수로 직접 지정할 수 있다: PYTHON=/opt/miniconda3/bin/python3 npm run make -- <slug>
 * 지정하지 않으면 macOS·Linux는 python3, Windows는 python.
 */
export const PYTHON = process.env.PYTHON || (process.platform === "win32" ? "python" : "python3");
/**
 * 다른 TypeScript 스크립트 실행: [명령, 인자]. npx를 거치지 않고 지금 Node로 tsx를 직접 실행한다.
 * Windows에서 최신 Node는 npx(.cmd)를 셸 없이 실행하지 못하기 때문 (spawn EINVAL/ENOENT).
 */
export const tsx = (script: string, ...args: string[]): [string, string[]] =>
  [process.execPath, [`${ROOT}node_modules/tsx/dist/cli.mjs`, `${ROOT}scripts/${script}`, ...args]];
export const outDir = (slug: string) => `${ROOT}out/${slug}`;
