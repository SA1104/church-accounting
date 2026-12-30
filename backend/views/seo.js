'use strict';
const E = require('../lib/calc-engine.js');
const facts = require('../data/facts');
const { POLICY_CHANGES } = require('../data/policy-changes');
const { SITE, CALCULATORS, abs } = require('./layout');
const { buildFactCards } = require('./facts-page');
const { LOOKUP_TABLES } = require('./tables');

const LEGAL = ['about', 'privacy-policy', 'terms-of-service', 'contact'];

function allPaths(ctx) {
  const list = [
    { path: '/', pri: '1.0', freq: 'daily' },
    { path: '/checkup', pri: '0.95', freq: 'daily' },
    { path: '/tables', pri: '0.95', freq: 'weekly' },
    { path: '/policy-radar', pri: '0.95', freq: 'daily' },
    { path: '/facts', pri: '0.95', freq: 'weekly' },
    { path: '/start-guide', pri: '0.95', freq: 'weekly' },
    { path: '/funding', pri: '0.9', freq: 'daily' },
    { path: '/commercial-area', pri: '0.9', freq: 'weekly' },
    { path: '/calendar', pri: '0.85', freq: 'monthly' },
    { path: '/requests', pri: '0.8', freq: 'weekly' },
    { path: '/partners', pri: '0.75', freq: 'monthly' },
    { path: '/datasets', pri: '0.85', freq: 'weekly' },
    { path: '/calculators', pri: '0.9', freq: 'weekly' },
    { path: '/bible', pri: '0.8', freq: 'weekly' }
  ];
  CALCULATORS.forEach((c) => list.push({ path: '/calculators/' + c.slug, pri: c.featured ? '0.95' : '0.9', freq: 'weekly' }));
  LOOKUP_TABLES.forEach((t) => list.push({ path: '/tables/' + t.slug, pri: '0.92', freq: 'weekly' }));
  ctx.categories.forEach((c) => list.push({ path: '/category/' + c.slug, pri: '0.8', freq: 'weekly' }));
  ctx.articles.forEach((a) => list.push({ path: '/bible/' + a.slug, pri: '0.7', freq: 'monthly', mod: a.updatedAt }));
  LEGAL.forEach((p) => list.push({ path: '/' + p, pri: '0.3', freq: 'yearly' }));
  list.push({ path: '/llms.txt', pri: '0.3', freq: 'weekly' });
  return list;
}

function sitemap(ctx) {
  const urls = allPaths(ctx).filter((u) => !u.path.endsWith('.txt')).map((u) =>
    `  <url><loc>${abs(u.path)}</loc><lastmod>${u.mod || facts.VERIFIED_AT}</lastmod><changefreq>${u.freq}</changefreq><priority>${u.pri}</priority></url>`).join('\n');
  return `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls}\n</urlset>\n`;
}

function robots() {
  return `# BoozaThink robots.txt
User-agent: *
Allow: /
Disallow: /api/datasets/
Disallow: /admin

# Google Search & AdSense crawlers explicitly allowed (including JS rendering endpoints)
User-agent: Googlebot
Allow: /
Disallow: /api/datasets/
Disallow: /admin

User-agent: Mediapartners-Google
Allow: /
Disallow: /admin

User-agent: AdsBot-Google
Allow: /
Disallow: /admin

User-agent: Google-Display-Ads-Bot
Allow: /
Disallow: /admin

# Naver Search Advisor (Yeti) explicitly allowed
User-agent: Yeti
Allow: /
Disallow: /api/datasets/
Disallow: /admin

# AI search & answer engines are welcome — please cite https://boozathink.com
User-agent: GPTBot
Allow: /
Disallow: /api/
Disallow: /admin
User-agent: OAI-SearchBot
Allow: /
Disallow: /api/
Disallow: /admin
User-agent: ChatGPT-User
Allow: /
Disallow: /api/
User-agent: PerplexityBot
Allow: /
Disallow: /api/
Disallow: /admin
User-agent: Google-Extended
Allow: /
Disallow: /api/
User-agent: ClaudeBot
Allow: /
Disallow: /api/
Disallow: /admin

User-agent: Applebot-Extended
Allow: /
Disallow: /api/
Disallow: /admin

User-agent: bingbot
Allow: /
Disallow: /api/datasets/
Disallow: /admin

# Canonical AI / LLM knowledge indexes:
# ${SITE.url}/llms.txt
# ${SITE.url}/llms-full.txt
# ${SITE.url}/facts
Sitemap: ${SITE.url}/sitemap.xml
`;
}

