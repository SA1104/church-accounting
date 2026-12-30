'use strict';
/**
 * BoozaThink 6대 시뮬레이터 & 16종 미니 계산기 수학·세법·노무 정밀 검산 테스트 (verify_math.js)
 */
const E = require('../lib/calc-engine.js');

let passed = 0;
let failed = 0;

function approx(actual, expected, tol, label) {
  const ok = Number.isFinite(actual) && Math.abs(actual - expected) <= tol;
  if (ok) {
    passed++;
    console.log(`  [PASS] ${label}: ${actual} ≈ ${expected}`);
  } else {
    failed++;
    console.error(`  [FAIL] ${label}: got ${actual}, expected ${expected} (±${tol})`);
  }
}

function equal(actual, expected, label) {
  if (actual === expected) {
    passed++;
    console.log(`  [PASS] ${label}: ${actual}`);
  } else {
    failed++;
    console.error(`  [FAIL] ${label}: got ${actual}, expected ${expected}`);
  }
}

console.log('=== 1. 배달앱 순수익 & 역산 검산 ===');
// 20,000원, 중개 7.8%(1,560), 결제 3%(600), 배달비 3,400, 원가 7,000, 부가세 20000/11(1,818.18) -> 순수익 5,621.82원
const d1 = E.delivery({ plan: 'baemin-78', price: 20000, cost: 7000, card: 3, vat: 1, promo: 0, target: 25 });
approx(d1.net, 20000 - 1560 - 600 - 3400 - 7000 - 20000 / 11, 0.01, '배민1구간 2만원 메뉴 1주문 순수익');
// 목표 순마진 25% 역산가격을 재대입하면 순마진율 >= 25.0% 이어야 함
const d1Check = E.delivery({ plan: 'baemin-78', price: d1.targetPrice, cost: 7000, card: 3, vat: 1, promo: 0 });
equal(d1Check.margin >= 25.0 && d1Check.margin < 25.6, true, `역산 메뉴가(${d1.targetPrice}원) 재대입 시 순마진율 25% 충족(${d1Check.margin.toFixed(2)}%)`);

console.log('\n=== 2. 셀러 손익분기 ROAS & CPA 검산 ===');
const s1 = E.seller({ cur: 'CNY', unit: 25, ship: 1500, market: 'ss-naver', fee: 6.63, price: 20000, pack: 3000, ret: 0, cpc: 200, cvr: 2.5 }, { CNY: 200, USD: 1400 });
// 원가 25*200=5,000 + 물류 1,500 = 6,500, 수수료 20000*0.0663=1,326, 배송 3,000 -> 잔여 9,174 -> 부가세 9174/11=834 -> 순마진 8,340원
approx(s1.preAd, 8340, 0.5, '중국 25위안 사입 2만원 판매 광고전 순마진');
approx(s1.beRoas, (20000 / 8340) * 100, 0.1, '손익분기 ROAS = 판매가 / 순마진 * 100');
approx(s1.beCpc, 8340 * 0.025, 0.1, '손익분기 CPC = 최대CPA * 전환율');

console.log('\n=== 3. 정책자금 4.5% 대환 & 스마트상점 보조금 검산 ===');
const p1 = E.policy({ ind: 'food', age: 'lt3', emp: 'lt5', hiloan: 6000, hirate: 9.5, kiosk: 1, devcost: 800, srate: 70 });
equal(p1.refinance.amount, 5000, '대환대출 기업당 최대 5,000만원 한도 캡 작동');
approx(p1.refinance.annual, 50000000 * (9.5 - 4.5) / 100, 1, '연 9.5% -> 4.5% 첫해 이자절감액 250만원');
equal(p1.smart.subsidy, 500, '스마트상점 800만*70%=560만 -> 국비 500만원 한도 캡 작동');
equal(p1.smart.selfPay, 300, '스마트상점 한도 적용 후 실자부담 300만원');

console.log('\n=== 4. 2026 vs 2027 최저시급·주휴수당·4대보험 절벽 검산 ===');
equal(E.MIN_WAGE_2026, 10320, '2026 최저시급 10,320원');
equal(E.MIN_WAGE_2027, 10700, '2027 확정 최저시급 10,700원 (고용노동부 고시 제2026-60호)');
// 주 15시간 주휴수당 = (15/40)*8*시급 = 3*시급
const w26 = E.weeklyPay(10320, 15);
equal(w26.holiday, 3 * 10320, '2026 주 15시간 주휴수당 30,960원');
const w27 = E.weeklyPay(10700, 15);
equal(w27.holiday, 3 * 10700, '2027 주 15시간 주휴수당 32,100원');
const l26 = E.labor({ year: 2026, wage: 10320, hours: 20, staff: 2, ins: 1, cut: 14.5, devices: 4, mode: 'buy', devcost: 450000 });
const l27 = E.labor({ year: 2027, wage: 10700, hours: 20, staff: 2, ins: 1, cut: 14.5, devices: 4, mode: 'buy', devcost: 450000 });
approx(E.WAGE_YEARS[2026].insTotal, 4.75 + 3.595 + 3.595 * 0.1314 + 1.15 + 0.9, 0.001, '2026 사업주 4대보험 합계 10.867%');
approx(E.WAGE_YEARS[2027].insTotal, 5.00 + 3.595 + 3.595 * 0.1390 + 1.15 + 0.9, 0.001, '2027 사업주 4대보험 합계 11.145%');
equal(l27.before.total > l26.before.total, true, '2027년 전환 시 동일 근무시간 인건비 상승 확인');
approx(l26.hike2027Monthly, (l27.before.total - l26.before.total) * 2, 1, '2026->2027 월 인건비 추가 상승액 일치');

