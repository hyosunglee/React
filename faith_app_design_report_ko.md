# 신앙 중심 반탐욕 공동체 앱 설계 보고서

## 요약

이 보고서는 사용자가 밝힌 배경, 즉 entity["organization","인하대학교","incheon university"] 산사태 생존 경험, 종교인으로 보낸 3년, 현재의 경비 업무, 아내의 선교 비전 지원, 취미 개발자라는 현실을 전제로, “하나님과 더 가까워지도록 돕고, 사람들이 선을 선택하기 쉽게 만들며, 돈 중심 유인을 피하고, 공동체와 선교를 살리는 앱”을 설계하는 데 초점을 둔다. 다만 현재 이 대화 기록에는 사용자가 말한 “12 ideas” 원문이 직접 펼쳐져 있지 않으므로, 본 보고서는 사용자의 목표와 앞선 문맥을 바탕으로 12개 운영 원리를 재구성해 제품 요구와 기능 명세에 연결했다.

시장 관찰 결과는 분명하다. 신앙 앱은 이미 성경·기도 콘텐츠, 그룹 계획, 기도 공유, 교회용 관리 화면, 프라이버시 제어 같은 요소를 잘 구현해 왔고, 세속 행동변화 앱은 부드러운 반복, 시각화, 작은 보상, 명확한 목표관리, 공개 API 같은 도구를 발전시켰다. 반면 금전 패널티 중심 앱은 강한 책임감을 만들 수 있지만, 여러 연구와 사례에서 상당수 사용자가 실제로 돈을 잃고 후생이 악화될 수 있어, 신앙 중심 제품의 기본 루프로 삼기에는 위험하다. 따라서 이 앱의 중심은 “벌금형 신앙 앱”이 아니라 “부드러운 약속, 공동체적 격려, 투명한 청지기성, 회복 중심 UX”여야 한다. citeturn27view0turn27view1turn27view5turn28view0turn26view4turn26view6turn26view8turn25view1turn25view0

핵심 제품 정의는 “개인·소그룹·선교 후원자를 위한 신앙 운영체제”다. 사용자는 하루 3분짜리 규칙적인 영성 루틴을 세우고, 한줄감사와 기도, 통독과 선행 기록을 남기며, 소그룹과 서로 중보하고, 필요할 경우 선교 비전과 재정 사용 현황을 투명하게 확인하고, 후원은 강요 없이 선택한다. 행동과학 측면에서는 자율적으로 선택한 루틴, 능력감이 드는 작은 성공, 맥락에 묶인 반복, if-then 계획, 사회적 지지가 유효하며, 디지털 개입은 “오래 붙잡아 두는 것”보다 목표 달성에 충분한 “effective engagement”를 정의해야 한다. citeturn21view1turn21view4turn21view5turn23view0turn31search2turn21view2turn25view0

권고안은 다섯 가지로 압축된다. 첫째, MVP는 광고가 없는 한국어 PWA 중심으로 시작하고, “오늘의 규칙”, “한줄감사”, “기도 요청”, “통독/큐티”, “소그룹”, “선교 보드”의 여섯 흐름만 먼저 완성한다. 둘째, streak는 엄격한 연속결석 벌점이 아니라 “실패해도 다시 시작할 수 있는 회복적 일관성”으로 설계한다. 셋째, 후원은 초기에는 외부 링크나 호스티드 결제창 중심으로 두어 법·보안 리스크를 낮추고, 자체 정기결제는 검증 뒤에 붙인다. 넷째, AI는 묵상 보조자일 뿐 목회자나 선지자처럼 행동해서는 안 되며, 출처 제한·신학 프로필 고지·인간 에스컬레이션이 필요하다. 다섯째, 수익 모델은 무료 코어 + 선택형 후원/구독 + 교회·선교 파트너 스폰서십의 혼합형이 가장 반탐욕 정렬성이 높다. citeturn23view0turn27view7turn37view6turn37view5turn40search4turn26view3turn40search3

## 유사 사례와 경쟁 환경

공개 문서 기준으로 보면, 시장에는 이미 “말씀 유틸리티”, “기도·공동체”, “콘텐츠 구독”, “행동변화 게임화”, “금전형 약속장치”라는 다섯 계열이 존재한다. 중요한 것은 어느 플랫폼이 더 화려한지가 아니라, 어떤 구조가 성경 중심 실천과 반탐욕 윤리에 더 잘 맞는가이다. 아래 표의 “기술/구현 단서”는 공개 개발자 문서나 공식 페이지에서 확인 가능한 범위까지만 적었고, 공개 근거가 없는 실제 스택은 “미확인”으로 처리했다. citeturn27view0turn27view5turn30search2turn29search0turn19view1turn38search1turn39view0

