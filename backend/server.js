'use strict';
/**
 * BoozaThink 2.0 — SSR Hybrid Express Server (6 Simulators + Site-Kit Analytics + 2026↔2027 Intelligence)
 * Render: Build `cd backend && npm install` · Start `cd backend && node server.js`
 * Health: GET /__platform_health_check__ → 200 {"status":"healthy"}
 */
const path = require('path');
const crypto = require('crypto');
require('dotenv').config({ path: path.join(__dirname, '.env') });

const express = require('express');
const compression = require('compression');

const content = require('./data');
const layout = require('./views/layout');
const calcViews = require('./views/calculators');
const startupView = require('./views/startup-view');
const fundingViews = require('./views/funding');
const policyRadarViews = require('./views/policy-radar');
const commercialViews = require('./views/commercial');
const calendarViews = require('./views/calendar');
const startGuideViews = require('./views/start-guide');
const requestsViews = require('./views/requests');
const partnersViews = require('./views/partners');
const factsPageViews = require('./views/facts-page');
const checkupViews = require('./views/checkup');
const tablesViews = require('./views/tables');
const datasetsViews = require('./views/datasets');
const pages = require('./views/pages');
const seo = require('./views/seo');
const adminViews = require('./views/admin');
const fx = require('./lib/fx');
const rates = require('./lib/rates');
const db = require('./lib/db');
const simGuard = require('./lib/sim-guard');
const facts = require('./data/facts');
const { POLICY_CHANGES } = require('./data/policy-changes');
const { MONETIZE_TRACKS, parseMonetizeConfig } = require('./data/monetization-plan');

const app = express();
const PORT = Number(process.env.PORT) || 10000;
const STARTED_AT = new Date().toISOString();
const ADMIN_PASSCODE = process.env.ADMIN_PASSCODE || 'Booza2027!Admin';
const COOKIE_SECRET = process.env.JWT_SECRET || 'boozathink-admin-hmac-2027';
const INDEXNOW_KEY = 'b002a7b1f8c94e31a6d2027b002a741c';

app.disable('x-powered-by');
app.set('trust proxy', true);
app.set('etag', 'strong');

// Express 4 비동기 라우트 예외 포착 래퍼 (일시적 DB/네트워크 순단 시 프로세스 재시작·503 방지)
const asyncRoute = (fn) => (req, res, next) => Promise.resolve(fn(req, res, next)).catch(next);

process.on('unhandledRejection', (reason) => {
  console.error('[unhandledRejection]', reason && reason.stack ? reason.stack : reason);
});
process.on('uncaughtException', (err) => {
  console.error('[uncaughtException]', err && err.stack ? err.stack : err);
});

// ── 1. 헬스체크 & ads.txt (리디렉션 홉 없이 www/apex 양쪽 모두 즉시 200 OK 응답 — IAB ads.txt 규격 준수) ──
app.get('/__platform_health_check__', (req, res) => {
  res.set('Cache-Control', 'no-store');
  res.status(200).json({ status: 'healthy' });
});
app.get('/ads.txt', (req, res, next) => {
  const ads = layout.normalizeAdSenseClient(process.env.ADSENSE_CLIENT || db.getSiteConfig('adsense_client') || layout.DEFAULT_ADSENSE_CLIENT);
  if (!ads) return next();
  res.type('text/plain; charset=utf-8').set('Cache-Control', 'public, max-age=300').send(`google.com, ${ads.pub}, DIRECT, f08c47fec0942fa0\n`);
});

app.use(compression({ threshold: 512 }));

// ── 2. 보안 헤더 ──
app.use((req, res, next) => {
  res.set({
    'X-Content-Type-Options': 'nosniff',
    'X-Frame-Options': 'SAMEORIGIN',
    'Referrer-Policy': 'strict-origin-when-cross-origin',
    'Permissions-Policy': 'camera=(), microphone=(), geolocation=()'
  });
  next();
});

// ── 3. www → apex, 트레일링 슬래시 및 구버전·기본 경로 정규화 ──
app.use((req, res, next) => {
  const host = req.headers.host || '';
  if (/^www\.boozathink\.com$/i.test(host)) return res.redirect(301, 'https://boozathink.com' + req.originalUrl);
  if (req.method === 'GET') {
    if (req.path === '/index.html') return res.redirect(301, '/');
    if (req.path === '/apple-touch-icon.png' || req.path === '/apple-touch-icon-precomposed.png') {
      return res.redirect(301, '/img/apple-touch-icon.png');
    }
    if (req.path.startsWith('/start-guide/persona/')) {
      const pid = encodeURIComponent(req.path.slice('/start-guide/persona/'.length).replace(/\/+$/, ''));
      return res.redirect(301, pid ? `/start-guide?persona=${pid}` : '/start-guide');
    }
    if (req.path.length > 1 && req.path.endsWith('/')) {
      const q = req.originalUrl.slice(req.path.length);
      return res.redirect(301, req.path.replace(/\/+$/, '') + q);
    }
  }
  next();
});

// ── 4. 정적 자원 (gzip + Cache-Control) ──
app.use(express.static(path.join(__dirname, 'public'), {
  etag: true,
  maxAge: '7d',
  setHeaders(res, filePath) {
    if (/\.(css|js)$/.test(filePath)) res.setHeader('Cache-Control', 'public, max-age=604800, stale-while-revalidate=86400');
    if (/\.(png|jpg|svg|ico|webp)$/.test(filePath)) res.setHeader('Cache-Control', 'public, max-age=2592000, immutable');
  }
}));

// ── 5. SSR 헬퍼 ──
const HTML_CACHE = 'public, max-age=300, s-maxage=600, stale-while-revalidate=86400';
function send(res, opts, status) {
  res.status(status || 200);
  res.set('Content-Type', 'text/html; charset=utf-8');
  if (opts.noindex) res.set('X-Robots-Tag', 'noindex, nofollow');
  if (opts.noCache) res.set('Cache-Control', 'no-store');
  else res.set('Cache-Control', HTML_CACHE);
  if (opts.scripts && opts.scripts.length && !opts.simToken) {
    opts.simToken = simGuard.issueSimToken();
  }
  if (!opts.runtimeCfg) {
    opts.runtimeCfg = {
      adsense: process.env.ADSENSE_CLIENT || db.getSiteConfig('adsense_client'),
      gsc: process.env.GOOGLE_SITE_VERIFICATION || db.getSiteConfig('gsc_token'),
      naver: process.env.NAVER_SITE_VERIFICATION || db.getSiteConfig('naver_token')
    };
  }
  res.send(layout.render(opts, content.categories));
}