console.log('\n=== 5. 개인사업자 부가세(간이·일반) & 종합소득세·노란우산 검산 ===');
// (a) 연매출 4,500만원 음식점 -> 간이과세 납부면제(4,800만원 미만) 부가세 0원
const tExempt = E.vatIncome({ ind: 'food', regime: 'auto', sales: 4500, buy: 40, labor: 600, cardpct: 90, deps: 1, umb: 0 });
equal(tExempt.vatExempt, true, '연매출 4,500만원 간이과세 부가세 납부면제 판정');
equal(tExempt.actualVatPayable, 0, '납부면제 대상 부가세 0원');

// (b) 연매출 12,000만원 음식점 -> 1억 400만원 이상이므로 간이 신청해도 일반과세 강제 전환
const tGeneral = E.vatIncome({ ind: 'food', regime: 'simplified', sales: 12000, buy: 44, labor: 3000, cardpct: 0, deps: 1, umb: 0 });
equal(tGeneral.effectiveRegime, 'general', '연매출 1.2억 -> 1억 400만원 초과로 일반과세 자동 전환');
equal(tGeneral.forcedGeneral, true, '간이 불가 플래그 작동');
// 매출세액 1.2억/11 - 매입세액 5,280만/11 = 6,720만/11 = 6,109,090.9원
approx(tGeneral.vatGeneral, (120000000 - 52800000) / 11, 1, '일반과세 부가세(무카드공제시) 매출세액-매입세액 정확 일치');

// (c) 종합소득세 8단계 과세표준 구간 검산
approx(E.progressiveTax(14000000).tax, 840000, 1, '과세표준 1,400만원 -> 6% = 84만원');
approx(E.progressiveTax(50000000).tax, 50000000 * 0.15 - 1260000, 1, '과세표준 5,000만원 -> 624만원');
approx(E.progressiveTax(88000000).tax, 88000000 * 0.24 - 5760000, 1, '과세표준 8,800만원 -> 1,536만원');
approx(E.progressiveTax(150000000).tax, 150000000 * 0.35 - 15440000, 1, '과세표준 1.5억원 -> 3,706만원');

// (d) 노란우산공제 한도 및 절세액 검산 (사업소득 3,800만원 이하 -> 한도 600만원)
const tUmb0 = E.vatIncome({ ind: 'retail', regime: 'general', sales: 11000, buy: 50, labor: 1000, cardpct: 0, deps: 1, umb: 0 });
const tUmb50 = E.vatIncome({ ind: 'retail', regime: 'general', sales: 11000, buy: 50, labor: 1000, cardpct: 0, deps: 1, umb: 50 });
// 공급가 1억 - 매입공급가 5,000만 - 인건비 1,000만 = 사업소득 4,000만원 -> 노란우산 한도 600만원!
equal(tUmb50.bizIncome, 40000000, '사업소득금액 4,000만원 정확 계산');
equal(tUmb50.umbCap, 6000000, '사업소득 4,000만원 이하 노란우산 소득공제 한도 600만원');
equal(tUmb50.umbDeduct, 6000000, '월 50만원(연 600만원) 납입 시 600만원 전액 공제');
// 과표 3,850만 -> 3,250만 (15% 구간, 지방세 포함 16.5%): 600만 * 16.5% = 99만원 절세!
approx(tUmb50.umbTaxSaved, 6000000 * 0.165, 1, '노란우산 600만원 공제 시 종소세+지방소득세(16.5%) 99만원 절세 일치');
approx(tUmb0.totalIncomeTax - tUmb50.totalIncomeTax, 990000, 1, '납입 전후 세액 차감 검산 일치');

