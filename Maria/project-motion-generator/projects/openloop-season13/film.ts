/**
 * 프로젝트: OpenLoop (가짜연구소 13기, 2026.10.05 – 2027.01.09, 15주)
 * 녹색 점 = 하나의 프로젝트 이야기. "Translate" 버튼의 표시등에서 출발해 워크플로우를 한 바퀴 돌고,
 * 시즌 로드맵의 레일을 따라 내려간 뒤 로고가 되고, 다시 버튼으로 돌아온다.
 *   1. 버튼 Translate 클릭 → "TRANSLATION" → "RELATION"   (T·A·N·S가 빠지고 E가 들어옴: 번역 그 이상, 관계)
 *   2. Blog → Post → Visual 을 지나 큰 호를 그리며 처음으로 (재사용되는 워크플로우 = 루프)
 *   3. Season 13 · 15주 로드맵: KICKOFF → BUILD → CURATE → DEVELOP → SCALE → GRAND GATHERING
 *   4. 다크: "VIEWERS" → "REVIEWERS"                      (앞에 RE가 붙음: 글로벌 독자를 GitHub 리뷰어로)
 *   5. 엔드카드 Open*Loop* → 버튼 화면으로 복귀 (마지막 프레임 = 첫 프레임)
 */
import { color, size, mobile, W, H } from "../../engine/tokens";
import { spring, SNAPPY, BOUNCY, SOFT, clamp, lerp, prog, easeIn, easeOut, easeInOut } from "../../engine/spring";
import { buildMorph, glyphXs, type Glyph } from "../../engine/morph";
import { type Ctx, type Pt, REF, f, fs, fi, mix, rgba, grain, glyph, rrect, circle, line, cw, dotGrid, cursor, wordmark, drawLogo } from "../../engine/draw";

export const SOURCE = 15.6;
export const COPY = {
  cardLabel: "Pseudo Lab project story",
  button: "Translate",
  trans: "TRANSLATION", rel: "RELATION",
  transCap: "Going global takes more than translation.",
  head: ["A reusable human–AI", "content workflow"],
  chips: ["Blog", "Post", "Visual"],
  arcCap: "Review · Publish · Contribute",
  rmHead: "Season 13 · 15 weeks",
  rmSub: "Mondays · Oct 2026 – Jan 2027",
  rows: [
    { name: "KICKOFF", note: "Oct 5, 2026", wk: "W01" },
    { name: "BUILD", note: "Build manually", wk: "W02–03" },
    { name: "CURATE", note: "Standardize what works", wk: "W05–06" },
    { name: "DEVELOP", note: "Automate with purpose", wk: "W07–09" },
    { name: "SCALE", note: "Make it reproducible", wk: "W10–13" },
    { name: "GRAND GATHERING", note: "Jan 9, 2027", wk: "W15" },
  ],
  viewers: "VIEWERS", reviewers: "REVIEWERS",
  revCap: ["The goal: turn global viewers", "into GitHub reviewers."],
  title: "Open", titleItalic: "Loop",
  chip: "Pseudo Lab", info: "Season 13 · Oct 2026 – Jan 2027", cta: "Link in post ↓",
};

// ── 레이아웃 ──
const CARD = { x: 90, y: 500, w: 900, h: 320 };
const BTN = { x: 594, y: 712, w: 340, h: 84 };
const IND: Pt & { r: number } = { x: BTN.x + 52, y: BTN.y + BTN.h / 2, r: 14 };
const CURSOR_REST: Pt = { x: 820, y: 1050 };
const CLICK: Pt = { x: BTN.x + 210, y: BTN.y + 50 };
const BIG_BASE = 700;
const CHIP_X = [230, 540, 850], CHIP_Y = 700, CHIP_W = 236, CHIP_H = 96, CHIP_BOT = CHIP_Y + CHIP_H / 2 + 22;
const HOP_T = [3.35, 3.8, 4.25], HOP = 0.35;
const ARC = { x: 540, y: CHIP_BOT, rx: 310, ry: 150, t0: 4.55, t1: 5.25 };
const RAIL_X = 120, ROW_Y0 = 480, ROW_DY = 124;
const ROW_T = [6.4, 6.85, 7.3, 7.75, 8.2, 8.65], ROW_MOVE = 0.35;
const REV_BASE = 640;
const LOGO: Pt = { x: 540, y: 380 }, LOGO_S = 3.6;
const T = { dark: 9.75, logo: 12.6, endOut: 14.2, light: [14.4, 14.7], back: [14.7, 15.4] };
const rowY = (i: number) => ROW_Y0 + i * ROW_DY;