// 홈
app.get('/', (req, res) => {
  const v = pages.home(content);
  send(res, {
    fullTitle: '부자생각 (BoozaThink) | 사업자 창업 손익 계산기 · 배달 수수료 · 부가세 · 퇴직금 조견표 연구소',
    description: layout.SITE.description,
    path: '/',
    jsonld: v.jsonld,
    body: v.body,
    current: 'home',
    scripts: ['/js/bt-client.js?v=' + layout.ASSET_V, '/js/home-instant-calc.js?v=' + layout.ASSET_V, '/js/mini-calc.js?v=' + layout.ASSET_V]
  });
});

// 개인사업자 계약 전 ~ 첫 1년 할 일 순서표
app.get('/checkup', (req, res) => {
  const v = checkupViews.checkupView(req.query);
  const is2027 = facts.currentYearMode() >= 2027;
  send(res, {
    title: '내 매장 숨은 지원금 · 세금공제 · 퇴직금 누수 30초 통합 자가진단',
    description: is2027
      ? '업종·연매출·대출·직원 수 6가지만 고르면 영세 배달·택배비 30만원, 부가세 카드 1.3%(1,000만 한도)·식자재 9/109 공제, 4.5% 대환 이자절감, 노란우산 절세액과 2027 알바 퇴직적립금을 한 번에 진단합니다.'
      : '업종·연매출·대출·직원 수 6가지만 고르면 연말 마감 바우처 25만원·배달비 30만원, 부가세 카드 1.3%·식자재 9/109 공제, 4.5% 대환 이자절감, 노란우산 절세액과 2027 알바 퇴직적립금을 한 번에 진단합니다.',
    path: '/checkup',
    jsonld: v.jsonld,
    body: v.body,
    current: 'checkup',
    noCache: Object.keys(req.query).length > 0
  });
});

app.get('/start-guide', (req, res) => {
  const v = startGuideViews.startGuideView(req.query);
  send(res, {
    title: '계약 전부터 첫 세금 신고까지 — 개인사업자 1년 할 일 순서표 (사업자등록·통장·카드·부가세·종소세)',
    description: '상가 계약 전 정화조·전기 확인과 방어 문구부터 일반과세 사업자등록, 사업자 통장·카드 홈택스 등록, 한전 부가세 전환, 조기환급, 원천세, 부가세, 노란우산, 5월 종소세까지 1년의 전 과정을 쉬운 그림과 순서표로 안내합니다.',
    path: '/start-guide',
    jsonld: v.jsonld,
    body: v.body,
    current: 'start-guide',
    noCache: Object.keys(req.query).length > 0
  });
});

// 필요한 계산기 신청 · 우선 제작 투표
app.get('/requests', asyncRoute(async (req, res) => {
  const items = await db.getPublicToolRequests();
  const v = requestsViews.requestsView(items);
  send(res, {
    title: '필요한 계산기 신청 · 우선 제작 투표 — 사장님의 고민을 계산기로 만들어 드립니다',
    description: '프랜차이즈 vs 개인창업 비교, 퇴직금 적립, 공동창업 지분 설계, 법인 전환 등 다음으로 가장 필요한 계산기에 투표하거나 원하는 새 계산기와 세부 업종을 직접 신청하세요.',
    path: '/requests',
    jsonld: v.jsonld,
    body: v.body,
    current: 'requests',
    noCache: true
  });
}));

// 업종별 평균 비용 · 세율 · 금리 공개 기준표
app.get('/datasets', asyncRoute(async (req, res) => {
  const liveIdx = await datasetsViews.buildLiveBenchmarkDataset(db);
  const v = datasetsViews.datasetsView(liveIdx);
  send(res, {
    title: '업종별 평균 비용 · 법정 세율 · 금리 요약 기준표 — 시뮬레이터 공식 근거 모음',
    description: '대한민국 30대 창업 업종 평균 초기비용·원가율·계절 편차, 소상공인 세법·4대보험·상가 환산보증금·정책자금 금리 공식 고시 기준을 한눈에 열람할 수 있습니다.',
    path: '/datasets',
    jsonld: v.jsonld,
    body: v.body,
    current: 'datasets'
  });
}));

// 사업자 대출 · 정책자금 전략 라운지
app.get('/funding', (req, res) => {
  const v = fundingViews.fundingView(req.query);
  send(res, {
    title: '사업자 대출 · 정책자금 전략 라운지 — 금융권 평균 금리 비교 & 최저금리 한도 진단',
    description: '정책자금·지역신보 이차보전·4.5% 대환·제1금융권 담보/신용·증권사 담보대출·인터넷은행 평균 금리를 비교하고, 내 사업장 조건의 대출 가능 한도와 가장 이자가 싼 조달 순서를 진단합니다.',
    path: '/funding',
    jsonld: v.jsonld,
    body: v.body,
    bodyClass: 'page-calc',
    current: 'funding',
    noCache: Object.keys(req.query).length > 0,
    scripts: ['/js/bt-client.js?v=' + layout.ASSET_V, '/js/mini-calc.js?v=' + layout.ASSET_V, '/js/calc-core.js?v=' + layout.ASSET_V, '/js/calc-loan-diagnose.js?v=' + layout.ASSET_V]
  });
});

// 사업자 정책 · 대출금리 변화 레이더 (과거 기준 vs 현재 기준 직관 비교)
app.get('/policy-radar', (req, res) => {
  const v = policyRadarViews.policyRadarView(req.query);
  send(res, {
    title: '사업자 정책 · 대출금리 변화 레이더 — 과거 기준 vs 현재 기준 직관 비교 & 내 매장 손익 영향 계산',
    description: '한국은행 기준금리(3.25%), 지역신보 전환보증·폐업 15년 분할상환 특례, 영세 배달·택배비 30만원 지원, 노란우산 한도 600만원 상향, 2027 최저시급·4대보험 변화를 과거 기준과 현재 기준으로 대조하고 내 매장 조건의 원 단위 영향을 즉시 계산합니다.',
    path: '/policy-radar',
    jsonld: v.jsonld,
    body: v.body,
    current: 'policy-radar',
    noCache: Object.keys(req.query).length > 0
  });
});

