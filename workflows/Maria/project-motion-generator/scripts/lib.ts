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
  const r = spawnSync(cmd, args, { encoding: "utf8", stdio: opts.quiet ? "pipe" : ["ignore", "pipe", "inherit"], maxBuffer: 1 << 28 });
  if (r.status !== 0) throw new Error(`${cmd} ${args.slice(0, 3).join(" ")}… failed\n${r.stderr ?? ""}`);
  return r.stdout ?? "";
}
/**
 * 파이프라인이 쓰는 Python. 여러 개가 깔린 컴퓨터에서 엉뚱한 Python(패키지 없음)이 잡히지 않도록
 * PYTHON 환경변수로 직접 지정할 수 있다: PYTHON=/opt/miniconda3/bin/python3 npm run make -- <slug>
 * 지정하지 않으면 macOS·Linux는 python3, Windows는 python.
 */
export const PYTHON = process.env.PYTHON || (process.platform === "win32" ? "python" : "python3");
export const outDir = (slug: string) => `${ROOT}out/${slug}`;