// ── 측정값 ──
let trans: Glyph[] = [], transW = 0, relW = 0, transPx = 110;
let rev: Glyph[] = [], viewW = 0, revW = 0, revPx = 120;

export function measure(ctx: Ctx): void {
  ctx.font = f(REF);
  // TRANSLATION → RELATION: R, L·A·T·I·O·N 유지 / T·A·N·S 퇴장 / E 등장 (R 다음)
  trans = buildMorph(ctx, COPY.trans, COPY.rel, undefined, [[1, 0], [5, 2], [6, 3], [7, 4], [8, 5], [9, 6], [10, 7]]);
  transW = ctx.measureText(COPY.trans).width; relW = ctx.measureText(COPY.rel).width;
  transPx = Math.min(120, (880 * REF) / transW);
  // VIEWERS → REVIEWERS: 앞에 RE만 붙음 (접두어 삽입형)
  rev = buildMorph(ctx, COPY.viewers, COPY.reviewers, undefined, [...COPY.viewers].map((_, i) => [i, i + 2] as [number, number]));
  viewW = ctx.measureText(COPY.viewers).width; revW = ctx.measureText(COPY.reviewers).width;
  revPx = Math.min(130, (800 * REF) / revW);
}

const fadeText = (ctx: Ctx, txt: string, x: number, y: number, font_: string, fill: string, a: number, align: CanvasTextAlign = "center") => {
  if (a <= 0.001) return;
  ctx.save(); ctx.globalAlpha = clamp(a); ctx.font = font_; ctx.fillStyle = fill; ctx.textAlign = align; ctx.fillText(txt, x, y); ctx.restore();
};