// 사업자 12개월 세무·노무·정책자금 생존 캘린더
app.get('/calendar', (req, res) => {
  const v = calendarViews.calendarView();
  send(res, {
    title: '사업자 12개월 세무 · 노무 · 정책자금 생존 캘린더 — 월별 신고 기한 & 공고 오픈 일정',
    description: '1월·7월 부가가치세, 2월 면세 현황신고, 3월 스마트상점 보조금, 5월 종합소득세, 8월 최저임금 고시, 11월 중간예납, 12월 노란우산 절세 마감까지 1년 12개월 사업자 필수 데드라인 캘린더.',
    path: '/calendar',
    jsonld: v.jsonld,
    body: v.body,
    current: 'calendar'
  });
});

// 상권 · 입지 · 경쟁가게 분석
app.get('/commercial-area', (req, res) => {
  const v = commercialViews.commercialView(req.query);
  send(res, {
    title: '우리 동네 상권 · 입지 · 경쟁가게 분석 — 손님 연령대 & 주변 경쟁점 확인',
    description: '들어가려는 상권 유형과 업종·반경을 선택하면 주요 소비 연령대 분포, 손님 몰리는 시간대, 주변 동종 경쟁가게 수와 살아남는 운영 방법을 알려드립니다.',
    path: '/commercial-area',
    jsonld: v.jsonld,
    body: v.body,
    current: 'commercial',
    noCache: Object.keys(req.query).length > 0
  });
});

// 계산기 목록
app.get('/calculators', (req, res) => {
  const v = calcViews.index(content);
  send(res, {
    title: `창업 풀코스 설계 & ${layout.CALCULATORS.length}대 상황별 손익·세무·노무·정책자금 계산기`,
    description: '업종별 12개월 계절 손익 창업 풀코스 설계부터 프랜차이즈 vs 개인창업 3년 비교, 직원·알바 퇴직금·연차 적립, 적자 매장 양도 vs 안전폐업, 배달앱 순수익, 셀러 ROAS, 부가세·종소세, 정책자금 매칭 계산기.',
    path: '/calculators',
    jsonld: v.jsonld,
    body: v.body
  });
});

const CALC_ROUTES = {
  'startup-master': { view: startupView.startupMasterView, current: 'startup-master', title: '창업 풀코스 A-to-Z 시뮬레이터 — 30대 업종 초기자금 · 12개월 계절 손익 · 대출원리금 통합 설계', desc: '30대 창업 업종별 보증금·인테리어·권리금·스마트상점 국비보조, 계절별 12개월 매출 변동, 부가세·종합소득세, 정책자금 대출 원리금까지 1년 실수익을 빈틈없이 계산합니다.' },
  'delivery-margin': { view: calcViews.delivery, title: '배달앱 진짜 순수익 계산기 — 배민·쿠팡이츠·요기요 수수료 & 목표 마진 메뉴가 역산', desc: '업종별 표준 원가율 비교와 함께 배민 상생요금제·쿠팡이츠·요기요 수수료, 배달비, 결제수수료, 부가세를 뺀 1주문 순수익과 목표 마진 메뉴 가격을 즉시 계산합니다.' },
  'seller-roas': { view: calcViews.seller, title: '셀러 마진 & 손익분기 ROAS 계산기 — 스마트스토어·쿠팡 로켓그로스·윙', desc: '위안화·달러 환율 연동 사입원가, 스마트스토어·쿠팡 수수료, 반품 손실을 반영해 광고 전 순마진, 손익분기 ROAS, 최대 CPA, 손익분기 CPC를 판독합니다.' },
  'policy-funds': { view: calcViews.policy, title: '소상공인 정책자금 매칭기 — 4.5% 대환대출 · 스마트상점 보조금 계산', desc: '업종·업력·매출·고금리 대출로 소진공·중진공·지역신보·희망리턴패키지 지원사업을 매칭하고 4.5% 대환 이자 절감액과 스마트상점 자부담을 계산합니다.' },
  'labor-automation': { view: calcViews.labor, title: '최저시급 주휴수당 15시간 절벽 vs 테이블오더 무인화 원금회수 계산기', desc: '최신 최저임금 및 4대보험 확정 고시 기준 주 14.5시간 vs 15시간 인건비 절벽과 무인기기 도입 시 원금회수 개월 수를 비교합니다.' },
  'vat-income-tax': { view: calcViews.vatIncome, title: '개인사업자 부가세(간이·일반) & 종합소득세·노란우산 실수령 계산기', desc: '간이·일반과세 부가가치세 비교(4,800만 면제·1억400만 기준·카드 1.3% 공제)부터 종합소득세 8단계 누진세율, 노란우산 절세액, 세후 월 실수령액까지 통합 계산합니다.' },
  'store-rent-breakeven': { view: calcViews.storeLease, title: '상가 월세·환산보증금 5% 상한 판독 & 매장 손익분기점·권리금 회수 계산기', desc: '상가건물 임대차보호법 지역별 환산보증금(서울 9억·과밀 6.9억 등) 5% 상한 보호 여부와 일 손익분기 매출(BEP), 권리금·인테리어 원금회수 기간을 계산합니다.' },
  'franchise-vs-independent': { view: calcViews.franchiseVsInd, title: '프랜차이즈 가맹점 vs 개인 독립매장 3년 실제 남는 돈 비교기', desc: '가맹비·교육비·본사 지정 인테리어 단가와 본사 물류 차액가맹금·로열티를 모두 반영해 3년(36개월) 창업비 회수 후 통장에 남는 순현금과 손익분기 매출을 비교합니다.' },
  'store-exit-turnaround': { view: calcViews.storeExit, title: '적자·만기 매장 버티기 vs 권리금 양도 vs 희망리턴·15년 분할 안전폐업 비교기', desc: '권리금 기타소득세(8.8%)·양도 대기 적자와 희망리턴 철거비 600만원·지역신보 15년 분할상환 특례 중 현금이 가장 많이 남는 퇴로와 손익분기 권리금을 계산합니다.' },
  'severance-annual-leave': { view: calcViews.severance, title: '직원·알바 퇴직금(통상임금 하한 보호) & 5인 미만·이상 연차수당 월별 적립 계산기', desc: '주 15시간·1년 이상 근무 퇴직금의 통상임금 역전 함정과 상시 5인 미만 사업장 연차수당 면제, 대법원 365일 퇴사 11일 판례를 반영해 매달 떼어둘 퇴직적립액을 정밀 계산합니다.' }
};
app.get('/calculators/:slug', (req, res, next) => {
  const r = CALC_ROUTES[req.params.slug];
  if (!r) return next();
  const v = r.view(req.query, content);
  send(res, {
    title: r.title, description: r.desc, path: '/calculators/' + req.params.slug, jsonld: v.jsonld, body: v.body, bodyClass: 'page-calc',
    current: r.current || 'calc',
    noCache: Object.keys(req.query).length > 0,
    scripts: ['/js/bt-client.js?v=' + layout.ASSET_V, '/js/calc-core.js?v=' + layout.ASSET_V, '/js/calc-' + req.params.slug + '.js?v=' + layout.ASSET_V]
  });
});