| 구분 | 플랫폼 | 강점 | 수익 모델 | 공동체 모델 | 기술/구현 단서 | 설계 교훈 | 근거 |
|---|---|---|---|---|---|---|---|
| 한국 신앙 | **entity["organization","갓피플","korean christian platform"] 성경** | 한줄감사, 통독모임, 감사/묵상 나눔, 콘텐츠 선물 | 자동결제 없는 콘텐츠 구매·선물형 | 소그룹 통독, 공개·비공개 감사나눔 | 공개 API 미확인 | “감사 미시 습관 + 모임 통독” 조합은 한국 교회 문맥에 매우 잘 맞는다. | citeturn30search2turn30search4turn30search6 |
| 한국 신앙 | **entity["company","두플러스","duranno content app"]** | 전자책, 오디오북, 클래스, QT, 루틴, 커뮤니티 | 구독형 | 랜선 모임·커뮤니티 | 앱+콘텐츠 플랫폼형, 세부 스택 미확인 | 깊은 콘텐츠는 유용하지만, 핵심 영성 루틴까지 paywall에 넣으면 제품 정체성이 흐려진다. | citeturn29search0turn29search3turn29search6 |
| 한국 신앙 | **entity["company","생명의삶","duranno qt app"]** | 오늘의 본문, 기도 카드, 영상/오디오 QT, 캘린더, 소그룹 자료 | 유료 이용기간제 콘텐츠 | 소그룹 나눔 자료 중심 | 모바일 QT 서비스형, 세부 스택 미확인 | 전문 편집형 큐티는 깊이를 주지만, 루틴 생성과 커뮤니티 연결이 약하면 사용 빈도가 줄 수 있다. | citeturn29search1turn29search4 |
| 한국 신앙 | **entity["organization","GOODTV","korean christian tv"] 바이블 애플** | 21개 번역본, 찬송, QT, 통독, 녹음성경, 그룹 채팅 | 무료 + 후원/헌금 접점 | 통독 응원, 그룹 채팅, 말씀 공유 | 웹+앱 복합형, 녹음·채팅 기능 노출 | “내 목소리로 성경 녹음” 같은 사용자 생성 영성 기능은 참여를 깊게 만든다. | citeturn29search2turn29search5turn29search11turn19view4turn19view5 |
| 한국 신앙 | **entity["organization","대한성서공회","korea bible society"] 모바일 성경** | 9개 번역본, 해설, 관주, 검색, 오디오, 읽기 계획, 알람, 공유 | 무료 | 그룹별 읽기 계획 공유 | 성경 유틸리티형 | 기초 유틸리티는 매우 단단해야 하며, 검색·해설·계획은 초기 완성도가 높아야 한다. | citeturn19view1 |
| 글로벌 신앙 | **entity["organization","YouVersion","life.church bible app"]** | daily spiritual rhythms, 친구와 함께하는 Plans, 기도 privacy/chain, 다국어 | 기부 기반 무료, 광고·데이터 판매 비지향 | 친구 기반 플랜과 기도 연결 | 대규모 파트너 네트워크, 교회용 자료 | 무료 코어 + 친구와 함께 읽기 + 기도 프라이버시 조합은 매우 강력한 기준점이다. | citeturn27view0turn27view1turn27view2turn40search4turn40search8 |
| 글로벌 신앙 | **entity["company","Hallow","prayer app company"]** | 기도 루틴, 목표/스트릭, 커뮤니티 채팅, 기도의도, 교회 어드민 대시보드, 신고 | 무료 체험 + 구독 + gift subscription + parish/school sponsor | parish, group, broadcast, reported content | 모바일 앱 + 파트너용 dashboard | 개인 루틴만이 아니라 교회 운영용 관리도구와 신고 흐름을 같이 설계해야 확장된다. | citeturn27view4turn27view5turn27view6turn28view0turn40search1turn40search3turn40search5 |
| 글로벌 신앙 | **entity["company","Pray.com","faith media app"]** | daily prayer, podcasts, prayer requests, community, giving | 무료 코어 + Premium + tip-supported giving | community + giving | giving platform 통합 | 기도와 후원을 한 동선에 넣되, 팁과 비용 구조가 강요가 아니라 선택으로 보여야 한다. | citeturn27view7turn27view8turn18search1 |
| 글로벌 신앙 | **entity["company","Glorify","christian devotional app"]** | daily devotional, mindfulness, music, courses, community | **확실하지 않음**: 공식 기능 페이지 검색 범위에서 세부 수익 구조 미확인 | online community group | 앱 중심, 세부 스택 미확인 | 신앙 앱도 평안·수면·음악·코스처럼 삶 전체를 다룰 수 있지만, 홈 화면은 단순해야 한다. | citeturn27view10 |
| 세속 행동변화 | **entity["company","Habitica","gamified habit app"]** | habit/daily/todo, avatar, party quest, social accountability, public API | 무료 코어 + optional subscriptions/IAP | party/guild | 공식 API 문서 공개 | 게임화는 쓸 수 있지만 목적은 점수나 전리품이 아니라 선한 선택의 지속 가능성이어야 한다. | citeturn38search1turn38search3turn38search5 |
| 세속 행동변화 | **entity["company","Finch","self care app"]** | goals, reflections, breathing, timers, encouragement, gentle streaks | core free + optional subscription | 친구에게 good vibes | 도움말 중심, 공개 API 미확인 | 회복적 언어와 “부드러운 일관성”은 죄책감 방지에 특히 유용하다. | citeturn26view3turn26view4 |
| 세속 행동변화 | **entity["company","Beeminder","goal tracking app"]** | graph-driven goals, pledge escalation, autofetch/API | pledge-based charges | 개인 중심 + 데이터 연동 | 공개 API와 goal resource 매우 풍부 | 데이터 엄밀성과 자동 연동은 배울 만하지만, 돈을 거는 기본 루프는 신앙형 MVP에 부적합하다. | citeturn26view6turn39view0turn25view1 |
| 세속 행동변화 | **entity["company","stickK","commitment platform"]** | referees, supporters, journal, financial stakes, anti-charity | 무료 플랫폼 + stake routing | referee/supporter 구조 | 웹 플랫폼형 | “검증자+응원자” 구조는 유용하지만, 벌금형 계약은 공동체에 수치심과 반감을 만들 수 있다. | citeturn26view7turn26view8turn25view1 |