// ── 장면 1: Translate 버튼 → TRANSLATION → RELATION ──
const tx0 = () => (W - (transW * transPx) / REF) / 2;
const tx1 = () => (W - (relW * transPx) / REF) / 2;
const transK = (t: number) => (t < 1.7 ? 0 : spring(t - 1.7, SNAPPY));
function transPeriod(t: number): Pt & { r: number } {
  const r = Math.max(10, transPx * 0.11), k = transK(t);
  const a = tx0() + (transW * transPx) / REF + r + 8, b = tx1() + (relW * transPx) / REF + r + 8;
  return { x: lerp(a, b, k), y: BIG_BASE - r, r };
}
function drawCard(ctx: Ctx, a: number, dy: number, press: number) {
  if (a <= 0.001) return;
  ctx.save(); ctx.globalAlpha = clamp(a); ctx.translate(0, dy);
  rrect(ctx, CARD.x, CARD.y, CARD.w, CARD.h, 30); ctx.fillStyle = color.n50; ctx.fill();
  ctx.lineWidth = 2; ctx.strokeStyle = rgba(color.navy, 0.1); ctx.stroke();
  ctx.font = fs(34, 500); ctx.fillStyle = rgba(color.navy, 0.6); ctx.fillText(COPY.cardLabel, CARD.x + 56, CARD.y + 84);
  ctx.fillStyle = rgba(color.navy, 0.12);
  rrect(ctx, CARD.x + 56, CARD.y + 120, 620, 20, 10); ctx.fill();
  rrect(ctx, CARD.x + 56, CARD.y + 160, 470, 20, 10); ctx.fill();
  const s = 1 - 0.04 * press, cx = BTN.x + BTN.w / 2, cy = BTN.y + BTN.h / 2;
  ctx.translate(cx, cy); ctx.scale(s, s); ctx.translate(-cx, -cy);
  rrect(ctx, BTN.x, BTN.y, BTN.w, BTN.h, BTN.h / 2); ctx.fillStyle = color.navy; ctx.fill();
  ctx.font = fs(40, 500); ctx.fillStyle = color.n50; ctx.fillText(COPY.button, BTN.x + 96, BTN.y + 56);
  ctx.restore();
}
function sceneHook(ctx: Ctx, t: number) {
  const back = t >= T.back[0];
  if (back) {
    const ret = easeOut(prog(t, T.back[0] + 0.1, T.back[0] + 0.5));
    drawCard(ctx, ret, (1 - ret) * 30, 0);
    const p = easeOut(prog(t, T.back[0] + 0.2, T.back[1]));
    cursor(ctx, { x: lerp(CURSOR_REST.x + 60, CURSOR_REST.x, p), y: lerp(CURSOR_REST.y + 140, CURSOR_REST.y, p) }, 1, p);
    return;
  }
  if (t >= 1.45) return;
  const press = t < 0.75 ? 0 : t < 0.85 ? prog(t, 0.75, 0.85) : 1 - prog(t, 0.85, 1.0);
  const out = prog(t, 1.0, 1.3);
  drawCard(ctx, 1 - out, easeIn(out) * 40, press);
  let cp: Pt = CURSOR_REST, cs = 1, ca = 1;
  const m = easeInOut(prog(t, 0.25, 0.75));
  cp = { x: lerp(CURSOR_REST.x, CLICK.x, m), y: lerp(CURSOR_REST.y, CLICK.y, m) };
  if (t >= 0.75 && t < 1.0) cs = t < 0.85 ? lerp(1, 0.86, prog(t, 0.75, 0.85)) : lerp(0.86, 1, prog(t, 0.85, 1.0));
  if (t >= 1.05) { const p = easeInOut(prog(t, 1.05, 1.45)); cp = { x: lerp(CLICK.x, CURSOR_REST.x + 60, p), y: lerp(CLICK.y, CURSOR_REST.y + 140, p) }; ca = 1 - prog(t, 1.1, 1.4); }
  cursor(ctx, cp, cs, ca);
}
function sceneTrans(ctx: Ctx, t: number) {
  if (t < 1.1 || t >= 3.05) return;
  const leave = (o: number) => prog(t, 2.75 + o * 0.015, 3.0 + o * 0.015);
  const px = transPx;
  for (const g of trans) {
    const w = cw(g.char, px, ctx);
    if (g.role === "in") {
      if (t < 1.85) continue;
      const s = Math.max(0, spring(t - 1.85, BOUNCY));
      glyph(ctx, g.char, tx1() + (g.toX! * px) / REF, BIG_BASE - easeIn(leave(g.toIndex!)) * 60, f(px), color.green, 1 - leave(g.toIndex!), 0, s, w);
      continue;
    }
    const i = g.fromIndex!, st = 1.15 + i * 0.02;
    if (t < st) continue;
    const s = spring(t - st, SNAPPY), a0 = prog(t, st, st + 0.12);
    const x0 = tx0() + (g.fromX! * px) / REF;
    if (g.role === "out") {
      const p = prog(t, 1.5 + g.order * 0.04, 1.8 + g.order * 0.04);
      glyph(ctx, g.char, x0, BIG_BASE + (1 - s) * 40 + easeIn(p) * 110, f(px), color.navy, a0 * clamp(1 - p * 1.4), easeIn(p) * (g.order % 2 ? 0.45 : -0.4), 1, w);
    } else {
      const k = transK(t), lv = leave(g.toIndex!);
      glyph(ctx, g.char, lerp(x0, tx1() + (g.toX! * px) / REF, k), BIG_BASE + (1 - s) * 40 - easeIn(lv) * 60, f(px), color.navy, a0 * (1 - lv), 0, 1, w);
    }
  }
  if (t >= 2.2) {
    const k = spring(t - 2.2, SNAPPY);
    fadeText(ctx, COPY.transCap, W / 2, BIG_BASE + 110 + (1 - k) * 24, fs(mobile.sub), rgba(color.navy, 0.78), prog(t, 2.2, 2.35) * (1 - leave(9)));
  }
}