// 카테고리
app.get('/category/:slug', (req, res, next) => {
  const cat = content.categoryBySlug[req.params.slug];
  if (!cat) return next();
  const v = pages.category(cat, content);
  send(res, { title: `${cat.name} — 실전 바이블 ${(content.byCategory[cat.slug] || []).length}편`, description: cat.description, path: '/category/' + cat.slug, jsonld: v.jsonld, body: v.body, current: 'cat:' + cat.slug });
});

// 바이블
app.get('/bible', (req, res) => {
  const v = pages.bibleIndex(content);
  send(res, { title: '사장님·셀러 실전 손익 바이블 전체 목록', description: '배달·외식 손익, 스마트스토어·쿠팡 셀러 마진, 소상공인 정책자금, 인건비·세무 실전 바이블을 원 단위 계산 예시와 사례로 정리했습니다.', path: '/bible', jsonld: v.jsonld, body: v.body });
});
app.get('/bible/:slug', (req, res, next) => {
  const a = content.bySlug[req.params.slug];
  if (!a) return next();
  const v = pages.article(a, content);
  send(res, {
    title: a.title, description: a.description, path: '/bible/' + a.slug, type: 'article', jsonld: v.jsonld, body: v.body, keywords: a.keywords,
    published: a.publishedAt, modified: a.updatedAt, current: 'cat:' + a.category, bodyClass: 'page-article',
    scripts: ['/js/bt-client.js?v=' + layout.ASSET_V, '/js/mini-calc.js?v=' + layout.ASSET_V]
  });
});
app.get('/article/:slug', (req, res) => res.redirect(301, '/bible/' + encodeURIComponent(req.params.slug)));
app.get('/articles', (req, res) => res.redirect(301, '/bible'));
app.get('/articles/:slug', (req, res) => res.redirect(301, '/bible/' + encodeURIComponent(req.params.slug)));

// 대한민국 사업자 공식 수치 & 원 단위 계산 공식 팩트북 (AI·검색 표준 인용본)
app.get('/facts', (req, res) => {
  const v = factsPageViews.factsPageView();
  send(res, {
    title: '대한민국 사업자 · 창업 핵심 수치 & 원 단위 계산 공식 팩트북 (2026–2027)',
    description: '2027 확정 최저시급(10,700원)·주휴수당·4대보험 실질 시급(14,271원), 희망리턴 철거비 600만원·지역신보 폐업 15년 분할상환, 권리금 기타소득세 8.8%, 간이과세 1억 400만원, 노란우산 600만원, 손익분기 ROAS 표준 공식 레퍼런스.',
    path: '/facts',
    jsonld: v.jsonld,
    body: v.body,
    current: 'facts'
  });
});

// 검색 직답형 실수령 · 세금 · 수수료 숫자 조견표 허브 (/tables & /tables/:slug)
app.get('/tables', (req, res) => {
  const v = tablesViews.tablesIndexView();
  send(res, {
    title: '사업자 실수령 · 세금 · 인건비 · 배달수수료 빠른 숫자 조견표 모음',
    description: '2027 시급 10,700원 알바 근무시간별 월급·주휴·퇴직금 조견표, 배민·쿠팡이츠 메뉴 가격별 순수익 조견표, 연매출별 부가세·종소세 실수령액 조견표, 상가 권리금 8.8% 세금 실입금액 조견표.',
    path: '/tables',
    jsonld: v.jsonld,
    body: v.body,
    current: 'tables'
  });
});
app.get('/tables/:slug', (req, res, next) => {
  const v = tablesViews.tableDetailView(req.params.slug);
  if (!v) return next();
  send(res, {
    title: v.meta.title,
    description: v.meta.description,
    keywords: v.meta.keywords,
    path: '/tables/' + v.meta.slug,
    jsonld: v.jsonld,
    body: v.body,
    current: 'tables'
  });
});

// 공식 B2B 제휴 · 스폰서십 · 시뮬레이터 위젯 미디어킷
app.get('/partners', (req, res) => {
  const v = partnersViews.partnersView(content);
  send(res, {
    title: '공식 제휴 · 스폰서십 · 시뮬레이터 위젯 안내 — B2B 파트너 미디어킷',
    description: '대한민국 예비창업자·자영업 사장님·이커머스 셀러 의사결정 플랫폼 부자생각(BoozaThink)의 공식 실행 파트너(CPA·스폰서십·위젯 라이선스) 입점 기준 및 제안 접수 안내입니다.',
    path: '/partners',
    jsonld: v.jsonld,
    body: v.body,
    current: 'partners'
  });
});

// 법적 페이지
const LEGAL = {
  about: [pages.about, 'BoozaThink 연구소 소개 · 편집 원칙 · 공공데이터 출처', 'BoozaThink 손익 연구소의 미션, 편집 원칙, 공식 공공데이터 참조 출처와 수식 검증 방식을 소개합니다.'],
  'privacy-policy': [pages.privacy, '개인정보처리방침', 'BoozaThink 개인정보처리방침: 시뮬레이터 입력값 비저장 원칙, 익명 방문·벤치마크 통계, GA4 및 Google AdSense 쿠키 안내, 이용자 권리.'],
  'terms-of-service': [pages.terms, '이용약관 · 시뮬레이션 면책조항', 'BoozaThink 이용약관: 세무·노무·임대차·대출 시뮬레이션 결과의 성격과 법적 면책조항, 지식재산권 정책.'],
  contact: [pages.contact, '제휴 및 오류 제보', 'BoozaThink 제휴 문의 및 수수료율·세법·계산식·정책자금 공고 업데이트 온라인 제보 창구입니다.']
};
Object.entries(LEGAL).forEach(([slug, [fn, title, desc]]) => {
  app.get('/' + slug, (req, res) => {
    const v = fn(content);
    send(res, { title, description: desc, path: '/' + slug, jsonld: v.jsonld, body: v.body });
  });
});