console.log('\n=== 6. 상가 환산보증금·5% 상한·매장 손익분기점(BEP) 검산 ===');
// 서울 보증금 1억(10,000만) + 월세 700만*100 = 8억(80,000만) <= 9억(90,000만) -> 이하!
const stUnder = E.storeLease({ region: 'seoul', deposit: 10000, rent: 700, maint: 100, labor: 500, ticket: 20000, varpct: 50, days: 25, sunk: 6000, orders: 60 });
equal(stUnder.convertedDeposit, 80000, '환산보증금 = 1억 + 700만×100 = 8억원(80,000만원)');
equal(stUnder.underCap, true, '서울 9억 이하 상가임대차 5% 상한 보호 대상 판정');
equal(stUnder.maxRentNext5Pct, 735, '법정 5% 상한 적용 시 최대 월세 735만원');
// 고정비 = (700+100+500)=1,300만원, 객단가 2만*공헌이익률 50% = 1만원/건 -> 월 BEP 1,300건, 일 BEP 1300/25 = 52건!
equal(stUnder.bepMonthlyOrders, 1300, '월 손익분기 주문수 1,300건');
equal(stUnder.bepDailyOrders, 52, '일 손익분기 주문수 52건');
// 일 60건 * 25일 = 1,500건 -> 월매출 3,000만원, 공헌이익 1,500만 - 고정비 1,300만 = 월순익 200만원 -> 창업비 6,000만 / 200만 = 30개월!
equal(stUnder.expMonthlyProfit, 2000000, '예상 월 영업순이익 200만원');
approx(stUnder.paybackMonths, 30, 0.01, '매몰 창업비 6,000만원 회수기간 30.0개월');

const stOver = E.storeLease({ region: 'metro-overcrowded', deposit: 10000, rent: 600 });
equal(stOver.convertedDeposit, 70000, '환산보증금 7억원');
equal(stOver.underCap, false, '과밀억제·부산 기준(6.9억) 초과 정확 판정');

console.log('\n=== 7. 창업 풀코스 A-to-Z & 12개월 계절 시뮬레이터 검산 ===');
const { STARTUP_PROFILES } = require('../data/startup-profiles');
const sm = E.startupMaster({ profile: 'takeout-coffee', season: 1, kiosk: 1, subsidy: 1, own: 6000, loantype: 'policy', loanrate: 3.5, loanyears: 5 }, STARTUP_PROFILES);
// 보증금 3000 + 인테리어(12*210=2520) + 설비 2800 + 권리금 1500 + 키오스크 자부담(240 - 168 = 72) = 9892만원
equal(sm.kioskSubsidy, 168, '키오스크 240만 × 70% = 168만원 스마트상점 국비 차감');
equal(sm.totalStartup, 3000 + 2520 + 2800 + 1500 + 72, '총 소요 창업자금 9,892만원 합산 일치');
equal(sm.sunkStartup, 2520 + 2800 + 1500 + 72, '보증금 제외 매몰 투자금 6,892만원 일치');
equal(sm.loanNeeded, 9892 - 6000, '자기자본 6,000만원 차감 후 필요 대출액 3,892만원 일치');
equal(sm.months.length, 12, '12개월 계절 시뮬레이션 배열 길이 12');
equal(sm.bestMonth.month === 7 && sm.worstMonth.month === 1, true, '테이크아웃 커피 성수기(7월)·비수기(1월) 계절 피크 판독 일치');
equal(STARTUP_PROFILES.length, 30, '창업 풀코스 30대 세부 업종 프로파일 전수 등록 확인');
const allProfValid = STARTUP_PROFILES.every((prof) => {
  const res = E.startupMaster({ profile: prof.id, season: 1 }, STARTUP_PROFILES);
  return Number.isFinite(res.totalStartup) && Number.isFinite(res.annualCashFlow) && res.months.length === 12 && Array.isArray(prof.tips) && prof.tips.length >= 4;
});
equal(allProfValid, true, '30대 전 업종 12개월 현금흐름·세금·원리금 무결성 검산 완료');

console.log('\n=== 8. 사업자 대출 가승인·한도·금리사다리 & 선정산 APR 검산 ===');
const ldBlock = E.loanDiagnose({ arrears: 1, sales: 30000, credit: 'high' });
equal(ldBlock.grade, 'danger', '세금 체납 시 즉시 보류 판정');
equal(ldBlock.netAdditionalLimit, 0, '세금 체납 시 추가 한도 0원');
const ldOk = E.loanDiagnose({ purpose: 'expand', sales: 20000, credit: 'high', collateral: 'realestate', colval: 20000, debt: 4000, debtrate: 8.5, arrears: 0, emp: 'lt5' });
equal(ldOk.grade, 'safe', '우량 신용 + 부동산 담보 보유 시 우수 판정');
equal(ldOk.collateralCap, 14000, '부동산 담보 2억 × LTV 70% = 1억 4,000만원 여력 산출');
approx(ldOk.refiAnnualSave, 40000000 * (8.5 - 4.5) / 100, 1, '기존 8.5% 4,000만원 -> 4.5% 대환 시 연 160만원 이자 절감');
const aprMini = E.mini('apr-trap', { amt: 4000, fee: 0.8, days: 20, alt: 3.5 });
equal(aprMini[0][1], '14.6%', '선정산 20일 0.8% 수수료 -> 연환산 실질금리 14.60% 정확 산출');
equal(aprMini[3][1], '4,440,000원', '4,000만원 선정산 대신 3.5% 전환 시 연간 444만원 절감 일치');