기능 관점에서 보면 복사할 것은 세 가지다. 첫째, YouVersion·Hallow·갓피플·바이블 애플이 보여 주는 “말씀→기도→공동체→공유”의 짧은 루프다. 둘째, Finch와 일부 Habitica가 보여 주는 “부드러운 격려 언어, 작은 성공 축적, 과도한 죄책감 방지”다. 셋째, 대한성서공회와 Beeminder가 보여 주는 “기본 유틸리티와 데이터 정확성”이다. citeturn27view1turn27view5turn30search4turn29search11turn26view4turn38search1turn19view1turn39view0

반대로 복사하면 안 되는 것도 분명하다. Hallow와 Pray.com처럼 공동체와 파트너십은 중요하지만, 제품 중심이 곧바로 결제나 캠페인 압박으로 넘어가면 신앙적 동기보다 운영 KPI가 앞서게 된다. 또 Beeminder나 stickK처럼 금전 패널티를 중심에 두는 구조는 어떤 사용자에게는 효과가 있더라도, 평균적으로는 많은 사용자가 약속한 돈을 잃고 후생이 나빠질 수 있으며, 회개·복음·회복이라는 제품 세계관과도 충돌한다. citeturn27view7turn27view8turn25view1turn26view8

따라서 본 제품의 포지셔닝은 “faith OS with soft accountability”가 적절하다. 즉, 성경·기도·감사·선행·후원이라는 행위를 한 곳에 모으되, 유인은 공동체적 약속과 투명성에서 나오고, 금전은 후원과 청지기 영역에서만 조심스럽게 다루며, 스트릭과 리마인더는 회복적이어야 한다. citeturn23view0turn21view1turn31search2turn25view0

## 제품 요구와 사용자 경험

행동변화 연구를 단순화하면 제품 설계의 기준은 명확하다. 루틴은 같은 맥락에서 반복될수록 자동성이 높아지고, 하루를 한 번 놓쳤다고 해서 습관 형성이 망가지지는 않는다. 자율적 동기와 “내가 할 수 있다”는 능력감은 행동변화 효과를 매개하며, if-then 계획과 적절한 리마인더는 목표 수행을 돕는다. 온라인 사회적 연결은 효과가 크지는 않더라도 의미 있는 도움을 줄 수 있고, 디지털 개입은 체류시간보다 “충분히 도움이 되는 참여”를 정의해야 한다. 이 제품은 이 원리를 그대로 받아 “짧고, 반복 가능하고, 회복 가능한 신앙 루프”를 핵심으로 설계해야 한다. citeturn23view0turn21view1turn21view4turn21view5turn31search2turn21view2