// SEO / GEO / AdSense ads.txt
app.get('/sitemap.xml', (req, res) => { res.type('application/xml').set('Cache-Control', 'public, max-age=3600').send(seo.sitemap(content)); });
app.get('/rss.xml', (req, res) => { res.type('application/rss+xml; charset=utf-8').set('Cache-Control', 'public, max-age=3600').send(seo.rss(content)); });
app.get('/robots.txt', (req, res) => { res.type('text/plain').set('Cache-Control', 'public, max-age=3600').send(seo.robots()); });
app.get('/llms.txt', (req, res) => { res.type('text/markdown; charset=utf-8').set('Cache-Control', 'public, max-age=3600').send(seo.llms(content)); });
app.get('/llms-full.txt', (req, res) => { res.type('text/markdown; charset=utf-8').set('Cache-Control', 'public, max-age=3600').send(seo.llmsFull(content)); });
app.get('/' + INDEXNOW_KEY + '.txt', (req, res) => {
  res.type('text/plain; charset=utf-8').set('Cache-Control', 'public, max-age=86400').send(INDEXNOW_KEY);
});

// ── Admin (Site-Kit 상황판 · 검색엔진 완전 비노출) ──
function makeAdminToken() {
  return crypto.createHmac('sha256', COOKIE_SECRET).update('bt-admin:' + ADMIN_PASSCODE).digest('hex');
}
function makeOwnerDeviceSig() {
  return crypto.createHmac('sha256', COOKIE_SECRET).update('bt-owner-device:' + ADMIN_PASSCODE).digest('hex').slice(0, 24);
}
function parseCookies(header) {
  const out = {};
  String(header || '').split(';').forEach((part) => {
    const idx = part.indexOf('=');
    if (idx > 0) out[part.slice(0, idx).trim()] = decodeURIComponent(part.slice(idx + 1).trim());
  });
  return out;
}
function isAdminAuthed(req) {
  const cookies = parseCookies(req.headers.cookie);
  const tok = cookies.bt_admin || '';
  const expected = makeAdminToken();
  if (tok.length !== expected.length) return false;
  try { return crypto.timingSafeEqual(Buffer.from(tok), Buffer.from(expected)); } catch (e) { return false; }
}
function isOwnerDevice(req) {
  const cookies = parseCookies(req.headers.cookie);
  const sig = cookies.bt_owner || '';
  const expected = makeOwnerDeviceSig();
  if (sig.length !== expected.length) return false;
  try { return crypto.timingSafeEqual(Buffer.from(sig), Buffer.from(expected)); } catch (e) { return false; }
}
function buildOwnerCookies(req, enable) {
  const secureFlag = req.secure || process.env.NODE_ENV === 'production' ? '; Secure' : '';
  if (!enable) {
    return [
      `bt_owner=off; Path=/; HttpOnly; SameSite=Lax; Max-Age=31536000${secureFlag}`,
      `bt_owner_ui=0; Path=/; SameSite=Lax; Max-Age=0${secureFlag}`
    ];
  }
  return [
    `bt_owner=${makeOwnerDeviceSig()}; Path=/; HttpOnly; SameSite=Lax; Max-Age=31536000${secureFlag}`,
    `bt_owner_ui=1; Path=/; SameSite=Lax; Max-Age=31536000${secureFlag}`
  ];
}

const loginAttempts = new Map();
function isLoginBlocked(ip) {
  const now = Date.now();
  const rec = loginAttempts.get(ip) || { n: 0, t: now };
  if (now - rec.t > 600000) { rec.n = 0; rec.t = now; }
  rec.n++;
  loginAttempts.set(ip, rec);
  if (loginAttempts.size > 2000) loginAttempts.clear();
  return rec.n > 8;
}

app.get('/admin', asyncRoute(async (req, res) => {
  if (!isAdminAuthed(req)) {
    return send(res, { title: '관리자 로그인', path: '/admin', body: adminViews.loginView(req.query.err ? '패스코드가 올바르지 않습니다.' : ''), noindex: true, noCache: true, skipAnalytics: true });
  }
  const cookies = parseCookies(req.headers.cookie);
  let ownerExcluded = isOwnerDevice(req);
  if (!ownerExcluded && cookies.bt_owner !== 'off') {
    res.setHeader('Set-Cookie', buildOwnerCookies(req, true));
    ownerExcluded = true;
  }
  const summary = await db.getAnalyticsSummary(req.query.days);
  const activeAds = layout.normalizeAdSenseClient(process.env.ADSENSE_CLIENT || db.getSiteConfig('adsense_client') || layout.DEFAULT_ADSENSE_CLIENT);
  const gscTok = layout.extractMetaToken(process.env.GOOGLE_SITE_VERIFICATION || db.getSiteConfig('gsc_token'));
  const gscHtmlVerified = require('fs').existsSync(path.join(__dirname, 'public', 'googlec2b1f8b925e5121c.html'));
  const navTok = layout.extractMetaToken(process.env.NAVER_SITE_VERIFICATION || db.getSiteConfig('naver_token') || layout.DEFAULT_NAVER_VERIFICATION);
  const envStatus = {
    ga4: Boolean(process.env.GA_MEASUREMENT_ID),
    ga4Id: process.env.GA_MEASUREMENT_ID || '',
    gsc: Boolean(gscTok || gscHtmlVerified),
    gscToken: gscTok,
    gscHtmlVerified,
    naver: Boolean(navTok),
    naverToken: navTok,
    clarity: Boolean(process.env.CLARITY_PROJECT_ID),
    adsense: Boolean(activeAds),
    adsenseId: activeAds ? activeAds.caPub : '',
    monetizeCfg: parseMonetizeConfig(db.getSiteConfig('monetize_cfg')),
    ownerExcluded,
    phoneEnrollUrl: `${layout.SITE.url}/admin/exclude-device?k=${makeOwnerDeviceSig()}`,
    notice: req.query.msg || ''
  };
  send(res, { title: 'Site Kit 상황판', path: '/admin', body: adminViews.dashboardView(summary, content, envStatus), noindex: true, noCache: true, skipAnalytics: true });
}));