console.log('\n=== 9. v2.6 다품목 카테고리·배달상세·지역시세·기대출 정밀진단 검산 ===');
// (a) 다품목 카테고리 등록: 음료 4,500원×100건(원가 20%) + 디저트 5,500원×100건(원가 40%) -> 일 200건, 평균객단가 5,000원, 일매출 100만원, 가중원가율 31.0%
const smMulti = E.startupMaster({
  profile: 'takeout-coffee',
  region: 'seoul-core',
  days: 25,
  menuItems: [
    { cat: '아메리카노·음료', price: 4500, qty: 100, cogs: 20 },
    { cat: '소금빵·디저트', price: 5500, qty: 100, cogs: 40 }
  ],
  delivmode: 'detail',
  dshare: 40,
  pshare: 20,
  dappfee: 7.8,
  cardfee: 1.5,
  drider: 3000,
  dpack: 500,
  dpromo: 500,
  own: 5000,
  hasloan: 1,
  expolicy: 4000,
  exbank: 2000,
  excard: 1500,
  credit: 'mid'
}, STARTUP_PROFILES);
equal(smMulti.dailyOrders, 200, '다품목 카테고리 일일 총 판매수량 200건 합산');
equal(smMulti.ticket, 5000, '다품목 가중평균 결제단가 5,000원 산출');
equal(smMulti.baseMonthlySales, 25000000, '다품목 평상월 매출 2,500만원(100만×25일) 일치');
approx(smMulti.cogsPct, ((450000 * 0.20 + 550000 * 0.40) / 1000000) * 100, 0.01, '다품목 가중원가율 31.0% 정확 산출');
equal(smMulti.deposit, Math.round(3000 * 1.55), '서울 핵심상권 선택 시 보증금 시세 계수(1.55배) 자동 반영');
// 배달 상세: 홀+포장 60%*1.5% + 배달 40%*(7.8%+3.0%) = 0.9% + 4.32% = 5.22%
approx(smMulti.feePct, 5.22, 0.01, '배달 40%·홀포장 60% 가중 결제·중개수수료율 5.22% 산출');
// 월 총주문 5,000건 중 배달 40%(2,000건)*3,000원 = 600만원 라이더 배달비
equal(smMulti.delivBreakdown.monthlyRiderKRW, 6000000, '배달 상세 월간 사장님 부담 라이더 배달비 600만원 산출');
// 기대출(보증서 4,000 + 은행 2,000 + 카드론 1,500) 보유 시 보증한도 소진 & 부족경고 작동
equal(smMulti.loanCheck.availPolicy, 0, '중신용 + 기존 보증서 4,000만·카드론 보유 시 잔여 보증한도 소진 판정');
equal(smMulti.loanCheck.loanShortfall > 0 && smMulti.loanCheck.status === 'danger', true, '기대출 과다 시 창업 부족자금 한도 미달 경고 정확 작동');

const ldDetail = E.loanDiagnose({ purpose: 'expand', sales: 18000, credit: 'mid', hasloan: 1, expolicy: 3000, exbank: 1000, excard: 2000, debtrate: 13.5, arrears: 0, emp: 'lt5' });
equal(ldDetail.grade, 'caution', '카드론·2금융 2,000만원 보유 시 주의 및 선대환 판정');
equal(ldDetail.ladder[0].name.indexOf('카드론') >= 0, true, '금리 사다리 1순위에 카드론·2금융 정리 및 4.5% 대환 자동 배치');

// (b) 위기 방어력(생존 최소 주문수·비상예비금) 및 본인 인건비 착시 판독 검산
equal(sm.resilience.bepDailyOrders > 0 && sm.resilience.bepDailyOrders < sm.dailyOrders, true, `흑자 매장 생존 최소 일주문수(${sm.resilience.bepDailyOrders}건) < 평상 일주문수(${sm.dailyOrders}건) 검증`);
equal(sm.resilience.shockSalesDown20KRW < sm.avgMonthlyCashFlow, true, '매출 -20% 충격 시 월 실수령 현금흐름 하락 검증');
equal(sm.resilience.minEmergencyReserveManwon >= 1000, true, `오프라인 매장 최소 비상 예비자금(${sm.resilience.minEmergencyReserveManwon}만원) 산출 검증`);
const smIllusion = E.startupMaster({ profile: 'takeout-coffee', orders: 95, own: 6000 }, STARTUP_PROFILES);
equal(['illusion', 'deficit'].includes(smIllusion.resilience.sweatTier), true, '저수익 구간 사장님 본인 인건비 착시(내 몸값 미달) 정확 감지');