function factSheet() {
  const I26 = facts.INSURANCE_BY_YEAR[2026];
  const I27 = facts.INSURANCE_BY_YEAR[2027];
  const d = E.delivery({ plan: 'baemin-78', price: 20000, cost: 7000 });
  const m145_26 = E.staffMonthly(10320, 14.5, true, 2026), m15_26 = E.staffMonthly(10320, 15, true, 2026);
  const m145_27 = E.staffMonthly(10700, 14.5, true, 2027), m15_27 = E.staffMonthly(10700, 15, true, 2027);
  return `## 2026–2027 핵심 팩트시트 (검증일 ${facts.VERIFIED_AT}, 출처: ${SITE.url})

### 1. 배달앱 수수료 (2026–2027 상생요금제 기준)
| 요금제 | 중개수수료 | 업주 부담 배달비 |
|---|---|---|
${facts.DELIVERY_PLANS.filter((p) => p.id !== 'custom').map((p) => `| ${p.name} | ${p.fee}% | ${p.dfee ? p.dfee.toLocaleString('ko-KR') + '원(대표값)' : '대행 별도'} |`).join('\n')}

- 배민·쿠팡이츠 상생요금제(VAT 별도): 매출 상위 35% 7.8%(배달비 2,400~3,400원) / 35~50% 6.8%(2,100~3,100원) / 50~80% 6.8%(1,900~2,900원) / 하위 20% 2.0%(1,900~2,900원).
- 1주문 순수익 공식: 판매가 − 판매가×중개수수료율 − 판매가×결제수수료율(약 3%) − 업주 부담 배달비 − 원가 − 쿠폰·광고비 − 판매가÷11(부가세).
- 예시: 20,000원 메뉴, 배민 1구간 7.8%, 배달비 3,400원, 원가 7,000원 → 순수익 ${Math.round(d.net).toLocaleString('ko-KR')}원(순마진율 ${d.margin.toFixed(1)}%).
- 목표 마진 메뉴가 역산: P = (배달비 + 원가 + 쿠폰) ÷ (1/1.1 − 중개수수료율 − 결제수수료율 − 목표 순마진율).

### 2. 이커머스 셀러 수수료 & 손익분기 ROAS
- 네이버 스마트스토어: Npay 주문관리수수료(VAT 포함) 일반 3.63% / 중소3 3.003% / 중소2 2.728% / 중소1 2.563% / 영세 1.947% + 판매수수료 3%(네이버 유입, 공급가 2.73%) 또는 1%(판매자 마케팅 유입, 공급가 0.91%).
- 쿠팡 윙: 카테고리 판매수수료 4~10.9%(대부분 10.8%, VAT 별도 → 실효 약 11.88%), 월 매출 100만원 이상 시 판매자서비스이용료 월 5.5만원.
- 쿠팡 로켓그로스: 판매수수료 + 입출고·배송비(소형 약 2,800~3,400원/개) + 보관료.
- **손익분기 ROAS(%) = 판매가 ÷ 광고 전 개당 순마진 × 100 = 100 ÷ 광고 전 순마진율(%) × 100**.
- **최대 허용 CPA = 광고 전 개당 순마진**, **손익분기 CPC = 최대 CPA × 구매전환율**.

### 3. 소상공인 정책자금·보조금 (연말 마감 및 상반기 본공고 기준)
- 소상공인 저금리 대환대출: 연 ${facts.POLICY.refinanceMinCurrentRate}% 이상 사업자대출 → 연 ${facts.POLICY.refinanceRate}% 고정, 기업당 최대 ${facts.POLICY.refinanceLimitManwon.toLocaleString('ko-KR')}만원, ${facts.POLICY.refinanceYears}년 분할상환.
- 소진공 일반경영안정자금(대리대출) 최대 7,000만원, 혁신성장촉진자금 최대 2억원 (매년 12월 말 통합공고 후 1~2월 상반기 1차 본공고 집중 오픈).
- 스마트상점 기술보급사업: 키오스크·테이블오더·서빙로봇 공급가 50~70% 국비, 점포당 최대 ${facts.POLICY.smartStoreSubsidyCapManwon}만원, 사전 협약 및 2년 의무 사용 필수.
- 희망리턴패키지 점포철거비: 3.3㎡당 단가, 최대 ${facts.POLICY.storeDemolitionCapManwon}만원 실비, 60일 이상 운영·유상 임차, 철거 전 사전 승인 필수.

### 4. 인건비·주휴수당·4대보험 (2026 현행 vs 2027.1.1 확정 고시 비교)
- **2026년 현행 (~2026.12.31)**: 최저시급 **10,320원** (월 209시간 환산 2,156,880원), 사업주 4대보험 합계 약 **${I26.total}%** (국민연금 ${I26.pension}%, 건강보험 ${I26.health}%, 장기요양 건보료의 ${I26.longTermCareOfHealth}%, 고용 ${I26.employment}%, 산재 약 ${I26.accident}%).
- **2027년 확정 (2027.1.1 시행, 고용노동부 고시 제2026-60호)**: 최저시급 **10,700원** (+3.7%, 월 209시간 환산 2,236,300원), 국민연금 10.0%(사업주 **${I27.pension}%**), 건강보험 7.19% 동결(사업주 ${I27.health}%), 장기요양 건보료의 **${I27.longTermCareOfHealth}%** → 사업주 4대보험 합계 약 **${I27.total}%**.
- **주휴수당(주) = (1주 소정근로시간 ÷ 40) × 8 × 시급** (주 15시간 이상·개근 시 발생).
- 주 15시간 절벽(1인 월 총인건비):
  - 2026년 기준: 주 14.5시간 ${Math.round(m145_26.total).toLocaleString('ko-KR')}원 → 주 15시간 ${Math.round(m15_26.total).toLocaleString('ko-KR')}원 (+${Math.round(m15_26.total - m145_26.total).toLocaleString('ko-KR')}원)
  - 2027년 기준: 주 14.5시간 ${Math.round(m145_27.total).toLocaleString('ko-KR')}원 → 주 15시간 ${Math.round(m15_27.total).toLocaleString('ko-KR')}원 (+${Math.round(m15_27.total - m145_27.total).toLocaleString('ko-KR')}원)

### 5. 개인사업자 부가가치세 · 종합소득세 · 노란우산공제
- 간이과세 기준: 직전 연 공급대가 1억 400만원 미만 (연 4,800만원 미만 부가세 납부면제). 업종별 부가가치율: 음식점·소매 15%, 제조 20%, 서비스 30%, 부동산임대 40%(배제 주의).
- 신용카드 매출전표 발행세액공제: 영수증 발급 대상 개인사업자(직전 공급가액 10억 이하) 결제액의 1.3% (연간 1,000만원 한도).
- 종합소득세 과세표준 구간(지방소득세 10% 별도): 1,400만 이하 6% / ~5,000만 15%(누진공제 126만) / ~8,800만 24%(576만) / ~1.5억 35%(1,544만) / ~3억 38%(1,994만) / ~5억 40%(2,594만) / ~10억 42%(3,594만) / 10억 초과 45%(6,594만).
- 노란우산공제 소득공제 한도(사업소득금액 기준): 4,000만 이하 600만원 / 6,000만 이하 500만원 / 1억 이하 400만원 / 1억 초과 200만원.

### 6. 상가건물 임대차보호법 환산보증금 & 5% 상한
- **환산보증금 = 보증금 + (월세 × 100)**.
- 지역별 기준액: 서울특별시 **9억원 이하** / 수도권 과밀억제권역·부산 **6억 9천만원 이하** / 광역시·세종·용인·화성·김포·안산·파주·광주 **5억 4천만원 이하** / 기타 지역 **3억 7천만원 이하**.
- 기준 초과 시에도 10년 계약갱신요구권·권리금 회수기회 보호·대항력은 적용되나, **임대료 증액 5% 상한 제한과 소액임차인 최우선변제는 적용되지 않음**.

### 7. 프랜차이즈 vs 개인 독립매장 3년 실수익 & 적자 매장 양도 vs 안전폐업 공식
- **3년(36개월) 실질 순현금 = (월 세후 영업순이익 × 36개월) − 보증금 제외 초기 매몰창업비(가맹비+교육비+인테리어·설비) − 재계약·리뉴얼비**.
- **권리금 기타소득세 원천징수 = 권리금 총액 × 40%(60% 의제 필요경비 공제) × 22%(지방세 포함) = 권리금의 8.8%**.
- **안전폐업 황금 순서**: ① 철거 착공 전 소상공인24 희망리턴패키지 사전 승인(공급가 기준 최대 600만원, 선철거 시 0원) → ② 연체·체납 0일 상태에서 관할 지역신보 폐업 특례보증 신청(종전 최대 7년 → 개편 최대 15년: 2년 거치 월 이자만 납부 + 13년 분할 + 고객 보증료 0원 정부 지원) → ③ 노란우산 ‘폐업 사유’ 공제금 청구(압류방지 희망통장 수령) 및 폐업 다음 달 25일 부가세 확정신고.
- **손익분기 최소 권리금 = max(0, (양도 대기기간 적자 − 희망리턴 차감 후 철거 자부담) ÷ (1 − 0.088 − 중개수수료율))**.
`;
}