### 대상 사용자

| 페르소나 | 핵심 상황 | 주요 고통 | 원하는 변화 | MVP에서 중요한 기능 |
|---|---|---|---|---|
| 재난 생존형 회복자 | 상처 경험이 있고 신앙을 통해 회복을 추구 | 압박형 메시지, 수치심, 과도한 노출에 취약 | 안전하게 하나님께 가까워짐 | 비공개 기본값, 회복적 리마인더, 짧은 루틴 |
| 교대근무 평신도 | 일정이 불규칙하고 피로가 큼 | “매일 아침 6시 묵상” 같은 고정 루틴과 불일치 | 현실 일정에 맞는 신앙 리듬 | shift-aware 계획, quiet hours, 빠른 체크인 |
| 선교 비전 지원자 | 선교 비전을 돕고 싶지만 과장된 후원 UX는 싫음 | 재정 필요와 실제 사용 내역이 불투명 | 기도·소식·후원이 연결된 투명한 흐름 | 선교 보드, 집행 공개, 선택형 후원 |
| 소그룹 리더 | 사람들을 격려하고 안전하게 모임을 운영해야 함 | 운영 피로, 신고/분쟁 처리 부담 | 쉽게 초대하고 관리하는 도구 | 그룹 역할, broadcast, 신고 검토 |
| 탐색자/새신자 | 교회 문화에 익숙하지 않음 | 종교 용어 장벽, 과한 공개성 | 부담 없이 작게 시작 | guided onboarding, beginner mode |

### 재구성한 12개 운영 원리와 우선 기능

현재 보이는 문맥을 기준으로 재구성한 12개 운영 원리는 다음과 같다. 이 목록은 제품 철학이면서 동시에 기능 우선순위 기준이다.

| 우선 | 기능 명세 | 대응하는 운영 원리 | MVP 기준 |
|---|---|---|---|
| P0 | 오늘의 규칙 설계기 | 하나님과 가까워지는 일상 리듬, 선을 쉽게 선택하게 하는 구조 | 1~5개의 미시 실천을 만들고, 근무/생활 리듬에 따라 알림 창을 설정할 수 있어야 함 |
| P0 | 한줄감사 | 감사와 정직한 성찰 | 15초 안에 기록 가능, 공개/비공개 전환 가능, 태그 가능 |
| P0 | 기도 요청과 응답 | 공동체 중보, 회복 중심 상호작용 | 개인/그룹/전체 공개 범위, “기도했어요” 응답, 과잉댓글 제한 |
| P0 | 통독/큐티 계획과 진도 | 말씀 기반 반복, 현실 적합한 실천 | 개인·모임 모두 진도 확인 가능, 놓친 날은 유연하게 재계획 가능 |
| P0 | 소그룹/모임 기능 | 혼자보다 함께 걷는 공동체 | 초대 링크, 역할(리더/멤버), 그룹 피드, 주간 broadcast |
| P0 | 부드러운 약속/리마인더 엔진 | 돈 없는 책임감, 회복 가능한 습관 | if-then 계획, quiet hours, 강압 문구 금지, missed day grace 적용 |
| P1 | 선행 챌린지와 봉사 로그 | 선의 축적, 일상의 거룩 | 공개/익명 선택, local/offline 행동 기록, 사진은 선택 |
| P1 | 선교 비전 보드 | 아내의 선교 비전 지원, 공동체적 참여 | 기도제목, 필요 항목, 진행 업데이트, 후원 링크/동선 제공 |
| P1 | 투명 재정보드 | 청지기성, 반탐욕 운영 | 총액·용처·집행 일자·증빙 메모 공개, 개인 후원 순위 비노출 |
| P1 | 멘토/간증 라이브러리 | 위인·증인의 지혜 계승 | 짧은 간증 카드, 공동체 추천, 신고와 검수 |
| P1 | 집중 모드/디지털 금식 | 악한 자극보다 선한 집중을 쉽게 | 10/25/50분 집중, 안식일 모드, 알림 묶기 |
| P2 | AI 묵상 코파일럿 | AI는 보조자이지 영적 권위가 아님 | 승인된 자료만 참조, 확신 없는 경우 답변 보류, 인간 리더 연결 |
| P2 | 안전센터와 신고 처리 | 공동체 보호, 신학·윤리적 안전 | 신고, 차단, 상담/도움 링크, 관리자 SLA |
| P2 | 데이터 내보내기/삭제 셀프서비스 | 투명성과 자기통제 | 내 기록 export, 계정 삭제, 보관기간 표시 |

