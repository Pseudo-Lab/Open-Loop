import { makeTimeline } from "../../engine/timeline";

/**
 * OpenLoop Season 13: 원본 15.6초 장면 → 약 34초 영상.
 * 지난 영상 피드백("다 빠르다", "읽기 전에 넘어간다")을 처음부터 반영: 말장난·문장·로드맵마다 홀드.
 * 홀드는 마지막 요소 착지 + 스프링 정착(약 0.35초) 뒤에 시작.
 */
export const timeline = makeTimeline([
  { scene: "film", from: 0.0, to: 0.25, d: 0.9, note: "카드 + Translate 버튼 읽기" },
  { scene: "film", from: 0.25, to: 1.5, d: 1.8, note: "클릭 → 표시등(점)이 튀어나감, TRANSLATION 등장" },
  { scene: "film", from: 1.5, to: 1.51, d: 0.9, note: "홀드: TRANSLATION 읽기" },
  { scene: "film", from: 1.51, to: 2.15, d: 1.1, note: "T·A·N·S 퇴장, E 등장 → RELATION" },
  { scene: "film", from: 2.15, to: 2.16, d: 0.7, note: "홀드: RELATION" },
  { scene: "film", from: 2.16, to: 2.6, d: 0.6, note: "캡션 등장" },
  { scene: "film", from: 2.6, to: 2.61, d: 2.0, note: "홀드: 캡션 읽기" },
  { scene: "film", from: 2.61, to: 3.35, d: 1.0, note: "퇴장 → 헤드라인·칩 등장, 점이 Blog로" },
  { scene: "film", from: 3.35, to: 5.25, d: 2.6, note: "Blog → Post → Visual → 큰 호로 처음으로" },
  { scene: "film", from: 5.25, to: 5.26, d: 0.4, note: "(호 정착)" },
  { scene: "film", from: 5.26, to: 5.38, d: 1.6, note: "홀드: 워크플로우 읽기" },
  { scene: "film", from: 5.38, to: 6.4, d: 1.4, note: "퇴장 → Season 13 헤더 + 레일, 점이 KICKOFF로" },
  { scene: "film", from: 6.4, to: 9.0, d: 4.0, note: "로드맵 여섯 줄: KICKOFF → … → GRAND GATHERING" },
  { scene: "film", from: 9.0, to: 9.01, d: 2.8, note: "홀드: 로드맵 읽기" },
  { scene: "film", from: 9.01, to: 10.8, d: 2.0, note: "퇴장 → 점이 화면을 덮음 → 다크, VIEWERS 등장" },
  { scene: "film", from: 10.8, to: 10.81, d: 0.7, note: "홀드: VIEWERS" },
  { scene: "film", from: 10.81, to: 11.8, d: 1.3, note: "RE 등장 → REVIEWERS + 캡션" },
  { scene: "film", from: 11.8, to: 11.81, d: 2.3, note: "홀드: 캡션 읽기" },
  { scene: "film", from: 11.81, to: 12.6, d: 1.1, note: "퇴장 → 점이 로고 자리로" },
  { scene: "film", from: 12.6, to: 13.85, d: 1.6, note: "로고 + 엔드카드 (엔딩 사운드 착지)" },
  { scene: "film", from: 13.85, to: 13.86, d: 2.4, note: "엔드카드 홀드" },
  { scene: "film", from: 13.86, to: 15.6, d: 2.0, note: "루프 복귀 → Translate 카드" },
]);