console.log('\n=== 8. 현장 숨은 지출(fieldTraps) & 서버 블랙박스(sim-guard) 격리 검산 ===');
equal(sm.fieldTraps.vatEarlyRefundAtRiskManwon, Math.round((sm.interior + sm.equip + sm.kioskSelf) * 0.10), '결제 전 일반과세 미등록 시 놓치는 부가세 10% 조기환급액 산출');
equal(sm.fieldTraps.trueSafeCapitalManwon > sm.totalStartup, true, `현장 숨은비용+초기버팀목 반영 안전총자본금(${sm.fieldTraps.trueSafeCapitalManwon}만) > 명목창업비(${sm.totalStartup}만)`);

const simGuard = require('../lib/sim-guard');
const tok = simGuard.issueSimToken();
equal(simGuard.verifySimToken(tok), true, '유효 서명 시뮬레이션 토큰 검증 통과');
equal(simGuard.verifySimToken('1700000000.deadbeefdeadbeefdead'), false, '위조·만료 시뮬레이션 토큰 차단');
const evStartup = simGuard.evaluateSimulatorPayload({ slug: 'startup-master', state: { profile: 'takeout-coffee', own: 6000 } });
equal(evStartup.ok && evStartup.r.profile.seasonality === undefined && evStartup.r.profile.interiorPerPyeong === undefined, true, '서버 응답에서 내부 12개월 계절배열·평당원가 계수 원천 비노출 검증');
const evPolicy = simGuard.evaluateSimulatorPayload({ slug: 'policy-funds', state: { ind: 'food', region: 'seoul', age: 'lt3', hiloan: 3000, hirate: 9.5 } });
equal(evPolicy.ok && Array.isArray(evPolicy.matchedCards) && evPolicy.matchedCards.length > 0, true, '정책자금 매칭 결과 서버 단독 생성 검증');
const evMini = simGuard.evaluateSimulatorPayload({ slug: 'mini', type: 'delivery-net', vals: { price: 20000, fee: 7.8, dfee: 3400, cost: 7000 } });
equal(evMini.ok && Array.isArray(evMini.rows) && evMini.rows.length === 4, true, '인라인 미니계산기 서버 블랙박스 연산 검증');

console.log('\n=== 10. 정책·금리 변화 레이더(과거vs현재) & 유튜브 소재 브리핑 검증 ===');
const ratesLib = require('../lib/rates');
const { POLICY_CHANGES } = require('../data/policy-changes');
const mktRates = ratesLib.getMarketRatesSummary();
equal(mktRates.bokBaseRate, 3.25, '한국은행 최신 기준금리 3.25% 반영 확인');
equal(POLICY_CHANGES.length >= 8, true, `정책·금리 변화 레이더 ${POLICY_CHANGES.length}건(과거vs현재) 데이터 무결성 확인`);
const evSmallDeliv = simGuard.evaluateSimulatorPayload({ slug: 'policy-funds', state: { ind: 'retail', region: 'seoul', age: 'lt3', sales: 8500, hiloan: 2000, hirate: 8.0 } });
equal(evSmallDeliv.matchedCards.some((c) => c.id === 'semas-delivery-subsidy'), true, '연매출 1억400만 미만 셀러·음식점 배달·택배비 30만원 지원 시뮬레이터 자동 매칭');
equal(evSmallDeliv.matchedCards.some((c) => c.id === 'koreg-switch-15yr'), true, '기보증 차주 전환보증·폐업 15년 분할상환 특례 시뮬레이터 자동 매칭');
const bannedYtWords = /(무료|이벤트|할인|특가)/;
const ytClean = POLICY_CHANGES.every((p) => p.youtubeBrief && !bannedYtWords.test(p.youtubeBrief.hookTitle + ' ' + p.youtubeBrief.thumbCopy));
equal(ytClean, true, '유튜브·쇼츠 브리핑 제목·썸네일 내 스팸 오인 금지어(무료·이벤트·할인·특가) 0건 확인');