app.get('/admin/exclude-device', (req, res) => {
  res.set('X-Robots-Tag', 'noindex, nofollow');
  const k = String(req.query.k || '');
  const expected = makeOwnerDeviceSig();
  const valid = k.length === expected.length && crypto.timingSafeEqual(Buffer.from(k), Buffer.from(expected));
  if (!valid) return res.status(403).type('text/plain; charset=utf-8').send('유효하지 않은 기기 등록 링크입니다.');
  res.setHeader('Set-Cookie', buildOwnerCookies(req, true));
  send(res, {
    title: '사장님 기기 통계 제외 완료',
    path: '/admin/exclude-device',
    body: adminViews.deviceEnrolledView(),
    noindex: true,
    noCache: true,
    skipAnalytics: true
  });
});

app.post('/admin/toggle-owner-exclude', express.urlencoded({ extended: false, limit: '2kb' }), (req, res) => {
  if (!isAdminAuthed(req)) return res.redirect(303, '/admin');
  const enable = String((req.body && req.body.enable) || '') === '1';
  res.setHeader('Set-Cookie', buildOwnerCookies(req, enable));
  res.redirect(303, '/admin?msg=' + (enable ? 'excluded_on' : 'excluded_off'));
});

app.post('/admin/reset-traffic', express.urlencoded({ extended: false, limit: '2kb' }), asyncRoute(async (req, res) => {
  if (!isAdminAuthed(req)) return res.redirect(303, '/admin');
  await db.resetTrafficLogs();
  res.redirect(303, '/admin?msg=traffic_reset');
}));

app.post('/admin/save-adsense', express.urlencoded({ extended: false, limit: '4kb' }), asyncRoute(async (req, res) => {
  if (!isAdminAuthed(req)) return res.redirect(303, '/admin');
  const rawAds = String((req.body && req.body.adsense_client) || '').trim();
  const rawGsc = String((req.body && req.body.gsc_token) || '').trim();
  const rawNav = String((req.body && req.body.naver_token) || '').trim();

  if (req.body && Object.prototype.hasOwnProperty.call(req.body, 'gsc_token')) {
    await db.setSiteConfig('gsc_token', layout.extractMetaToken(rawGsc));
  }
  if (req.body && Object.prototype.hasOwnProperty.call(req.body, 'naver_token')) {
    await db.setSiteConfig('naver_token', layout.extractMetaToken(rawNav));
  }
  if (req.body && Object.prototype.hasOwnProperty.call(req.body, 'adsense_client')) {
    if (!rawAds) {
      await db.setSiteConfig('adsense_client', '');
    } else {
      const parsed = layout.normalizeAdSenseClient(rawAds);
      if (!parsed) return res.redirect(303, '/admin?msg=adsense_invalid');
      await db.setSiteConfig('adsense_client', parsed.caPub);
    }
  }
  res.redirect(303, '/admin?msg=adsense_saved');
}));

app.post('/admin/save-monetize', express.urlencoded({ extended: false, limit: '16kb' }), asyncRoute(async (req, res) => {
  if (!isAdminAuthed(req)) return res.redirect(303, '/admin');
  const b = req.body || {};
  const rawTracks = {};
  MONETIZE_TRACKS.forEach((t) => {
    rawTracks[t.id] = {
      enabled: b['trk_on_' + t.id] === '1',
      url: String(b['trk_url_' + t.id] || '').trim(),
      btnLabel: String(b['trk_lbl_' + t.id] || '').trim()
    };
  });
  const parsed = parseMonetizeConfig({
    mode: String(b.monetize_mode || 'safe_off'),
    adSlotCalc: String(b.ad_slot_calc || ''),
    adSlotArticle: String(b.ad_slot_article || ''),
    tracks: rawTracks
  });
  await db.setSiteConfig('monetize_cfg', JSON.stringify(parsed));
  res.redirect(303, '/admin?msg=monetize_saved#monetize-tower');
}));

app.post('/admin/ping-indexnow', express.urlencoded({ extended: false, limit: '2kb' }), asyncRoute(async (req, res) => {
  if (!isAdminAuthed(req)) return res.redirect(303, '/admin');
  const urlList = seo.allPaths(content).filter((u) => !u.path.endsWith('.txt')).map((u) => layout.abs(u.path));
  urlList.push(layout.abs('/llms.txt'), layout.abs('/llms-full.txt'));
  try {
    const r = await fetch('https://api.indexnow.org/IndexNow', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json; charset=utf-8' },
      body: JSON.stringify({
        host: 'boozathink.com',
        key: INDEXNOW_KEY,
        keyLocation: `https://boozathink.com/${INDEXNOW_KEY}.txt`,
        urlList
      })
    });
    const ok = r.status === 200 || r.status === 202;
    return res.redirect(303, '/admin?msg=' + (ok ? 'indexnow_ok' : 'indexnow_err'));
  } catch (_) {
    return res.redirect(303, '/admin?msg=indexnow_err');
  }
}));

app.post('/admin/login', express.urlencoded({ extended: false, limit: '4kb' }), (req, res) => {
  res.set('X-Robots-Tag', 'noindex, nofollow');
  if (isLoginBlocked(req.ip)) return res.status(429).type('text/plain').send('로그인 시도가 너무 많습니다. 10분 후 다시 시도해 주세요.');
  const input = String((req.body && req.body.passcode) || '');
  const a = Buffer.from(input);
  const b = Buffer.from(ADMIN_PASSCODE);
  const ok = a.length === b.length && crypto.timingSafeEqual(a, b);
  if (!ok) return res.redirect(303, '/admin?err=1');
  const secureFlag = req.secure || process.env.NODE_ENV === 'production' ? '; Secure' : '';
  res.setHeader('Set-Cookie', [
    `bt_admin=${makeAdminToken()}; Path=/admin; HttpOnly; SameSite=Strict; Max-Age=604800${secureFlag}`,
    ...buildOwnerCookies(req, true)
  ]);
  res.redirect(303, '/admin');
});

app.post('/admin/logout', (req, res) => {
  res.setHeader('Set-Cookie', 'bt_admin=; Path=/admin; HttpOnly; SameSite=Strict; Max-Age=0');
  res.redirect(303, '/admin');
});

// ── API (JSON 응답 검색색인 제외 헤더 부여 · Googlebot JS 렌더링은 허용) ──
app.use('/api', (req, res, next) => {
  res.set('X-Robots-Tag', 'noindex, nofollow');
  next();
});
app.use('/api', express.json({ limit: '12kb', type: ['application/json', 'text/plain'] }));