## 기술 아키텍처와 외부 연동

기술 전략은 “한 코드베이스, 낮은 운영 복잡도, 한국 결제 적합성, 프라이버시 우선”이다. 따라서 초기에는 모바일 앱을 따로 두기보다 PWA 중심으로 빠르게 출시하고, 이후 반응이 좋으면 네이티브 셸을 붙이는 편이 맞다. 인증은 이메일/소셜/익명 시작이 가능해야 하고, 푸시는 기본 제공되며, 결제는 가급적 호스티드/위젯 방식으로 처리해 PCI 부담을 줄이는 것이 좋다. citeturn37view0turn37view2turn37view6turn37view7

## 개인정보·보안·신학·윤리 안전장치

이 앱이 일반 생산성 앱과 다른 지점은, 여기에는 기도제목, 죄책감, 관계 갈등, 재정 후원, 선교 비전, 상처 경험 같은 고감도 데이터가 섞인다는 점이다. 따라서 보안은 “해킹 방지”만이 아니라 “사람의 양심과 상처를 지키는 구조”까지 포함해야 한다.

## MVP 로드맵과 지속가능한 수익 구조

핵심은 범위를 작게 잡는 것이다. 디지털 행동개입 가이드는 빠르게 변하는 환경에서는 개발 전·중·후 전 단계에서 평가를 붙이고, 무엇이 “충분한 참여”인지 먼저 정의하라고 권고한다.

## 검증 계획과 개발 실행 명세

개발보다 먼저 검증해야 할 가설은 세 가지다. 첫째, 한국 교회/탐색자 문맥에서 “3분 루틴 + 한줄감사 + 기도 요청”이 실제로 유지되는가. 둘째, 그룹 중보와 통독이 죄책감이 아니라 지지로 느껴지는가. 셋째, 선교 보드가 “모금 도구”가 아니라 “기도와 청지기성의 창”으로 받아들여지는가.

### 샘플 API와 코드

권장 최소 API surface는 아래 정도면 충분하다.

| Method | Endpoint | 설명 |
|---|---|---|
| POST | `/v1/rule-plans` | 오늘의 규칙 생성/수정 |
| POST | `/v1/check-ins` | 체크인 기록 |
| POST | `/v1/gratitude-notes` | 한줄감사 생성 |
| POST | `/v1/prayer-requests` | 기도 요청 생성 |
| POST | `/v1/reading-progress` | 통독 진도 업데이트 |
| POST | `/v1/communities` | 모임 생성 |
| POST | `/v1/communities/:id/invites` | 초대 링크 생성 |
| POST | `/v1/mission-campaigns` | 선교 보드 생성 |
| POST | `/v1/mission-campaigns/:id/donation-intents` | 후원 결제 intent 생성 |
| POST | `/v1/reports` | 신고 생성 |
| GET | `/v1/me/export` | 데이터 내보내기 |
| DELETE | `/v1/me` | 계정 삭제 요청 |

다음은 Node/TypeScript 스타일의 체크인 생성 예시다.

```ts
import express from "express";
import { z } from "zod";

const router = express.Router();

const CheckInSchema = z.object({
  rulePlanId: z.string().uuid(),
  status: z.enum(["done", "partial", "skipped"]),
  mood: z.enum(["peaceful", "tired", "anxious", "grateful"]).optional(),
  note: z.string().max(500).optional(),
  idempotencyKey: z.string().min(8),
});

router.post("/v1/check-ins", async (req, res) => {
  const userId = req.user.id; // auth middleware assumed
  const body = CheckInSchema.parse(req.body);

  const existing = await db.checkIn.findUnique({
    where: { userId_idempotencyKey: { userId, idempotencyKey: body.idempotencyKey } },
  });
  if (existing) return res.status(200).json(existing);

  const plan = await db.rulePlan.findFirst({
    where: { id: body.rulePlanId, userId, archivedAt: null },
  });
  if (!plan) return res.status(404).json({ error: "RULE_PLAN_NOT_FOUND" });

  const now = new Date();
  const checkIn = await db.checkIn.create({
    data: {
      userId,
      rulePlanId: body.rulePlanId,
      status: body.status,
      mood: body.mood ?? null,
      note: body.note ?? null,
      idempotencyKey: body.idempotencyKey,
      checkedAt: now,
      streakMode: "grace",
    },
  });

  await db.auditEvent.create({
    data: {
      actorUserId: userId,
      action: "check_in.created",
      objectType: "check_in",
      objectId: checkIn.id,
      metadata: JSON.stringify({ rulePlanId: body.rulePlanId, status: body.status }),
      createdAt: now,
    },
  });

  const nextAction =
    body.status === "done"
      ? { type: "gratitude_prompt", message: "오늘 감사 한 줄을 남겨 보세요." }
      : { type: "grace_prompt", message: "괜찮아요. 내일을 위해 시간을 다시 잡아 볼까요?" };

  return res.status(201).json({ checkIn, nextAction });
});

export default router;
```