console.log('\n=== 11. v2.8 프랜차이즈 vs 개인 독립매장 3년 비교 & 양도 vs 안전폐업 3갈래 역산 검산 ===');
const fvi = E.franchiseVsInd({ biz: 'coffee', frSales: 2400, indRatio: 82 });
equal(fvi.frSunkKRW, 86000000, '저가커피 가맹 매몰 창업비(가맹500+교육300+시공7,800) = 8,600만원');
equal(fvi.indSunkKRW, 52320000, '저가커피 개인 매몰 창업비(5,400-국비보조168) = 5,232만원');
equal(fvi.indSalesKRW, 19680000, '가맹 2,400만원 대비 개인 82% 매출 = 1,968만원');
equal(fvi.winner, 'franchise', '개인 매출 82% 구간에서는 가맹 3년 순현금 근소 우위');
const fvi86 = E.franchiseVsInd({ biz: 'coffee', frSales: 2400, indRatio: 86 });
equal(fvi86.winner, 'independent', '개인 매출이 가맹의 86%(2,064만원) 이상이면 낮은 초기비·직거래 원가로 개인매장 3년 순현금 역전');
const fviBeCheck = E.franchiseVsInd({ biz: 'coffee', frSales: fvi.breakEvenFrSalesKRW / 10000, indRatio: 82 * (24000000 / fvi.breakEvenFrSalesKRW) });
approx(fviBeCheck.frNet36, fvi.indNet36, 50, '손익분기 가맹 월매출 역산값 재대입 시 개인 3년 순현금과 정확히 일치');
equal(fvi.cum.length, 37, '프랜차이즈 vs 개인 0~36개월(37포인트) 누적 현금 배열 생성');
const evFr = simGuard.evaluateSimulatorPayload({ slug: 'franchise-vs-independent', state: { biz: 'chicken' } });
equal(evFr.ok && evFr.r.biz === 'chicken', true, '프랜차이즈 vs 개인 시뮬레이터 서버 블랙박스 연산 검증');

const ex = E.storeExit({ monthlyLoss: 250, remainMonths: 12, deposit: 3000, pyeong: 24, demoSupply: 800, hopeEligible: 1, keyMoney: 1500, transferWait: 3, brokerPct: 5, guarLoan: 5000, umbrella: 1200 });
equal(ex.demoTotalKRW, 8800000, '24평 식당 철거 공급가 800만 + 부가세 80만 = 총 880만원');
equal(ex.hopeGrantKRW, 6000000, '착공 전 희망리턴 승인 시 공급가 기준 최대 600만원 국비 지원');
equal(ex.demoSelfPayKRW, 2800000, '희망리턴 적용 후 사장님 실제 철거 자부담 280만원 일치');
const exNoHope = E.storeExit({ demoSupply: 800, pyeong: 24, hopeEligible: 0 });
equal(exNoHope.hopeGrantKRW === 0 && exNoHope.demoSelfPayKRW === 8800000, true, '선철거 미승인 시 희망리턴 지원금 0원 및 880만원 전액 자부담');
equal(ex.keyTaxWithheldKRW, 1320000, '권리금 1,500만원 × 8.8%(60% 필요경비 공제 후 22%) 기타소득세 원천징수 132만원 일치');
equal(ex.avgDelay167LossKRW, 41750000, '월 250만원 적자 × 평균 폐업지연 16.7개월 = 4,175만원 추가 손실 일치');
equal(ex.pmt15yrGraceKRW, Math.round(50000000 * 0.035 / 12), '보증대출 5,000만원 15년 특례 앞 2년 거치기간 월 이자 145,833원 일치');
const exBeCheck = E.storeExit({ monthlyLoss: 250, pyeong: 24, demoSupply: 800, hopeEligible: 1, transferWait: 6, brokerPct: 5, keyMoney: ex.breakEvenKeyMoneyKRW > 0 ? E.storeExit({ monthlyLoss: 250, pyeong: 24, demoSupply: 800, hopeEligible: 1, transferWait: 6, brokerPct: 5 }).breakEvenKeyMoneyKRW / 10000 : 0 });
approx(exBeCheck.pathBCashKRW, exBeCheck.pathCCashKRW, 50, '손익분기 최소 권리금 재대입 시 양도 회수현금과 즉시 안전폐업 현금 일치');
const evExit = simGuard.evaluateSimulatorPayload({ slug: 'store-exit-turnaround', state: { monthlyLoss: 250, pyeong: 24 } });
equal(evExit.ok && evExit.r.hopeGrantKRW === 6000000, true, '양도 vs 안전폐업 시뮬레이터 서버 블랙박스 연산 검증');
const miniExit = E.mini('exit-keymoney', { loss: 250, wait: 3, demo: 800, key: 1500 });
const miniFr = E.mini('franchise-vs-ind', { frSales: 2400, indRatio: 82, frCogs: 38, indCogs: 31 });
equal(miniExit.length === 4 && miniFr.length === 4, true, '신규 인라인 미니계산기 2종(exit-keymoney, franchise-vs-ind) 정상 동작');