// ── 장면 2: Blog → Post → Visual → 큰 호로 처음으로 ──
const chipBadge = (i: number): Pt => ({ x: CHIP_X[i], y: CHIP_BOT });
const arcPt = (th: number): Pt => ({ x: ARC.x + Math.cos(th) * ARC.rx, y: ARC.y + Math.sin(th) * ARC.ry });
const arcTh = (t: number) => Math.PI * easeInOut(prog(t, ARC.t0, ARC.t1));
function sceneFlow(ctx: Ctx, t: number) {
  if (t < 3.1 || t >= 5.7) return;
  const out = 1 - prog(t, 5.4, 5.65);
  COPY.head.forEach((h, i) => {
    const st = 3.15 + i * 0.08, k = spring(t - st, SNAPPY);
    fadeText(ctx, h, W / 2, 380 + i * 72 + (1 - k) * 36, f(size.displayM), color.navy, prog(t, st, st + 0.15) * out);
  });
  // 연결선
  const lk = easeOut(prog(t, 3.4, 3.65));
  ctx.save(); ctx.globalAlpha = out;
  for (let i = 0; i < 2; i++) {
    const a = CHIP_X[i] + CHIP_W / 2 + 10, b = CHIP_X[i + 1] - CHIP_W / 2 - 10;
    line(ctx, { x: a, y: CHIP_Y }, { x: lerp(a, b, lk), y: CHIP_Y }, rgba(color.navy, 0.35), 3);
  }
  ctx.restore();
  COPY.chips.forEach((label, i) => {
    const st = 3.25 + i * 0.07;
    if (t < st) return;
    const k = spring(t - st, SNAPPY), on = prog(t, HOP_T[i] - 0.02, HOP_T[i] + 0.12);
    ctx.save(); ctx.globalAlpha = prog(t, st, st + 0.15) * out;
    ctx.translate(CHIP_X[i], CHIP_Y + (1 - k) * 30);
    rrect(ctx, -CHIP_W / 2, -CHIP_H / 2, CHIP_W, CHIP_H, 22); ctx.fillStyle = mix(color.n50, color.navy, on); ctx.fill();
    ctx.lineWidth = 3; ctx.strokeStyle = color.navy; ctx.stroke();
    ctx.font = f(size.headline2); ctx.fillStyle = mix(color.navy, color.n50, on); ctx.textAlign = "center"; ctx.fillText(label, 0, 14);
    ctx.restore();
  });
  // 큰 호: 점이 지나간 만큼 남는 궤적
  if (t >= ARC.t0) {
    const th = arcTh(t);
    ctx.save(); ctx.globalAlpha = out;
    ctx.beginPath(); ctx.ellipse(ARC.x, ARC.y, ARC.rx, ARC.ry, 0, 0, th); ctx.lineWidth = 3; ctx.strokeStyle = rgba(color.navy, 0.6); ctx.lineCap = "round"; ctx.stroke();
    ctx.restore();
  }
  if (t >= 4.9) {
    const k = spring(t - 4.9, SNAPPY);
    fadeText(ctx, COPY.arcCap, W / 2, ARC.y + 92 + (1 - k) * 20, fs(32, 500), rgba(color.navy, 0.72), prog(t, 4.9, 5.05) * out);
  }
}