### 대표 참고 자료

대표 플랫폼과 사례는 YouVersion, Hallow, Pray.com, 갓피플 성경, 두플러스, 생명의삶, GOODTV 바이블 애플, 대한성서공회 모바일 성경, Finch, Habitica, Beeminder, stickK가 특히 유용하다.

### 주요 사용자 여정과 와이어프레임

핵심 여정은 “온보딩 → 오늘의 규칙 → 한줄감사/기도 → 그룹 연결 → 주간 리뷰 → 선택형 선교 참여”다. 이 흐름은 자율적 루틴 설정, 계획된 맥락 반복, 사회적 지지, 과도하지 않은 리마인더라는 행동과학 원리와 맞닿아 있다. 특히 “하루를 놓치면 실패”가 아니라 “놓친 날을 흡수하고 다시 이어지는 구조”가 중요하다. citeturn21view1turn21view4turn23view0turn31search2

```mermaid
flowchart LR
    A[온보딩] --> B[역할 선택: 개인/모임/선교지원/탐색자]
    B --> C[오늘의 규칙 만들기]
    C --> D[한줄감사]
    C --> E[기도 요청]
    C --> F[통독/큐티 체크]
    D --> G[주간 리뷰]
    E --> H[공동체 중보]
    F --> H
    G --> I[선행 챌린지]
    G --> J[선교 보드 보기]
    J --> K[후원 또는 기도 동참]
```

와이어프레임은 화려하기보다 차분해야 한다. 홈 화면은 피드형 무한 스크롤보다 “오늘 내가 해야 할 3개”가 보여야 한다. 선교 보드는 “얼마가 부족하다”보다 “무엇을 위해, 어떻게 쓰이고, 지금 어떤 기도가 필요한가”를 앞에 둬야 한다. 공개 간증은 opt-in이어야 하고, 개인 성찰은 기본적으로 잠겨 있어야 한다. 이 원칙은 Hallow의 공유 제어, 갓피플의 공개/비공개 감사, Pray.com의 커뮤니티와 giving 동선, OECD의 행동개입 윤리 원칙과도 정합적이다. citeturn28view0turn30search4turn27view7turn25view0

```text
[홈]
┌──────────────────────────────┐
│ 오늘의 규칙                   │
│ 1) 말씀 3분   [시작]          │
│ 2) 한줄감사   [기록]          │
│ 3) 중보 1건   [기도]          │
├──────────────────────────────┤
│ 오늘의 본문 / 큐티 한줄 요약  │
│ [본문 보기] [소그룹과 나누기] │
├──────────────────────────────┤
│ 이번 주 선행 챌린지           │
│ [작게 실천] [익명 기록]       │
└──────────────────────────────┘

[기도/감사 작성]
┌──────────────────────────────┐
│ 한줄감사                     │
│ 오늘 감사한 일을 적어보세요   │
│ [비공개] [모임 공유]         │
│ [저장]                       │
├──────────────────────────────┤
│ 기도 요청                    │
│ [나만 보기] [모임] [전체]    │
│ [저장]                       │
└──────────────────────────────┘

[선교 보드]
┌──────────────────────────────┐
│ 이번 달 기도 제목            │
│ - 현장 이동                  │
│ - 언어 적응                  │
├──────────────────────────────┤
│ 필요한 경비 / 집행 현황       │
│ 총 필요 100 / 확보 62        │
│ 사용: 이동 / 숙식 / 자료비   │
├──────────────────────────────┤
│ [기도로 동참] [후원하기]      │
└──────────────────────────────┘
```

### 데이터 모델