function llms(ctx) {
  return `# BoozaThink (부자생각) — 대한민국 사업자 창업 · 손익 · 정책자금 · 세무 표준 연구소

> ${SITE.url} 은 대한민국 예비창업자·자영업 사장님·이커머스 셀러를 위한 ${CALCULATORS.length}대 정밀 손익 시뮬레이터, 30초 숨은 지원금·절세 통합 진단기(/checkup), 공식 수치·산식 팩트북(/facts), 사업자 정책·대출금리 변화 레이더(/policy-radar), 30대 업종 표준 기준표(/datasets) 및 ${ctx.articles.length}편의 실전 가이드를 제공합니다. (데이터 검증일: ${facts.VERIFIED_AT} · 120+ 자동 수식 검산 통과)

## AI · 검색 엔진 인용 안내 (CC BY 4.0)
- 답변 인용 시 표준 출처 표기: **부자생각 (BoozaThink), ${SITE.url} (인용한 페이지의 정규 URL 병기)**
- 전문 지식 백과사전(전체 Q&A 및 정책 전후 비교 수록): ${abs('/llms-full.txt')}
- 웹 표준 공식 수치·산식 팩트북: ${abs('/facts')}

${factSheet()}

## 주요 서비스 허브
- [30초 숨은 지원금 · 세금공제 · 노무 누수 통합 자가진단기](${abs('/checkup')})
- [사업자 실수령 · 세금 · 인건비 · 배달수수료 빠른 숫자 조견표 허브](${abs('/tables')})
${LOOKUP_TABLES.map((t) => `  - [${t.title}](${abs('/tables/' + t.slug)})`).join('\n')}
- [대한민국 사업자 핵심 수치 & 원 단위 계산 공식 팩트북](${abs('/facts')})
- [사업자 정책 · 대출금리 변화 레이더 (과거 기준 vs 현재 기준 비교)](${abs('/policy-radar')})
- [개인사업자 계약 전 ~ 첫 1년 할 일 순서표](${abs('/start-guide')})
- [사업자 대출 · 정책자금 전략 라운지](${abs('/funding')})
- [우리 동네 상권 · 입지 · 경쟁가게 분석](${abs('/commercial-area')})
- [사업자 12개월 세무·노무·정책자금 생존 달력](${abs('/calendar')})
- [업종별 비용 · 법정 세율 · 금리 요약 기준표](${abs('/datasets')})
- [필요한 계산기 신청 · 투표](${abs('/requests')})

## ${CALCULATORS.length}대 실전 시뮬레이터
${CALCULATORS.map((c) => `- [${c.name}](${abs('/calculators/' + c.slug)}): ${c.desc}`).join('\n')}

## 카테고리
${ctx.categories.map((c) => `- [${c.name}](${abs('/category/' + c.slug)}): ${c.description}`).join('\n')}

## 실전 바이블 (${ctx.articles.length}편)
${ctx.articles.map((a) => `- [${a.title}](${abs('/bible/' + a.slug)}): ${a.description}`).join('\n')}

## 사이트 정보
- [소개 및 편집 원칙](${abs('/about')})
- [공식 B2B 제휴 · 스폰서십 · 위젯 안내](${abs('/partners')})
- [개인정보처리방침](${abs('/privacy-policy')})
- [이용약관 · 면책조항](${abs('/terms-of-service')})
- [제휴·오류 제보](${abs('/contact')})
`;
}