// ── 장면 3: Season 13 로드맵 ──
function sceneRoadmap(ctx: Ctx, t: number) {
  if (t < 5.8 || t >= 9.35) return;
  const out = 1 - prog(t, 9.05, 9.3);
  const hk = spring(t - 5.9, SNAPPY);
  fadeText(ctx, COPY.rmHead, 90, 300 + (1 - hk) * 36, f(size.displayLg), color.navy, prog(t, 5.9, 6.05) * out, "left");
  fadeText(ctx, COPY.rmSub, 92, 364 + (1 - hk) * 36, fs(mobile.sub), rgba(color.navy, 0.72), prog(t, 6.0, 6.15) * out, "left");
  // 레일 (옅게) + 지나온 구간 (진하게)
  const rk = easeOut(prog(t, 5.95, 6.35));
  const yEnd = rowY(COPY.rows.length - 1);
  ctx.save(); ctx.globalAlpha = out;
  line(ctx, { x: RAIL_X, y: rowY(0) }, { x: RAIL_X, y: lerp(rowY(0), yEnd, rk) }, rgba(color.navy, 0.18), 3);
  const dy = railDotY(t);
  if (dy > rowY(0) + 0.5) line(ctx, { x: RAIL_X, y: rowY(0) }, { x: RAIL_X, y: dy }, rgba(color.navy, 0.85), 4);
  ctx.restore();
  COPY.rows.forEach((row, i) => {
    const y = rowY(i), reached = ROW_T[i] - 0.03;
    ctx.save(); ctx.globalAlpha = prog(t, 6.05 + i * 0.04, 6.2 + i * 0.04) * out;
    ctx.beginPath(); ctx.arc(RAIL_X, y, 11, 0, Math.PI * 2); ctx.fillStyle = t >= reached ? color.navy : color.n100; ctx.fill();
    ctx.lineWidth = 3; ctx.strokeStyle = color.navy; ctx.stroke(); ctx.restore();
    if (t < reached) return;
    const k = spring(t - reached, SNAPPY), a = clamp(prog(t, reached, reached + 0.15)) * out, sh = (1 - clamp(k)) * 22;
    fadeText(ctx, row.name, 170 + sh, y + 15, f(size.headline1), color.navy, a, "left");
    fadeText(ctx, row.wk, 990 + sh, y + 12, fs(mobile.stepNum, 500), rgba(color.navy, 0.55), a, "right");
    fadeText(ctx, row.note, 172 + sh, y + 60, fs(32), rgba(color.navy, 0.7), a, "left");
  });
}
function railDotY(t: number): number {
  let y = rowY(0);
  for (let i = 1; i < ROW_T.length; i++) {
    const st = ROW_T[i] - ROW_MOVE;
    if (t >= st) y = lerp(rowY(i - 1), rowY(i), easeInOut(prog(t, st, ROW_T[i])));
  }
  return y;
}

// ── 장면 4: VIEWERS → REVIEWERS ──
const rx0 = () => (W - (viewW * revPx) / REF) / 2;
const rx1 = () => (W - (revW * revPx) / REF) / 2;
const revK = (t: number) => (t < 10.85 ? 0 : spring(t - 10.85, SNAPPY));
function revPeriod(t: number): Pt & { r: number } {
  const r = Math.max(10, revPx * 0.11), k = revK(t);
  const a = rx0() + (viewW * revPx) / REF + r + 8, b = rx1() + (revW * revPx) / REF + r + 8;
  return { x: lerp(a, b, k), y: REV_BASE - r, r };
}
function sceneReviewers(ctx: Ctx, t: number, dot: Pt) {
  if (t < T.dark || t >= T.logo + 0.2) return;
  dotGrid(ctx, 0.1 * prog(t, 10.0, 10.4) * (1 - prog(t, 11.9, 12.3)), color.n100, dot, 3.2);
  const px = revPx;
  const leave = (o: number) => prog(t, 11.85 + o * 0.02, 12.1 + o * 0.02);
  for (const g of rev) {
    const w = cw(g.char, px, ctx);
    if (g.role === "in") {
      if (t < 10.95) continue;
      const s = Math.max(0, spring(t - 10.95 - g.order * 0.07, BOUNCY));
      glyph(ctx, g.char, rx1() + (g.toX! * px) / REF, REV_BASE - easeIn(leave(g.toIndex!)) * 70, f(px), color.green, 1 - leave(g.toIndex!), 0, s, w);
      continue;
    }
    const i = g.fromIndex!, st = 10.05 + i * 0.025;
    if (t < st) continue;
    const s = spring(t - st, SNAPPY), k = revK(t), lv = leave(g.toIndex!);
    glyph(ctx, g.char, lerp(rx0() + (g.fromX! * px) / REF, rx1() + (g.toX! * px) / REF, k), REV_BASE + (1 - s) * 40 - easeIn(lv) * 70, f(px), color.n100, prog(t, st, st + 0.12) * (1 - lv), 0, 1, w);
  }
  COPY.revCap.forEach((c, i) => {
    const st = 11.3 + i * 0.1;
    if (t < st) return;
    const k = spring(t - st, SNAPPY);
    fadeText(ctx, c, W / 2, REV_BASE + 130 + i * 54 + (1 - k) * 24, fs(mobile.sub), color.n50, prog(t, st, st + 0.15) * (1 - leave(12)));
  });
}