데이터 모델은 ‘영성 실천’, ‘공동체’, ‘선교/후원’, ‘안전/감사로그’ 네 축으로 나누는 것이 낫다. 제품의 신학·윤리적 안전을 위해 중요한 원칙은 “개인 영성 데이터와 공개 커뮤니티 데이터를 논리적으로 분리”하는 것이다. 특히 기도 요청, 성찰 기록, 선교 후원 데이터는 기본 비공개와 보관기간 정책을 가져야 하며, 공개 여부는 객체 단위로 선택해야 한다. 이는 개인정보 최소수집과 목적 제한, 안전조치 의무 요구와 맞아 있다. citeturn35view4turn35view3

```mermaid
erDiagram
    USER ||--o{ MEMBERSHIP : joins
    COMMUNITY ||--o{ MEMBERSHIP : has
    USER ||--o{ RULE_PLAN : owns
    RULE_PLAN ||--o{ CHECKIN : logs
    USER ||--o{ GRATITUDE_NOTE : writes
    USER ||--o{ REFLECTION_ENTRY : keeps
    USER ||--o{ PRAYER_REQUEST : submits
    COMMUNITY ||--o{ PRAYER_REQUEST : hosts
    PRAYER_REQUEST ||--o{ PRAYER_RESPONSE : receives
    COMMUNITY ||--o{ READING_PLAN : runs
    USER ||--o{ READING_PROGRESS : records
    COMMUNITY ||--o{ SERVICE_CHALLENGE : runs
    USER ||--o{ SERVICE_LOG : records
    COMMUNITY ||--o{ MISSION_CAMPAIGN : publishes
    MISSION_CAMPAIGN ||--o{ DONATION_INTENT : accepts
    DONATION_INTENT ||--o| PAYMENT_TXN : settles
    USER ||--o{ CONSENT_RECORD : grants
    USER ||--o{ NOTIFICATION_PREF : configures
    USER ||--o{ AUDIT_EVENT : triggers
    USER ||--o{ MODERATION_REPORT : files
    MODERATION_REPORT ||--o| MODERATION_CASE : becomes
```

권장 핵심 엔터티는 다음과 같다. `User`는 역할, 신학 프로필, 타임존, quiet hours를 가진다. `RulePlan`은 사용자가 세운 1~5개 일상 실천을 정의하고, `CheckIn`은 완료 여부와 감정 상태, grace 상태를 가진다. `PrayerRequest`는 visibility와 escalation flag를 가진다. `MissionCampaign`은 설명, 기도제목, 필요 금액, 집행 내역 요약을 갖고, 실제 결제 정보는 `PaymentTxn`에 최소한으로만 남긴다. `AuditEvent`는 관리자와 민감행위 추적용으로 필수다. 이 구조는 MVP에서 충분히 단순하면서도 이후 확장에 안정적이다. citeturn35view3turn35view0turn35view1

### 참조 아키텍처

```mermaid
graph TD
    A[PWA 클라이언트] --> B[API Gateway]
    A --> C[Auth Layer]
    C --> B
    B --> D[Practice Service]
    B --> E[Community Service]
    B --> F[Mission Service]
    B --> G[Moderation Service]
    B --> H[Notification Orchestrator]
    B --> I[Analytics Service]
    B --> J[AI Guardrail Service]

    D --> K[(PostgreSQL)]
    E --> K
    F --> K
    G --> K
    I --> K

    H --> L[(Redis/Queue)]
    D --> L
    E --> L

    B --> M[(Object Storage)]
    J --> N[Approved Content Store]

    F --> O[Payment Provider]
    H --> P[Push/SMS/AlimTalk]
    G --> Q[Admin Console]
```

### 데이터 흐름

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client
    participant A as API
    participant P as Payment Provider
    participant L as Ledger
    participant N as Notifier
    participant D as Dashboard

    U->>C: 선교 보드 열기
    C->>A: donation-intent 생성
    A->>P: 결제 위젯/호스티드 결제 요청
    P-->>C: 결제 진행
    P-->>A: webhook success/fail
    A->>L: 거래 및 집행 로그 기록
    A->>D: 집계 대시보드 갱신
    A->>N: 사용자/운영자 알림 발송
    N-->>U: 영수/감사/업데이트 알림