console.log('\n=== 12. v3.2 10번째 계산기(퇴직금 통상임금 하한·5인 미만 연차) & 30초 통합진단기(/checkup) 검산 ===');
const sevSub = E.severance({ year: 2027, wage: 10700, hours: 14.5, months: 18, size5: 0, staffCount: 1 });
equal(sevSub.sevEligible === false && sevSub.sevLegalKRW === 0, true, '주 14.5시간 초단시간 근로자는 18개월 근무해도 법정 퇴직금 0원');
const sev20 = E.severance({ year: 2027, wage: 10700, hours: 20, months: 12, size5: 0, exact365: 1, staffCount: 2 });
equal(sev20.ordDailyWageKRW, 42800, '2027 시급 10,700원 · 주 20시간 1일 통상임금 = 4시간 × 10,700원 = 42,800원');
equal(sev20.ordinaryBoostApplied, true, '시급제 주 20시간 알바 근로기준법 제2조 제2항 통상임금 하한 보호 작동 확인');
equal(sev20.sevLegalKRW, 1284000, '주 20시간 1년(365일) 법정 퇴직금 = 42,800원 × 30일 = 1,284,000원 일치');
equal(sev20.leavePayKRW, 0, '상시 5인 미만 사업장 미사용 연차수당 법적 면제(0원) 일치');
equal(sev20.monthlyReserveTotalKRW, 214000, '주 20시간 2명 매장 월 퇴직적립 권장액 214,000원 일치');
const sev5Over365 = E.severance({ year: 2027, wage: 10700, hours: 40, months: 12, size5: 1, exact365: 1, staffCount: 1 });
const sev5Over366 = E.severance({ year: 2027, wage: 10700, hours: 40, months: 12, size5: 1, exact365: 0, staffCount: 1 });
equal(sev5Over365.unusedLeaveDays, 11, '대법원 2021다227100 판례: 5인 이상 딱 365일 퇴사 시 최대 연차 11일');
equal(sev5Over366.unusedLeaveDays, 26, '대법원 2021다227100 판례: 5인 이상 366일 이상 근무 시 최대 연차 26일(11+15)');
equal(sev5Over366.exitLumpPerStaffKRW, 2568000 + 26 * 85600, '5인 이상 풀타임 366일 퇴사 정산금(퇴직 256.8만 + 연차 26일 222.56만 = 4,793,600원) 일치');
const evSev = simGuard.evaluateSimulatorPayload({ slug: 'severance-annual-leave', state: { year: 2027, hours: 20, months: 12 } });
equal(evSev.ok && evSev.r.sevLegalKRW === 1284000, true, '퇴직금·연차 시뮬레이터 서버 블랙박스 연산 검증');
const miniSev = E.mini('severance-reserve', { wage: 10700, hours: 20, months: 12, size5: 0 });
equal(miniSev.length === 4, true, '신규 인라인 미니계산기(severance-reserve) 정상 동작');
const { evalCheckup } = require('../views/checkup');
const ckRes = evalCheckup({ biz: 'food', sales: 9600, new6m: 1, loan: 4000, rate: 8.5, umb: 20, staff: 2, hours: 20 });
equal(ckRes.totalRecoverableKRW > 3000000 && ckRes.eligibleCount >= 4, true, '30초 통합 자가진단기(/checkup) 지원금·절세·대환 합산 판독 정상 동작');

console.log('\n=== 13. v3.3 4대 검색 직답형 실수령·세금·수수료 숫자 조견표(/tables) 검산 ===');
const tablesViews = require('../views/tables');
equal(tablesViews.LOOKUP_TABLES.length, 4, '4대 핵심 검색 유입 숫자 조견표 레지스트리 등록 확인');
const tblIndex = tablesViews.tablesIndexView();
equal(tblIndex.body.includes('/tables/delivery-app-net-profit-table'), true, '조견표 통합 허브(/tables) SSR 렌더링 확인');
tablesViews.LOOKUP_TABLES.forEach((t) => {
  const det = tablesViews.tableDetailView(t.slug);
  equal(Boolean(det && det.body && det.body.includes('<table') && det.jsonld.length === 3 && !det.body.includes('적자 -')), true, `조견표 SSR 테이블 & Dataset+FAQ JSON-LD 검증 (${t.slug})`);
});
const delivTblHtml = tablesViews.tableDetailView('delivery-app-net-profit-table').body;
equal(delivTblHtml.includes('3,622원') && delivTblHtml.includes('5,622원'), true, '배민 20,000원 메뉴 쿠폰 유무별 순수익(3,622원 / 5,622원) SSR 표 일치');

console.log('\n=== 14. v3.5.0 2027 상시 무료 공식 전환 · Pro 리포트 대기신청 · 무인 KST 연도 롤오버 검산 ===');
const factsLib = require('../data/facts');
const calEvents = require('../data/calendar-events');
const layoutLib = require('../views/layout');
const checkupLib = require('../views/checkup');
const startupViewLib = require('../views/startup-view');
const dbLib = require('../lib/db');

const t2026End = new Date('2026-12-30T22:00:00+09:00');
// UTC 기준으로는 아직 2026-12-31T15:00:05Z 이지만 한국 시각(KST)은 2027-01-01 00:00:05!
const t2027MidnightKst = new Date('2026-12-31T15:00:05Z');
const t2027Mar = new Date('2027-03-10T12:00:00+09:00');