app.get('/api/version', (req, res) => {
  res.set('Cache-Control', 'no-store').json({
    app: 'BoozaThink 3.5',
    version: '3.5.0',
    simulators: layout.CALCULATORS.length,
    lookupTables: tablesViews.LOOKUP_TABLES.length,
    articles: content.articles.length,
    branch: process.env.RENDER_GIT_BRANCH || 'main',
    commitSha: process.env.RENDER_GIT_COMMIT || 'local',
    startedAt: STARTED_AT
  });
});

let cachedSearchIndex = null;
let cachedSearchDay = '';
function buildSearchIndex() {
  const todayKst = new Date(Date.now() + 9 * 3600 * 1000).toISOString().slice(0, 10);
  if (cachedSearchIndex && cachedSearchDay === todayKst) return cachedSearchIndex;
  const items = [];
  layout.CALCULATORS.forEach((c) => {
    items.push({
      kind: '정밀 시뮬레이터',
      badge: '계산기',
      title: c.name,
      sub: c.desc,
      href: '/calculators/' + c.slug,
      kw: [c.short, c.slug, '계산기 시뮬레이터'].join(' ')
    });
  });
  [
    { badge: '30초 검진', title: '내 매장 숨은 지원금 · 세금공제 · 노무 누수 30초 통합 자가진단', sub: '영세 배달·택배 지원 30만·카드공제 1,000만·4.5% 대환·노란우산·퇴직적립 한 번에 합산 판독', href: '/checkup', kw: '지원금 진단 검진 바우처 환급금 놓친돈 통합진단' },
    { badge: '정책·금리', title: '사업자 정책 · 대출금리 변화 레이더 (과거 기준 vs 현재 기준)', sub: '기준금리 3.25%, 폐업 15년 분할, 배달비 30만원, 노란우산 600만원, 2027 최저시급 비교', href: '/policy-radar', kw: '정책 금리 변화 과거 현재 15년 특례보증 배달비 노란우산 최저임금' },
    { badge: '대출·자금', title: '사업자 대출 · 정책자금 전략 라운지 (최저금리 한도 진단)', sub: '정책자금·지역신보 이차보전·4.5% 대환·1금융 담보/신용 금리 사다리 진단', href: '/funding', kw: '대출 한도 금리 정책자금 소진공 지역신보 보증서 대환' },
    { badge: '창업 순서', title: '계약 전부터 첫 세금 신고까지 — 개인사업자 1년 할 일 순서표', sub: '상가 계약 방어 문구, 일반과세 환급, 홈택스 카드 등록, 부가세·종소세 32단계', href: '/start-guide', kw: '첫창업 순서 사업자등록 통장 카드 한전 조기환급 원천세' },
    { badge: '상권·지도', title: '우리 동네 상권 · 입지 · 주변 경쟁가게 지도 분석', sub: '반경 내 동종 경쟁점 수, 소비 연령대, 피크 시간대 및 입지 전략', href: '/commercial-area', kw: '상권 입지 지도 경쟁점 유동인구 자리' },
    { badge: '세무 달력', title: '사업자 12개월 세무 · 노무 · 정책자금 생존 달력', sub: '1월·7월 부가세, 3월 스마트상점, 5월 종소세, 12월 노란우산 월별 마감일', href: '/calendar', kw: '달력 캘린더 신고기한 부가세 종소세 마감' },
    { badge: '숫자 조견표', title: '사업자 실수령 · 세금 · 인건비 · 배달수수료 빠른 조견표 허브', sub: '2027 시급 월급·퇴직금 표, 배민 2만원 순수익 표, 연매출 부가세·종소세 표, 권리금 8.8% 표', href: '/tables', kw: '조견표 실수령액표 월급표 세금표 수수료표 권리금표' },
    { badge: '공식 팩트북', title: '대한민국 사업자 · 창업 핵심 수치 & 원 단위 계산 공식 팩트북', sub: '2027 실효 시급 14,271원, 폐업 15년 분할, 권리금 세금 8.8%, 손익분기 ROAS 확정 공식', href: '/facts', kw: '팩트북 공식 수치 14271 8.8% 15년 600만 산식' },
    { badge: '공식 기준표', title: '30대 업종 평균 비용 · 법정 세율 · 4대보험 · 환산보증금 기준표', sub: '시뮬레이터 공식 데이터 근거 및 세율·임대차 상한 요약', href: '/datasets', kw: '기준표 데이터 세율 4대보험 환산보증금 원가율' },
    { badge: 'B2B 제휴', title: '공식 제휴 · 스폰서십 · 시뮬레이터 위젯 도입 안내', sub: '세무·무인기기·철거·물류 실행 파트너 및 B2B 위젯 라이선스 문의', href: '/partners', kw: '제휴 광고 스폰서 입점 파트너 위젯' }
  ].forEach((hub) => items.push({ kind: '핵심 서비스', ...hub }));

  tablesViews.LOOKUP_TABLES.forEach((t) => {
    items.push({
      kind: '빠른 숫자 조견표',
      badge: '조견표',
      title: t.shortTitle,
      sub: t.description,
      href: '/tables/' + t.slug,
      kw: (t.keywords || []).join(' ')
    });
  });

  POLICY_CHANGES.forEach((pc) => {
    items.push({
      kind: '정책·금리 변화',
      badge: pc.deltaBadge || pc.categoryLabel,
      title: pc.title,
      sub: pc.impactHeadline,
      href: '/policy-radar#' + pc.id,
      kw: [pc.categoryLabel, pc.pastRule, pc.currentRule].join(' ')
    });
  });

  content.articles.forEach((a) => {
    const cat = content.categoryBySlug[a.category];
    items.push({
      kind: '실전 바이블',
      badge: cat ? cat.short : '가이드',
      title: a.title,
      sub: a.description,
      href: '/bible/' + a.slug,
      kw: (a.keywords || []).concat(a.summary || []).join(' ')
    });
  });
  cachedSearchIndex = items;
  cachedSearchDay = todayKst;
  return items;
}

app.get('/api/search-index', (req, res) => {
  res.set('Cache-Control', 'public, max-age=600').json({ ok: true, items: buildSearchIndex() });
});

app.get('/api/fx', (req, res) => { res.set('Cache-Control', 'public, max-age=300').json(fx.publicRates()); });
app.get('/api/rates', (req, res) => { res.set('Cache-Control', 'public, max-age=300').json(rates.getMarketRatesSummary()); });