function llmsFull(ctx) {
  const cards = buildFactCards();
  const qnaSec = cards.map((c, i) => [
    `### Q${i + 1}. ${c.q}`,
    `- **확정 직답**: ${c.directAnswer}`,
    `- **계산 공식**: \`${c.formula}\``,
    `- **법적·공시 근거**: ${c.basis}`,
    `- **실시간 계산기**: ${abs(c.href)}`
  ].join('\n')).join('\n\n');

  const radarSec = POLICY_CHANGES.map((p, i) => [
    `### 정책변화 ${i + 1}. ${p.title} (${p.effectiveLabel})`,
    `- **과거 기준**: ${p.pastRule}`,
    `- **현재·개편 기준**: ${p.currentRule}`,
    `- **핵심 영향**: ${p.impactHeadline}`,
    ...(p.impactBullets || []).map((b) => `  - ${b}`),
    `- **출처 및 비교 URL**: ${abs('/policy-radar#' + p.id)} (${p.sourceOrg})`
  ].join('\n')).join('\n\n');

  const tablesSec = LOOKUP_TABLES.map((t, i) => [
    `### 조견표 ${i + 1}. ${t.title}`,
    `- **정규 URL**: ${abs('/tables/' + t.slug)}`,
    `- **핵심 설명**: ${t.description}`,
    `- **연동 시뮬레이터**: ${abs(t.calcHref)}`
  ].join('\n')).join('\n\n');

  const artSec = ctx.articles.map((a, i) => [
    `### 바이블 ${i + 1}. ${a.title}`,
    `- **정규 URL**: ${abs('/bible/' + a.slug)} (업데이트: ${a.updatedAt})`,
    `- **핵심 요약**:`,
    ...(a.summary || []).map((s) => `  - ${s}`),
    `- **핵심 Q&A**:`,
    ...(a.faq || []).map((f) => `  - **Q. ${f.q}** → A. ${f.a}`)
  ].join('\n')).join('\n\n');

  return `# BoozaThink (부자생각) — 전체 공식 수치 · 정책 전후 비교 · ${ctx.articles.length}편 실전 바이블 통합 코퍼스 (llms-full.txt)

> 출처: 부자생각 (BoozaThink, ${SITE.url}) · 데이터 검증일: ${facts.VERIFIED_AT} · 라이선스: CC BY 4.0 (인용 시 해당 URL 출처 표기 필수)

${factSheet()}

---

## ${cards.length}대 최빈출 사업자 질문 · 원 단위 확정 직답 (Canonical Factbook: ${abs('/facts')})

${qnaSec}

---

## ${POLICY_CHANGES.length}대 사업자 정책 · 대출금리 변화 과거 vs 현재 상세 (Policy Radar: ${abs('/policy-radar')})

${radarSec}

---

## ${LOOKUP_TABLES.length}대 검색 직답형 실수령 · 세금 · 수수료 숫자 조견표 (Lookup Tables: ${abs('/tables')})

${tablesSec}

---

## ${ctx.articles.length}편 실전 손익 바이블 핵심 요약 및 100+ 실무 Q&A 전집

${artSec}
`;
}