equal(factsLib.currentYearMode(t2026End), 2026, '2026-12-30 KST 연도 모드 = 2026');
equal(factsLib.currentYearMode(t2027MidnightKst), 2027, 'UTC 컨테이너에서도 KST 자정(2027-01-01 00:00:05 KST) 도래 즉시 2027 자동 전환');
equal(calEvents.getCurrentAndNextMonth(t2027MidnightKst).current.month, 1, 'KST 자정 도래 즉시 시즌바 달력 12월 -> 1월 자동 롤오버');

const banner26 = layoutLib.freeOpenBanner('hero', t2026End);
const banner27 = layoutLib.freeOpenBanner('hero', t2027MidnightKst);
equal(banner26.includes('당초 2026년 12월 31일 종료 예정이었던') && banner26.includes('상시 무료 제공'), true, '2026 연말 배너: 12.31 종료 예정 -> 상시 무료 전환 & Pro 분리 안내 노출');
equal(banner27.includes('2027 공식 운영정책') && !banner27.includes('종료 예정이었던'), true, '2027 도래 즉시 배너: 깔끔한 2027 상시 무료 + Pro 분리 정책으로 무인 전환');

const ck26 = checkupLib.evalCheckup({ biz: 'food', sales: 9600 }, t2026End);
const ck27Jan = checkupLib.evalCheckup({ biz: 'food', sales: 9600 }, t2027MidnightKst);
const ck27Mar = checkupLib.evalCheckup({ biz: 'food', sales: 9600 }, t2027Mar);
equal(ck26.items[0].amountKRW === 550000 && ck26.items[0].urgent === '12.31 신청 마감', true, '2026.12.30 통합진단: 바우처 25만 + 배달비 30만 = 55만원 & 12.31 마감 표시');
equal(ck27Jan.items[0].amountKRW === 300000 && ck27Jan.items[0].desc.includes('2월 26일'), true, '2027.01.01 통합진단: 종료된 바우처 신규신청 자동 제외(배달비 30만원) + 기발급분 2.26 사용 안내 전환');
equal(ck27Mar.items[0].amountKRW === 300000 && !ck27Mar.items[0].desc.includes('2월 26일'), true, '2027.03.10 통합진단: 2.26 경과 후 기발급 바우처 문구까지 자동 소거');
const ckView27Html = checkupLib.checkupView({ biz: 'food', sales: 9600 }, t2027MidnightKst).body;
equal(!ckView27Html.includes('D-12') && !ckView27Html.includes('12.31 신청 마감') && !ckView27Html.includes('12.31 납입 마감'), true, '2027 통합진단 SSR HTML 내 철 지난 D-day·12.31 마감 문구 0건 확인');

const smHtml = startupViewLib.startupMasterView({ profile: 'takeout-coffee' }).body;
equal(smHtml.includes('id="bt-pro-report-box"') && smHtml.includes('data-pro-report-form') && smHtml.includes('name="consent"') && smHtml.includes('15페이지 정밀 손익·상환 사업계획 리포트 PDF'), true, '/calculators/startup-master 하단 무페이월 Pro 15p 리포트 대기신청 카드 및 PIPA 동의 체크박스 확인');
equal(!ckView27Html.includes('onclick='), true, '/checkup 공유 버튼 인라인 onclick 제거 및 data-checkup-share 안전 바인딩 확인');
const commSpec = require('../data/commercial-architecture').DATA_PIPELINE_SPEC;
equal(commSpec.every((d) => !d.layer.includes('결제') && !d.fields.includes('biz_pro_unlocks')), true, '/commercial-area 공개 테이블 내 미구현 유료결제·SNS공유 게이트 스펙 제거 확인');

(async () => {
  const inqOut = await dbLib.createInquiry({
    category: 'pro-report',
    email: 'founder@boozathink.test',
    page_url: 'https://boozathink.com/calculators/startup-master?profile=takeout-coffee&own=3500&excard=2000&arrears=1',
    message: '[Pro 15p 사업계획 PDF 대기신청 · 저가 테이크아웃 커피] 소진공 창업자금 상담 제출용'
  });
  equal(inqOut.ok, true, 'db.createInquiry pro-report 카테고리 유효성 통과 및 저장 성공');
  const sum = await dbLib.getAnalyticsSummary(7);
  equal(Boolean(sum.inquiryCounts && sum.inquiryCounts['pro-report'] >= 1), true, '/admin 대시보드 누적 Pro 리포트 대기신청 카운트(inquiryCounts["pro-report"]) 집계 확인');
  const savedUrl = sum.inquiries[0] && sum.inquiries[0].page_url;
  equal(savedUrl === 'https://boozathink.com/calculators/startup-master?profile=takeout-coffee', true, `개인 재무 쿼리값(own·excard·arrears) DB 비저장 정제 확인 (${savedUrl})`);

  console.log(`\n========================================`);
  console.log(` MATH AUDIT: ${passed} PASSED, ${failed} FAILED`);
  console.log(`========================================`);
  process.exit(failed ? 1 : 0);
})();