// ── 서버 전용 블랙박스 계산 API (서명 토큰 + 출처 검증 + 자동화 수집 차단) ──
app.post('/api/sim/eval', (req, res) => {
  res.set('Cache-Control', 'no-store');
  const guard = simGuard.verifySimRequest(req, 180);
  if (!guard.ok) return res.status(guard.status).json({ ok: false, error: guard.error });
  try {
    const body = typeof req.body === 'string' ? JSON.parse(req.body) : (req.body || {});
    const out = simGuard.evaluateSimulatorPayload(body);
    return res.status(out.ok ? 200 : 400).json(out);
  } catch (e) {
    return res.status(400).json({ ok: false, error: 'invalid simulation payload' });
  }
});

app.get('/api/sim/profile/:id', (req, res) => {
  res.set('Cache-Control', 'private, max-age=300');
  const guard = simGuard.verifySimRequest(req, 120);
  if (!guard.ok) return res.status(guard.status).json({ ok: false, error: guard.error });
  const out = simGuard.getSingleStartupProfileDefaults(
    String(req.params.id || '').slice(0, 48),
    String(req.query.region || 'recommend').slice(0, 32),
    String(req.query.intmode || 'turnkey').slice(0, 16)
  );
  return res.json({ ok: true, ...out });
});

// 일괄 원본 데이터 파일 추출 차단 (웹 기준표 /datasets 로 안내)
app.use('/api/datasets', (req, res) => {
  res.set('Cache-Control', 'no-store').status(403).json({
    ok: false,
    error: '원본 데이터 일괄 파일 제공이 종료되었습니다. 웹 기준표(https://boozathink.com/datasets) 및 시뮬레이터를 이용해 주세요.'
  });
});

const hits = new Map();
function rateLimited(key, limitPerMin) {
  const now = Date.now();
  const h = hits.get(key) || { n: 0, t: now };
  if (now - h.t > 60000) { h.n = 0; h.t = now; }
  h.n++;
  hits.set(key, h);
  if (hits.size > 5000) hits.clear();
  return h.n > (limitPerMin || 40);
}

app.post('/api/biz/collect', async (req, res) => {
  res.set('Cache-Control', 'no-store');
  if (isOwnerDevice(req)) return res.status(204).end();
  if (rateLimited('c:' + req.ip, 90)) return res.status(204).end();
  try {
    const body = typeof req.body === 'string' ? JSON.parse(req.body) : (req.body || {});
    await db.collectEvent(body, { ip: req.ip, ua: req.headers['user-agent'] || '' });
  } catch (e) { /* swallow beacon parse errors */ }
  res.status(204).end();
});

app.post('/api/biz/contact', async (req, res) => {
  res.set('Cache-Control', 'no-store');
  if (rateLimited('q:' + req.ip, 5)) return res.status(429).json({ ok: false, error: '요청이 너무 많습니다. 잠시 후 다시 시도해 주세요.' });
  const body = req.body || {};
  if (body.website) return res.json({ ok: true }); // 스팸 봇 허니팟
  try {
    const out = await db.createInquiry(body);
    res.status(out.ok ? 200 : 400).json(out);
  } catch (e) {
    res.status(500).json({ ok: false, error: '접수 처리 중 일시적인 오류가 발생했습니다.' });
  }
});

app.post('/api/biz/tool-vote', async (req, res) => {
  res.set('Cache-Control', 'no-store');
  if (rateLimited('v:' + req.ip, 25)) return res.status(429).json({ ok: false, error: '잠시 후 다시 시도해 주세요.' });
  try {
    const out = await db.voteToolRequest((req.body && req.body.slug) || '', { ip: req.ip, ua: req.headers['user-agent'] || '' });
    res.status(out.ok ? 200 : 400).json(out);
  } catch (e) {
    res.status(500).json({ ok: false, error: '공감 반영 중 일시적인 오류가 발생했습니다.' });
  }
});

app.post('/api/biz/tool-request', async (req, res) => {
  res.set('Cache-Control', 'no-store');
  if (rateLimited('tr:' + req.ip, 5)) return res.status(429).json({ ok: false, error: '요청이 너무 많습니다. 잠시 후 다시 시도해 주세요.' });
  const body = req.body || {};
  if (body.website) return res.json({ ok: true }); // 스팸 봇 허니팟
  try {
    const out = await db.submitToolRequest(body);
    res.status(out.ok ? 200 : 400).json(out);
  } catch (e) {
    res.status(500).json({ ok: false, error: '접수 처리 중 일시적인 오류가 발생했습니다.' });
  }
});

app.post('/api/biz/benchmark', async (req, res) => {
  res.set('Cache-Control', 'no-store');
  if (rateLimited('b:' + req.ip, 35)) return res.status(429).json({ ok: false, error: 'too many requests' });
  try {
    const out = await db.record(req.body || {}, { skipInsert: isOwnerDevice(req) });
    res.status(out.ok ? 200 : 400).json(out);
  } catch (e) {
    res.status(500).json({ ok: false, error: 'benchmark unavailable' });
  }
});
app.get('/api/biz/benchmark', (req, res) => res.status(405).json({ ok: false, error: 'use POST with {calculator, industry, metric}' }));

app.get('/api/biz/db-status', asyncRoute(async (req, res) => {
  res.set('Cache-Control', 'no-store');
  const s = await db.rlsStatus();
  res.json({ ...s, migrated: db.state().migrated, startedAt: STARTED_AT, simulators: layout.CALCULATORS.length, articles: content.articles.length, dataVerifiedAt: facts.VERIFIED_AT });
}));
app.use('/api', (req, res) => res.status(404).json({ ok: false, error: 'not found' }));

// 404
app.use((req, res) => {
  const v = pages.notFound();
  send(res, { title: '페이지를 찾을 수 없습니다', path: req.path, body: v.body, noindex: true, noCache: true, skipAnalytics: true }, 404);
});

// 에러 핸들러
app.use((err, req, res, next) => { // eslint-disable-line no-unused-vars
  console.error('[error]', req.method, req.url, err && err.stack);
  if (res.headersSent) return;
  res.status(500).type('text/plain').send('일시적인 오류가 발생했습니다. 잠시 후 다시 시도해 주세요.');
});

if (require.main === module) {
  app.listen(PORT, '0.0.0.0', () => {
    console.log(`[BoozaThink] listening on 0.0.0.0:${PORT} · simulators=${layout.CALCULATORS.length} · articles=${content.articles.length} · fx=${fx.getRates().mode}`);
    db.init().then((s) => console.log('[db]', JSON.stringify({ enabled: s.enabled, connected: s.connected, migrated: s.migrated, projectRef: s.projectRef, error: s.lastError })));
  });
}

module.exports = app;