// ── 장면 5: 엔드카드 ──
function sceneEnd(ctx: Ctx, t: number) {
  if (t < T.logo || t >= T.endOut + 0.3) return;
  const outP = (o: number) => prog(t, T.endOut + o * 0.006, T.endOut + 0.22 + o * 0.006);
  const star = t < T.logo ? 0 : Math.max(0, spring(t - T.logo, BOUNCY)) * (1 - easeIn(prog(t, T.endOut, T.endOut + 0.22)));
  drawLogo(ctx, LOGO, LOGO_S * star, color.n100);
  const px = 120;
  const row = (txt: string, x: number, y: number, st: number, o: number, fnt: (p: number) => string, fill: string) => {
    ctx.font = fnt(px);
    const xs = glyphXs(ctx, txt);
    [...txt].forEach((ch, i) => {
      const s = st + i * 0.02, k = spring(t - s, SNAPPY), p = outP(o + i);
      glyph(ctx, ch, x + xs[i], y + (1 - k) * 60 + easeIn(p) * 60, fnt(px), fill, prog(t, s, s + 0.15) * (1 - p), 0, 1, 0);
    });
  };
  ctx.font = f(px); const wa = ctx.measureText(COPY.title).width;
  ctx.font = fi(px); const wb = ctx.measureText(COPY.titleItalic).width;
  const x0 = (W - wa - wb - 8) / 2;
  row(COPY.title, x0, 870, T.logo + 0.2, 0, f, color.n100);
  row(COPY.titleItalic, x0 + wa + 8, 870, T.logo + 0.3, 6, fi, color.green);
  if (t >= T.logo + 0.6) {
    const ck = spring(t - T.logo - 0.6, SNAPPY);
    ctx.save(); ctx.globalAlpha = prog(t, T.logo + 0.6, T.logo + 0.75) * (1 - outP(30));
    ctx.font = f(mobile.chip); const w = ctx.measureText(COPY.chip).width;
    ctx.translate(W / 2, 1005 + (1 - ck) * 30); ctx.scale(lerp(0.9, 1, clamp(ck)), lerp(0.9, 1, clamp(ck)));
    ctx.fillStyle = color.chip; ctx.fillRect(-w / 2 - 28, -38, w + 56, 76);
    ctx.fillStyle = color.navy; ctx.textAlign = "center"; ctx.fillText(COPY.chip, 0, 14); ctx.restore();
  }
  for (const [txt, y, st, op, px_] of [[COPY.info, 1110, T.logo + 0.7, 0.82, mobile.info], [COPY.cta, 1250, T.logo + 0.85, 1, mobile.cta]] as const) {
    if (t < st) continue;
    const k = spring(t - st, SNAPPY);
    fadeText(ctx, txt, W / 2, y + (1 - k) * 24, fs(px_), color.n50, prog(t, st, st + 0.18) * op * (1 - outP(32)));
  }
}

