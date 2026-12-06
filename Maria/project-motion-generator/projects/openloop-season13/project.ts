import type { Project } from "../../engine/project";
import { measure, render, COPY } from "./film";
import { timeline } from "./timeline";

const at = (t: number) => timeline.unwarp("film", t);

const project: Project = {
  id: "openloop-season13",
  title: "OpenLoop Season 13",
  copy: [
    COPY.cardLabel, COPY.button, COPY.trans, COPY.rel, COPY.transCap, ...COPY.head, ...COPY.chips, COPY.arcCap,
    COPY.rmHead, COPY.rmSub, ...COPY.rows.flatMap((r) => [r.name, r.note, r.wk]),
    COPY.viewers, COPY.reviewers, ...COPY.revCap, COPY.title, COPY.chip, COPY.info, COPY.cta,
  ],
  italicCopy: [COPY.titleItalic],
  timeline,
  init: measure,
  draw: (ctx, fr) => render(ctx, fr.t),
  scenes: [
    { name: "오프닝: Translate 버튼 → RELATION", from: 0, to: 3.1,
      screen: "\"Pseudo Lab project story\"(가짜연구소 프로젝트 이야기) 카드에 Translate(번역) 버튼이 있고, 버튼의 표시등이 녹색 점이다. 커서가 버튼을 누르면 점이 튀어나오고 큰 글자 TRANSLATION(번역)이 나타난다. T·A·N·S가 떨어지고 녹색 E가 끼어들어 RELATION(관계)이 되며, 점은 마침표 자리에 앉는다. 아래 \"Going global takes more than translation.\"(글로벌로 가려면 번역 이상이 필요하다)",
      meaning: "README의 'Why OpenLoop?': 글로벌 독자에게 닿으려면 번역만으로는 부족하고, 맥락·정확성·기여로 이어지는 관계(OpenRel = Open Source Relations)가 필요하다." },
    { name: "워크플로우 루프", from: 3.1, to: 5.7,
      screen: "\"A reusable human–AI content workflow\"(다시 쓸 수 있는 사람–AI 콘텐츠 워크플로우) 아래 Blog → Post → Visual 칩. 점이 칩 아래를 차례로 뛰고, 마지막에 큰 호를 그리며 Blog로 돌아온다. 호 안에 \"Review · Publish · Contribute\"(검토 · 발행 · 기여)",
      meaning: "README의 표준 워크플로우(블로그 번역 → 링크드인 포스트 → 링크드인 비주얼 → 검토 → 발행 → GitHub 기여 ↻). 한 프로젝트가 끝나면 다음 프로젝트가 같은 길을 다시 쓰는 루프." },
    { name: "Season 13 로드맵", from: 5.7, to: 9.3,
      screen: "\"Season 13 · 15 weeks\"(13기 · 15주), \"Mondays · Oct 2026 – Jan 2027\"(매주 월요일 · 2026년 10월 – 2027년 1월). 왼쪽 레일을 따라 점이 내려가며 KICKOFF(Oct 5, 2026, W01) → BUILD(직접 만든다, W02–03) → CURATE(잘 되는 것을 표준화, W05–06) → DEVELOP(목적이 있을 때 자동화, W07–09) → SCALE(재현 가능하게, W10–13) → GRAND GATHERING(Jan 9, 2027, W15)이 차례로 켜진다.",
      meaning: "README의 Weekly Roadmap과 네 마일스톤. 각 단계 설명은 README의 원칙 'Build manually. Standardize what works. Automate with purpose.'를 그대로 나눠 붙였다. W04·W14는 휴식 주라 표시하지 않음." },
    { name: "VIEWERS → REVIEWERS", from: 9.3, to: 12.6,
      screen: "점이 화면을 덮어 어두워지고, VIEWERS(보는 사람들) 앞에 녹색 RE가 붙어 REVIEWERS(리뷰어들)가 된다. 아래 \"The goal: turn global viewers into GitHub reviewers.\"(목표: 글로벌 시청자를 GitHub 리뷰어로)",
      meaning: "OpenLoop의 목표: 콘텐츠로 프로젝트를 발견한 사람이 GitHub에서 기여(이슈·리뷰·PR)하는 길을 만드는 것. 성과가 아니라 목표로 표현." },
    { name: "엔드카드", from: 12.6, to: 14.2,
      screen: "점이 가짜연구소 로고로 펼쳐지며 엔딩 사운드가 착지. 제목 Open*Loop*, Pseudo Lab 칩, Season 13 · Oct 2026 – Jan 2027, Link in post ↓(링크는 본문에).",
      meaning: "프로젝트 이름, 주최, 기수·기간과 본문 링크 안내." },
    { name: "루프 복귀", from: 14.2, to: 15.6,
      screen: "로고에서 밝은 원이 퍼져 화면이 밝아지고, 점이 Translate 버튼의 표시등 자리로 돌아가며 카드와 커서가 다시 나타난다.",
      meaning: "영상이 처음으로 돌아가는 루프. 이름 그대로 OpenLoop." },
  ],
  wordplays: [
    {
      scene: "오프닝", at: at(2.15), from: COPY.trans, to: COPY.rel,
      how: "TRANSLATION에서 T·A·N·S 네 글자가 떨어지고, 남은 R·L·A·T·I·O·N 사이(R 다음)에 녹색 E가 끼어들어 RELATION이 된다.",
      words: [
        { word: "translation", reading: "트랜슬레이션", meaning: "번역" },
        { word: "relation", reading: "릴레이션", meaning: "관계. PR(Public Relations, 대외 관계)·DevRel(개발자 관계)의 그 relation" },
      ],
      meaning: "'번역'에서 몇 글자를 덜고 하나를 더하면 '관계'가 된다. 영어로 옮기는 것에서 끝나지 않고, 글로벌 독자와의 관계를 만드는 일이라는 뜻.",
      why: "README가 OpenLoop를 OpenRel(Open Source Relations)이라 부르고 '글로벌 독자에게 닿으려면 번역 이상이 필요하다'고 설명한다.",
      note: "기존 openloop 영상의 OPENREL 말장난과 같은 메시지를, 더 일상적인 단어(translation/relation)로 바꿨다.",
    },
    {
      scene: "VIEWERS → REVIEWERS", at: at(11.3), from: COPY.viewers, to: COPY.reviewers,
      how: "VIEWERS의 글자는 하나도 빠지지 않고 오른쪽으로 비켜서고, 앞에 녹색 R·E가 튀어나와 REVIEWERS가 된다.",
      words: [
        { word: "viewers", reading: "뷰어스", meaning: "보는 사람들, 시청자" },
        { word: "reviewers", reading: "리뷰어스", meaning: "검토하는 사람들. GitHub에서는 Pull Request(코드 변경 제안)를 검토하는 기여자" },
      ],
      meaning: "콘텐츠를 '보기만 하던 사람'에게 RE 두 글자가 붙으면 '함께 검토하는 사람'이 된다. 시청자가 기여자로 바뀌는 순간.",
      why: "OpenLoop의 워크플로우는 글로벌 발견(Global Discovery) → GitHub 기여(GitHub Contribution)로 끝나고 다시 처음으로 돌아간다.",
      note: "목표를 표현한 문구. 포스트에서도 '실제로 리뷰어가 늘었다'는 성과로 쓰지 않는다.",
    },
  ],
  glossary: [
    {
      scene: "Season 13 로드맵",
      summary: "로드맵의 네 단계 이름은 README의 Key Milestones(BUILD/CURATE/DEVELOP/SCALE THE LOOP)에서 왔다.",
      terms: [
        { term: "KICKOFF", reading: "킥오프", meaning: "시작 모임. W01 오리엔테이션(2026.10.05, 오프라인)", where: "로드맵 1행" },
        { term: "BUILD", reading: "빌드 (만들기)", meaning: "기존 콘텐츠와 링크드인 사례를 보고 포맷을 직접 만들어 비교", where: "로드맵 2행" },
        { term: "CURATE", reading: "큐레이트 (골라 다듬기)", meaning: "고른 포맷을 표준 형식·단계·QA 기준으로 정리", where: "로드맵 3행" },
        { term: "DEVELOP", reading: "디벨롭 (개발)", meaning: "공유 레포에서 워크플로우 구성 요소를 만들고 연결·테스트 (Codex 또는 Claude Code)", where: "로드맵 4행" },
        { term: "SCALE", reading: "스케일 (확장)", meaning: "문서화하고, 다른 사람이 문서만 보고 재현할 수 있는지 시험", where: "로드맵 5행" },
        { term: "GRAND GATHERING", reading: "그랜드 개더링", meaning: "가짜연구소 시즌 마무리 발표 행사 (2027.01.09)", where: "로드맵 6행" },
      ],
    },
  ],
  stills: {
    hook: at(0.2),
    translation: at(1.505),
    relation: at(2.6),
    workflow: at(5.3),
    roadmap: at(9.005),
    reviewers: at(11.805),
    "end-card": at(13.855),
  },
  music: { hit: at(12.6), events: { pun: at(1.55), roadmap: at(6.4), dark: at(9.75) } },
};
export default project;