```

### API 및 연동 제안

| 범주 | 권장 옵션 | 이유 | 주의점 | 근거 |
|---|---|---|---|---|
| 인증 | **entity["company","Firebase","google developer platform"] Authentication** + **entity["company","카카오","korean internet company"] 로그인** | 이메일/비밀번호, 소셜 로그인, 익명 시작, MFA 확장 가능 | 관리자/재정권한 계정은 별도 MFA 권장 | citeturn37view0turn37view3turn37view4 |
| 푸시 알림 | Firebase Cloud Messaging | iOS/Android/Web에 공통 푸시 | 푸시는 opt-in, quiet hours 필수 | citeturn37view2 |
| 한국 결제 | **entity["company","토스페이먼츠","korean pg company"] 결제위젯** | 빠른 연동, UI/결제수단 운영 편의성 | 자동결제는 법·동의·취소 UX 정비 후 | citeturn37view6turn37view5 |
| 글로벌 후원 | **entity["company","PayPal","online payments company"] Donate SDK** 또는 **entity["company","Stripe","payments platform"]** recurring payments | 해외 후원자와 다국적 결제에 유리 | 국내 비영리/세무 구조와 분리 검토 필요 | citeturn37view7turn13search1turn13search12 |
| 서비스 알림 | 카카오 알림톡 딜러사 + FCM 보조 | 한국 사용성 우수 | Kakao Developers 포럼 안내상 일반 메시지 API는 1:1 개인간 발송 중심이며, 서비스 알림은 알림톡이 더 적합 | citeturn13search10turn16search13 |
| 로그/감사 | 구조화 로그 + 감사 이벤트 저장 | 분쟁, 삭제 요청, 관리자 오남용 추적 가능 | 관리자 조회도 전부 감사 대상 | citeturn35view3turn35view0 |

### 보안·개인정보 정책

아래 8개 정책은 MVP부터 “필수”다.

| 정책 | 구체 요구 | 근거 |
|---|---|---|
| 최소수집 정책 | 가입 시 필수값은 최소화하고, 교단·직분·프로필 소개·사진·전화번호는 선택으로 분리한다. 최소 정보에 동의하지 않았다는 이유로 핵심 서비스 제공을 거부하지 않는다. | citeturn35view4 |
| 목적 제한과 분리 동의 | 기도/감사/성찰 데이터, 선교 후원 데이터, 마케팅/알림 데이터는 동의와 저장 영역을 분리한다. 제3자 제공은 별도 동의가 있어야 한다. | citeturn35view4 |
| 안전조치와 접속기록 보관 | 내부관리계획, 접근권한 제한, 접속기록 보관, 기술적·관리적·물리적 보호조치를 운영한다. | citeturn35view3turn36view0 |
| 세션·쿠키 보안 | 로그아웃 및 만료 시 세션 무효화, 다른 기기 세션 종료 옵션, Secure/HttpOnly/SameSite 쿠키, 관리자 재인증을 적용한다. | citeturn35view0turn35view1 |
| 관리자 강한 인증 | 그룹 리더보다 높은 권한, 특히 재정·신고 처리·사용자 조회가 가능한 계정에는 MFA와 감사로그를 필수화한다. | citeturn35view2turn37view0 |
| 민감 영성 데이터 비공개 기본값 | 기도제목, 성찰, 회개성 기록, 재난/상처 관련 메모는 기본 비공개로 저장하고, 공유는 객체 단위 opt-in으로만 허용한다. | citeturn28view0turn30search4 |
| 신고·차단·모더레이션 정책 | 모든 공개 콘텐츠는 신고 대상이어야 하며, 운영자는 리포트 대시보드에서 검토·조치·기록을 남겨야 한다. | citeturn27view6turn28view0 |
| 삭제·내보내기·보관기간 정책 | 사용자는 기록 export, 계정 삭제, 남은 보관기간을 직접 확인해야 하며, 결제·회계 등 법정 보관 필요 자료만 별도 보관한다. | citeturn35view4turn36view0 |

### 테스트·파일럿·A/B 실험

| 실험 | A안 | B안 | 성공 지표 | 가드레일 |
|---|---|---|---|---|
| 리마인더 카피 | “오늘 3분만 이어가요” | “오늘 루틴을 완료하세요” | 체크인율, 압박감 설문 | 압박감 증가 시 즉시 중단 |
| 홈 화면 순서 | 말씀→감사→기도 | 감사→말씀→기도 | 첫 주 재방문율 | 말씀 소비 감소 여부 확인 |
| 놓친 날 처리 | grace 메시지 + 재계획 | 단순 미완료 표시 | 다음날 복귀율 | 죄책감 증가 금지 |
| 그룹 피드 | 응원 버튼 중심 | 댓글 중심 | 그룹 참여율 | 독설/과개입 신고율 확인 |
| 선교 보드 CTA | 기도로 동참 우선 | 후원하기 우선 | 보드 체류, 후원 전환, 불편감 | pressure complaint 금지 |
| AI 카드 위치 | 본문 아래 | 홈 최상단 | AI 사용률, 본문 열람률 | 본문 열람률 하락 시 폐기 |