// ── 녹색 점: 버튼 표시등 → 마침표 → 칩 → 큰 호 → 로드맵 레일 → 화면을 덮음 → 마침표 → 로고 → 다시 표시등 ──
const hopTo = (a: Pt, b: Pt, k: number, h: number): Pt => ({ x: lerp(a.x, b.x, easeInOut(k)), y: lerp(a.y, b.y, easeInOut(k)) - Math.sin(Math.PI * k) * h });
function dotState(t: number): Pt & { r: number } {
  if (t < 0.95) return IND;
  if (t < 2.9) {
    const P = transPeriod(t), k = prog(t, 0.95, 1.5);
    return { ...hopTo(IND, P, k, 240), r: lerp(IND.r, P.r, easeOut(k)) };
  }
  if (t < HOP_T[0] + 0.01) {
    const A = transPeriod(2.9), k = prog(t, 2.9, HOP_T[0]);
    return { ...hopTo(A, chipBadge(0), k, 160), r: lerp(A.r, 16, k) };
  }
  if (t < ARC.t0) {
    let p = chipBadge(0);
    for (let i = 1; i < 3; i++) if (t >= HOP_T[i] - HOP) p = hopTo(chipBadge(i - 1), chipBadge(i), prog(t, HOP_T[i] - HOP, HOP_T[i]), -50);
    return { ...p, r: 16 };
  }
  if (t < 5.7) return { ...arcPt(arcTh(t)), r: 16 };
  if (t < ROW_T[0]) {
    const k = prog(t, 5.7, ROW_T[0]);
    return { ...hopTo(arcPt(Math.PI), { x: RAIL_X, y: rowY(0) }, k, 180), r: 16 };
  }
  if (t < 9.3) return { x: RAIL_X, y: railDotY(t), r: 16 };
  const last = { x: RAIL_X, y: rowY(COPY.rows.length - 1) };
  if (t < T.dark) return { ...last, r: lerp(16, 1500, easeIn(prog(t, 9.3, T.dark))) };
  if (t < 11.95) {
    const P = revPeriod(t), k = easeOut(prog(t, T.dark, 10.15));
    return { x: lerp(last.x, P.x, k), y: lerp(last.y, P.y, k), r: lerp(1500, P.r, k) };
  }
  if (t < T.back[0]) {
    const P = revPeriod(11.95), k = t < T.logo ? easeInOut(prog(t, 11.95, T.logo)) : 1;
    return { ...hopTo(P, LOGO, k, 120), r: lerp(P.r, 16, k) };
  }
  const k = prog(t, T.back[0], T.back[1]);
  return { ...hopTo(LOGO, IND, k, 160), r: lerp(16, IND.r, easeOut(k)) };
}

export function render(ctx: Ctx, tIn: number): void {
  const t = ((tIn % SOURCE) + SOURCE) % SOURCE;
  const dark = t >= T.dark && t < T.light[1];
  ctx.fillStyle = dark ? color.navy : color.n100; ctx.fillRect(0, 0, W, H);
  ctx.drawImage(dark ? grain.dark : grain.light, 0, 0, W, H);
  const dot = dotState(t);
  if (!dark) {
    wordmark(ctx, t < 9.05 ? 1 - prog(t, 9.05, 9.3) : t >= T.light[1] ? easeOut(prog(t, T.light[1], T.back[1])) : 1 - prog(t, 9.05, 9.3));
    sceneHook(ctx, t);
    sceneTrans(ctx, t);
    sceneFlow(ctx, t);
    sceneRoadmap(ctx, t);
  } else {
    sceneReviewers(ctx, t, dot);
    sceneEnd(ctx, t);
    if (t >= T.light[0]) circle(ctx, LOGO.x, LOGO.y, lerp(10, 1500, easeIn(prog(t, T.light[0], T.light[1]))), color.n100);
  }
  circle(ctx, dot.x, dot.y, dot.r, color.green);
}