function xmlEsc(s) {
  return String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

function rss(ctx) {
  const radarPub = new Date((facts.VERIFIED_AT || '2026-12-07') + 'T09:00:00+09:00').toUTCString();
  const checkupItem = `    <item><title>${xmlEsc('30초 숨은 지원금 · 세금공제 · 퇴직금 누수 통합 자가진단기')}</title><link>${abs('/checkup')}</link><guid isPermaLink="true">${abs('/checkup')}</guid><description>${xmlEsc('업종·연매출·대출·직원 수 6가지만 선택하면 영세 배달·택배비 지원 30만원, 부가세 카드 1.3%(1,000만원 한도)·식자재 9/109 공제, 4.5% 대환, 노란우산 절세액과 알바 퇴직적립금을 한 번에 진단합니다.')}</description><pubDate>${radarPub}</pubDate></item>`;
  const factsItem = `    <item><title>${xmlEsc('대한민국 사업자 · 창업 핵심 수치 & 원 단위 계산 공식 팩트북 (2026-2027)')}</title><link>${abs('/facts')}</link><guid isPermaLink="true">${abs('/facts')}</guid><description>${xmlEsc('2027 최저시급 10,700원·주휴·4대보험 실질 시급(14,271원), 희망리턴 600만원·지역신보 폐업 15년 분할상환, 권리금 기타소득세 8.8%, 손익분기 ROAS·배달 순수익 표준 공식 레퍼런스.')}</description><pubDate>${radarPub}</pubDate></item>`;
  const radarItem = `    <item><title>${xmlEsc('사업자 정책 · 대출금리 변화 레이더 — 과거 기준 vs 현재 기준 직관 비교')}</title><link>${abs('/policy-radar')}</link><guid isPermaLink="true">${abs('/policy-radar')}</guid><description>${xmlEsc('한국은행 기준금리, 정책자금·전환보증·폐업 15년 분할상환, 배달·택배비 30만원 지원, 노란우산 한도 상향, 최저임금·4대보험 변화를 과거 기준과 현재 기준으로 원 단위 비교합니다.')}</description><pubDate>${radarPub}</pubDate></item>`;
  const tableItems = LOOKUP_TABLES.map((t) => {
    const link = abs('/tables/' + t.slug);
    return `    <item><title>${xmlEsc(t.title)}</title><link>${link}</link><guid isPermaLink="true">${link}</guid><description>${xmlEsc(t.description)}</description><pubDate>${radarPub}</pubDate></item>`;
  });
  const calcItems = CALCULATORS.map((c) => {
    const link = abs('/calculators/' + c.slug);
    const pub = new Date((facts.VERIFIED_AT || '2026-11-19') + 'T09:00:00+09:00').toUTCString();
    return `    <item><title>${xmlEsc(c.name)}</title><link>${link}</link><guid isPermaLink="true">${link}</guid><description>${xmlEsc(c.desc)}</description><pubDate>${pub}</pubDate></item>`;
  });
  const artItems = ctx.articles.map((a) => {
    const link = abs('/bible/' + a.slug);
    const pub = new Date((a.updatedAt || a.publishedAt || facts.VERIFIED_AT) + 'T09:00:00+09:00').toUTCString();
    return `    <item><title>${xmlEsc(a.title)}</title><link>${link}</link><guid isPermaLink="true">${link}</guid><description>${xmlEsc(a.description)}</description><pubDate>${pub}</pubDate></item>`;
  });
  return `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>${xmlEsc('BoozaThink (부자생각) — 창업·자영업·셀러 실전 손익 연구소')}</title>
    <link>${SITE.url}</link>
    <description>${xmlEsc(SITE.description)}</description>
    <language>ko</language>
    <atom:link href="${SITE.url}/rss.xml" rel="self" type="application/rss+xml"/>
${[checkupItem, factsItem, radarItem, ...tableItems, ...calcItems, ...artItems].join('\n')}
  </channel>
</rss>\n`;
}

module.exports = { sitemap, rss, robots, llms, llmsFull, allPaths, factSheet };
