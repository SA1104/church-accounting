'use strict';
/**
 * BoozaThink 30초 통합 자가진단기 (/checkup)
 * - 첫 방문 사장님·셀러가 6가지 핵심 조건만 고르면
 *   [연말 마감 바우처/배달비 + 1월 부가세 카드·의제매입 공제 + 신규매장 카드수수료 소급환급 + 4.5% 대환 이자절감 + 노란우산 추가절세 + 2027 알바 퇴직적립 리스크]를
 *   한 화면에서 합산 진단하고 각 정밀 계산기로 프리셋 이동시킨다.
 */
const E = require('../lib/calc-engine');
const facts = require('../data/facts');
const { esc, breadcrumbHtml, breadcrumbLd, faqHtml, faqLd, freeOpenBanner } = require('./layout');
const { icon } = require('./icons');

function clamp(v, lo, hi) { return Math.min(hi, Math.max(lo, v)); }
function qn(q, k, def) {
  const v = Number(q[k]);
  return Number.isFinite(v) ? v : def;
}

function evalCheckup(q, now) {
  const { year: kstYear, month: kstMonth, day: kstDay } = facts.kstParts(now);
  const is2027 = kstYear >= 2027;
  const voucherUseOpen = kstYear === 2027 && (kstMonth < 2 || (kstMonth === 2 && kstDay <= 26));

  const biz = ['food', 'cafe', 'seller', 'retail', 'service'].includes(q.biz) ? q.biz : 'food';
  const salesMan = clamp(Math.round(qn(q, 'sales', 9600)), 1000, 150000); // 연매출(만원)
  const isNew6m = String(q.new6m) === '1' ? 1 : 0;
  const hiLoanMan = clamp(Math.round(qn(q, 'loan', 4000)), 0, 20000);
  const hiRate = clamp(qn(q, 'rate', 8.5), 4.6, 20);
  const umbMonthly = clamp(Math.round(qn(q, 'umb', 20)), 0, 100);
  const staffCnt = clamp(Math.round(qn(q, 'staff', 2)), 0, 15);
  const staffHours = clamp(qn(q, 'hours', 20), 10, 45);

  const salesKRW = salesMan * 10000;
  const items = [];

  // 1. (~2026.12.31) 경영안정 바우처 25만 + 배달·택배비 30만 / (2027.1.1~) 영세 배달·택배비 30만 & 2027 상반기 정책자금 본공고 자동 전환
  const under104m = salesKRW > 0 && salesKRW < 104000000;
  const hasDelivOrParcel = ['food', 'cafe', 'seller', 'retail'].includes(biz);
  const voucherAmt = (!is2027 && under104m) ? 250000 : 0;
  const parcelAmt = (under104m && hasDelivOrParcel) ? 300000 : 0;
  if (!is2027) {
    items.push({
      id: 'voucher-parcel',
      urgent: '12.31 신청 마감',
      eligible: under104m,
      amountKRW: voucherAmt + parcelAmt,
      title: '소상공인 경영안정 바우처(25만) + 영세 배달·택배비 지원(30만)',
      desc: under104m
        ? `연매출 1억 400만 원 미만 대상입니다! 12월 31일 전 〈소상공인24〉 신청 시 공과금·4대보험 카드 바우처 25만 원(2027.2.26까지 사용)${parcelAmt > 0 ? '과 배달·택배비 30만 원' : ''}을 즉시 확보합니다.`
        : '연매출 1억 400만 원 이상 매장은 영세 바우처 대상에서 제외되며, 아래 카드 세액공제·대환·절세 항목에서 훨씬 큰 금액을 아낄 수 있습니다.',
      href: '/policy-radar#biz-stability-voucher-250k-deadline',
      cta: '12월 마감 공고 기준 보기'
    });
  } else {
    const elig2027 = under104m && hasDelivOrParcel;
    items.push({
      id: 'voucher-parcel',
      urgent: voucherUseOpen ? '상시 접수 · 기발급 바우처 2.26 사용' : `${kstYear} 영세 배달·택배 지원`,
      eligible: elig2027,
      amountKRW: parcelAmt,
      title: '영세 소상공인 배달 · 택배비 지원(최대 30만 원) & 상반기 정책자금 점검',
      desc: elig2027
        ? `연매출 1억 400만 원 미만 영세 배달·택배비 지원(최대 30만 원) 대상입니다! 〈소상공인24〉 신속·확인지급 신청 여부를 점검하세요.${voucherUseOpen ? ' (※ 작년에 발급받은 경영안정 바우처 25만 원 포인트는 2027년 2월 26일 결제분까지 사용해야 소멸되지 않습니다.)' : ''}`
        : (under104m
          ? `직전 연매출 1억 400만 원 미만 구간입니다. 배달·택배 발송 실적이 있다면 최대 30만 원 지원 대상이며, 일반 서비스업은 2027 소진공 정책자금(4.55조)·이차보전 공고를 먼저 확인하세요.${voucherUseOpen ? ' (※ 기발급 2026 경영안정 바우처는 2.26까지 사용 필수)' : ''}`
          : '연매출 1억 400만 원 이상 매장은 영세 배달비 지원 대상에서 제외되며, 아래 카드 세액공제(최대 1,000만)·4.5% 대환·노란우산 항목에서 훨씬 큰 금액을 아낄 수 있습니다.'),
      href: '/policy-radar#small-biz-delivery-subsidy-300k',
      cta: '지원 기준 · 2027 정책자금 보기'
    });
  }

  // 2. 부가세 확정신고: 신용카드 세액공제(1.3%·1,000만 한도) + 음식점 의제매입(9/109)
  const supplyKRW = Math.round(salesKRW / 1.1);
  const cardEligible = biz !== 'seller_b2b' && supplyKRW <= 1000000000;
  const cardRatio = biz === 'seller' ? 0.92 : 0.94;
  const cardCreditKRW = cardEligible ? Math.min(Math.round(salesKRW * cardRatio * 0.013), 10000000) : 0;
  const exemptFoodBuyKRW = biz === 'food' ? Math.round(salesKRW * 0.18) : (biz === 'cafe' ? Math.round(salesKRW * 0.07) : 0);
  const deemedRate = salesKRW <= 400000000 ? (9 / 109) : (8 / 108);
  const deemedCreditKRW = (biz === 'food' || biz === 'cafe') ? Math.round(exemptFoodBuyKRW * deemedRate) : 0;
  const vatShieldKRW = cardCreditKRW + deemedCreditKRW;
  const vatUrgentBadge = kstMonth === 1 ? '1.25 부가세 확정신고' : (kstMonth === 7 ? '7.25 부가세 확정신고' : '1월·7월 부가세 신고');
  items.push({
    id: 'jan-vat-shield',
    urgent: vatUrgentBadge,
    eligible: vatShieldKRW > 0,
    amountKRW: vatShieldKRW,
    title: '국회 연장 확정! 카드매출 1.3% 세액공제(1,000만 한도) & 면세 식자재 의제매입(9/109) 공제',
    desc: `연간 카드·현금영수증 세액공제 약 ${E.won(cardCreditKRW)}(한도 1,000만 사수)${deemedCreditKRW > 0 ? ` + 면세 농축수산물 계산서 수취 시 의제매입 공제 약 ${E.won(deemedCreditKRW)}` : ''}이 부가세에서 차감됩니다. (무증빙 현금 매입분은 공제 0원 주의!)`,
    href: `/calculators/vat-income-tax?ind=${biz === 'seller' || biz === 'retail' ? 'retail' : (biz === 'service' ? 'service' : 'food')}&regime=auto&sales=${salesMan}&cardpct=94&umb=${umbMonthly}`,
    cta: '내 매장 부가세 정밀 계산'
  });

  // 3. 오픈 1년 미만 신규 매장 카드 우대수수료 차액 소급 환급
  const halfYearCardKRW = Math.round((salesKRW / 2) * 0.92);
  const prefRate = salesKRW <= 300000000 ? 0.004 : (salesKRW <= 500000000 ? 0.010 : (salesKRW <= 1000000000 ? 0.0115 : 0.0145));
  const cardRetroKRW = (isNew6m === 1 && salesKRW <= 3000000000) ? Math.max(0, Math.round(halfYearCardKRW * (0.021 - prefRate))) : 0;
  items.push({
    id: 'card-retro-refund',
    urgent: '3월·9월 계좌환급',
    eligible: cardRetroKRW > 0,
    amountKRW: cardRetroKRW,
    title: '신규 창업 첫 반기 카드 우대수수료(0.4%~1.45%) 차액 소급 환급금',
    desc: cardRetroKRW > 0
      ? `오픈 초기 일반 수수료(약 2.1%)로 먼저 빠져나갔던 카드수수료와 우대율(${(prefRate * 100).toFixed(2)}%)의 차액 약 ${E.won(cardRetroKRW)}이 반기 선정 후 정산계좌로 자동 환급됩니다.`
      : '오픈 1년 이상 매장은 이미 영세·중소 우대수수료율(0.40~1.45%)이 자동 적용 중입니다. (과거 정산계좌 변경 이력이 있다면 여신금융협회 미수령 환급금을 조회해 보세요)',
    href: '/policy-radar#card-preferential-retroactive-refund',
    cta: '우대수수료 환급 기준 확인'
  });

  // 4. 연 7% 이상 고금리 사업자대출 → 연 4.5% 고정금리 대환
  const refinCapMan = Math.min(hiLoanMan, 5000);
  const rateDiff = Math.max(0, hiRate - 4.5);
  const loanSaveKRW = (hiLoanMan > 0 && hiRate >= 7.0) ? Math.round(refinCapMan * 10000 * (rateDiff / 100)) : 0;
  items.push({
    id: 'refinance-45',
    urgent: '연 4.5% 고정대환',
    eligible: loanSaveKRW > 0,
    amountKRW: loanSaveKRW,
    title: '소상공인 저금리 대환대출(연 4.5% 고정 · 최대 5,000만 원) 이자 절감',
    desc: loanSaveKRW > 0
      ? `보유하신 연 ${hiRate.toFixed(1)}% 대출 중 ${E.manwon(refinCapMan)}을 연 4.5% 고정금리로 전환하면 첫해에만 이자 ${E.won(loanSaveKRW)}을 즉시 아낍니다.`
      : '연 7.0% 이상 고금리 사업자대출이 없거나 금리가 이미 양호한 구간입니다. 추가 운전자금은 지자체 이차보전(실질 2~3%대) 순서를 먼저 확인하세요.',
    href: `/funding?purpose=refinance&hasloan=1&exbank=${Math.max(1000, hiLoanMan)}&debtrate=${hiRate}`,
    cta: '최저금리 대출 사다리 진단'
  });

  // 5. 12월 31일 마감 노란우산 상향 한도(최대 600만) 추가 절세 여력
  const vatEst = E.vatIncome({
    ind: biz === 'seller' || biz === 'retail' ? 'retail' : (biz === 'service' ? 'service' : 'food'),
    regime: 'auto',
    sales: salesMan,
    buy: biz === 'service' ? 22 : 42,
    labor: Math.round(salesMan * 0.22),
    cardpct: 92,
    umb: umbMonthly
  });
  const maxUmbMonthly = Math.ceil(vatEst.umbCap / 12 / 10000);
  const vatFullUmb = E.vatIncome({
    ind: biz === 'seller' || biz === 'retail' ? 'retail' : (biz === 'service' ? 'service' : 'food'),
    regime: 'auto',
    sales: salesMan,
    buy: biz === 'service' ? 22 : 42,
    labor: Math.round(salesMan * 0.22),
    cardpct: 92,
    umb: maxUmbMonthly
  });
  const extraUmbTaxSaveKRW = Math.max(0, Math.round(vatFullUmb.umbTaxSaved - vatEst.umbTaxSaved));
  items.push({
    id: 'yellow-umbrella-extra',
    urgent: !is2027 ? '12.31 납입 마감' : `${kstYear} 귀속 절세 한도`,
    eligible: extraUmbTaxSaveKRW >= 30000,
    amountKRW: extraUmbTaxSaveKRW,
    title: !is2027
      ? '노란우산 소득공제 상향 한도(최대 600만 원) 연말 추가 납입 절세액'
      : '노란우산 소득공제 상향 한도(최대 600만 원) 월 부금 증액 추가 절세액',
    desc: extraUmbTaxSaveKRW >= 30000
      ? (!is2027
        ? `추정 소득구간 공제한도(연 ${E.won(vatEst.umbCap)}) 대비 현재 납입액(월 ${umbMonthly}만 원)이 부족합니다. 12월 31일 전 부족분을 채우면 내년 5월 종소세가 약 ${E.won(extraUmbTaxSaveKRW)} 추가로 줄어듭니다.`
        : `추정 소득구간 공제한도(연 ${E.won(vatEst.umbCap)}) 대비 현재 납입액(월 ${umbMonthly}만 원)에 추가 절세 여력이 있습니다. 월 부금을 상향 한도에 맞춰 증액(또는 분기 선납)하면 당해 귀속 종소세가 약 ${E.won(extraUmbTaxSaveKRW)} 추가로 줄어듭니다.`)
      : `현재 소득구간 노란우산 공제한도(연 ${E.won(vatEst.umbCap)})를 이미 채우고 계시거나 과세표준이 낮아 무리한 추가 납입이 필요하지 않습니다.`,
    href: `/calculators/vat-income-tax?sales=${salesMan}&umb=${maxUmbMonthly}`,
    cta: '노란우산 최적 납입액 확인'
  });

  // 6. 2027 최저시급(10,700원) 알바·직원 퇴직금 통상임금 충당 리스크 (리스크 별도 표기)
  const sevRes = staffCnt > 0
    ? E.severance({ year: 2027, wage: 10700, hours: staffHours, months: 12, size5: staffCnt >= 5 ? 1 : 0, exact365: 1, staffCount: staffCnt })
    : null;
  const totalRecoverableKRW = items.reduce((acc, it) => acc + (it.eligible ? it.amountKRW : 0), 0);

  return {
    state: { biz, salesMan, isNew6m, hiLoanMan, hiRate, umbMonthly, staffCnt, staffHours },
    kstYear,
    is2027,
    items,
    totalRecoverableKRW,
    eligibleCount: items.filter((x) => x.eligible).length,
    sevRes
  };
}

function checkupView(q, now) {
  const res = evalCheckup(q || {}, now);
  const s = res.state;
  const crumbs = [
    { name: '홈', path: '/' },
    { name: '30초 숨은 지원금 · 절세 통합 자가진단', path: '/checkup' }
  ];

  const faq = [
    { q: '통합 자가진단에 입력한 우리 가게 매출과 대출 금액이 서버에 저장되나요?', a: '저장되지 않습니다. 선택한 조건은 브라우저 주소창(쿼리 파라미터)을 통해서만 즉시 연산되며, 개인 식별 정보나 개별 매장 재무 원본은 데이터베이스에 보관하지 않습니다.' },
    { q: '소상공인 경영안정 바우처 25만 원과 영세 배달·택배비 30만 원은 어떻게 적용되나요?', a: res.is2027
      ? '직전 연도 연 매출 1억 400만 원 미만이고 배달·택배 실적이 있는 영업 중 소상공인은 영세 배달·택배비 지원(최대 30만 원) 대상 여부를 점검하실 수 있습니다. 한편 2026년 말로 신규 신청이 종료된 경영안정 바우처(25만 원)를 이미 발급받으신 사장님은 2027년 2월 26일 결제분까지 공과금·4대보험료 카드 차감으로 사용하셔야 소멸되지 않습니다.'
      : '직전 연도(2025년) 연 매출 1억 400만 원 미만 요건을 충족하고 배달 또는 택배 발송 실적이 있는 영업 중 소상공인이라면 공과금·4대보험용 경영안정 바우처(25만 원, 12.31 신청 마감·2027.2.26 사용)와 배달·택배비 지원(최대 30만 원)은 별개 사업이므로 각각 신청해 합계 최대 55만 원을 모두 챙기실 수 있습니다.' },
    { q: '5인 미만 매장인데 알바 퇴직금 충당금도 매달 적립해야 하나요?', a: '반드시 적립하셔야 합니다. 상시 5인 미만 사업장은 연차수당 지급 의무만 면제될 뿐, 주 15시간 이상 1년 이상 근무한 직원·알바의 법정 퇴직금은 100% 동일하게 발생합니다. 매달 별도 통장에 떼어두지 않으면 퇴사 후 14일 이내 목돈 지급 시 큰 자금 압박을 겪게 됩니다.' }
  ];

  const bizLabels = [
    ['food', '음식점 · 치킨 · 배달외식'],
    ['cafe', '카페 · 디저트 · 베이커리'],
    ['seller', '스마트스토어 · 쿠팡 셀러'],
    ['retail', '도소매 · 편의점 · 무인매장'],
    ['service', '미용 · 학원 · 운동 · 서비스']
  ];
  const salesPresets = [
    [7200, '연 7,200만 (월 600만 · 영세)'],
    [9600, '연 9,600만 (월 800만 · 1억400만 미만)'],
    [24000, '연 2.4억 (월 2,000만)'],
    [42000, '연 4.2억 (월 3,500만)'],
    [85000, '연 8.5억 (월 7,000만)']
  ];

  const shareTxt = [
    `[부자생각 30초 매장 지원금·절세 통합 진단 결과]`,
    `• 진단 조건: 연매출 ${E.manwon(s.salesMan)} / 대출 ${E.manwon(s.hiLoanMan)}(${s.hiRate}%) / 직원 ${s.staffCnt}명`,
    `• 챙길 수 있는 지원금·절세·환급 합계: 연 약 ${E.won(res.totalRecoverableKRW)} (${res.eligibleCount}개 항목 해당)`,
    res.sevRes && res.sevRes.sevEligible
      ? `• 2027 직원·알바 퇴사 충당 목돈 주의: ${s.staffCnt}명 합계 ${E.won(res.sevRes.exitLumpTotalKRW)} (매월 ${E.won(res.sevRes.monthlyReserveTotalKRW)} 별도 적립 권장)`
      : `• 직원·알바 퇴직금 리스크: 해당 없음 (초단시간 또는 무인)`,
    `👉 내 매장 조건으로 30초 진단하기: https://boozathink.com/checkup?biz=${s.biz}&sales=${s.salesMan}&new6m=${s.isNew6m}&loan=${s.hiLoanMan}&rate=${s.hiRate}&umb=${s.umbMonthly}&staff=${s.staffCnt}&hours=${s.staffHours}`
  ].join('\n');

  const body = `<div class="container">
  ${breadcrumbHtml(crumbs)}
  <header class="page-head">
    <span class="eyebrow">${icon('check', 16)} ${res.is2027 ? `${res.kstYear} 확정 세법 · 최저시급(10,700원) · 정책자금 통합 검진` : '2026 연말 최종 마감 점검 · 2027 확정 세법·시급 통합 검진'}</span>
    <h1>내 매장 숨은 지원금 · 세금공제 · 노무 누수 30초 통합 진단</h1>
    <p class="lead">계산기 10개를 일일이 눌러보기 바쁜 사장님을 위해, <strong>6가지 핵심 조건만 선택하면 지금 당장 신청·절세할 수 있는 현금 총액</strong>과 <strong>꼭 대비해야 할 퇴직금·인건비 리스크</strong>를 한 화면에서 판독해 드립니다.</p>
    ${freeOpenBanner('calc', now)}
  </header>

  <section class="card" style="padding:24px;margin-bottom:22px">
    <form method="get" action="/checkup" id="checkup-form" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:16px">
      <div class="field">
        <label for="ck-biz"><strong>1. 운영(또는 예정) 업종</strong></label>
        <select id="ck-biz" name="biz" onchange="this.form.submit()">
          ${bizLabels.map(([v, t]) => `<option value="${v}"${s.biz === v ? ' selected' : ''}>${esc(t)}</option>`).join('')}
        </select>
      </div>
      <div class="field">
        <label for="ck-sales"><strong>2. 연간 매출 규모 (부가세 포함)</strong></label>
        <select id="ck-sales" name="sales" onchange="this.form.submit()">
          ${salesPresets.map(([v, t]) => `<option value="${v}"${s.salesMan === v ? ' selected' : ''}>${esc(t)}</option>`).join('')}
          ${!salesPresets.some(([v]) => v === s.salesMan) ? `<option value="${s.salesMan}" selected>직접 설정 (${E.manwon(s.salesMan)})</option>` : ''}
        </select>
      </div>
      <div class="field">
        <label for="ck-new6m"><strong>3. 개업 경과 기간 (카드수수료 환급)</strong></label>
        <select id="ck-new6m" name="new6m" onchange="this.form.submit()">
          <option value="0"${s.isNew6m === 0 ? ' selected' : ''}>개업 1년 이상 (우대수수료 적용 중)</option>
          <option value="1"${s.isNew6m === 1 ? ' selected' : ''}>개업 1년 미만 신규 매장 (차액 환급 대상)</option>
        </select>
      </div>
      <div class="field">
        <label for="ck-loan"><strong>4. 연 7% 이상 고금리 사업자대출 잔액</strong></label>
        <select id="ck-loan" name="loan" onchange="this.form.submit()">
          ${[[0, '고금리 대출 없음 (0원)'], [2000, '약 2,000만 원 보유'], [4000, '약 4,000만 원 보유'], [6000, '약 5,000만 원 이상 보유']].map(([v, t]) => `<option value="${v}"${s.hiLoanMan === v ? ' selected' : ''}>${esc(t)}</option>`).join('')}
        </select>
        <input type="hidden" name="rate" value="${s.hiRate}">
      </div>
      <div class="field">
        <label for="ck-umb"><strong>5. 현재 노란우산공제 월 납입액</strong></label>
        <select id="ck-umb" name="umb" onchange="this.form.submit()">
          ${[[0, '미가입 (월 0원)'], [20, '월 20~25만 원 (예전 한도)'], [50, '월 50만 원 (개편 최대 한도)']].map(([v, t]) => `<option value="${v}"${s.umbMonthly === v ? ' selected' : ''}>${esc(t)}</option>`).join('')}
        </select>
      </div>
      <div class="field">
        <label for="ck-staff"><strong>6. 주 15시간 이상 알바 · 직원 수</strong></label>
        <select id="ck-staff" name="staff" onchange="this.form.submit()">
          ${[[0, '없음 (1인·가족·초단시간만 운영)'], [1, '1명 고용 중 (주 20시간 기준)'], [2, '2명 고용 중 (주 20시간 기준)'], [4, '4명 고용 중 (5인 미만)'], [6, '6명 고용 중 (5인 이상·연차 발생)']].map(([v, t]) => `<option value="${v}"${s.staffCnt === v ? ' selected' : ''}>${esc(t)}</option>`).join('')}
        </select>
        <input type="hidden" name="hours" value="${s.staffHours}">
      </div>
      <div style="grid-column:1/-1;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;padding-top:6px">
        <span style="font-size:13.5px;color:var(--text-2)">조건을 바꾸면 화면이 즉시 새로 계산됩니다.</span>
        <button type="submit" class="btn btn-primary">${icon('check', 16)} 내 조건 다시 판독하기</button>
      </div>
    </form>
  </section>

  <div class="card result-hero" data-status="safe" style="margin-bottom:22px">
    <p class="rh-label">현재 조건에서 사장님이 챙기거나 방어할 수 있는 연간 지원금 · 세금공제 · 이자절감 총액</p>
    <p class="rh-value tnum">+${E.won(res.totalRecoverableKRW)} <span class="nw" style="font-size:0.52em;font-weight:700">(${res.eligibleCount}개 핵심 항목 해당)</span></p>
    <p class="rh-sub">${res.sevRes && res.sevRes.sevEligible
      ? `⚠️ 별도 점검: 고용 중인 ${s.staffCnt}명 퇴사 충당 목돈 <strong>${E.won(res.sevRes.exitLumpTotalKRW)}</strong> 발생 예정 → 매달 <strong>${E.won(res.sevRes.monthlyReserveTotalKRW)}</strong>씩 퇴직적립 통장에 미리 떼어두세요!`
      : '직원·알바 법정 퇴직금 목돈 리스크 없음 (1인·초단시간 운영)'}</p>
    <div style="margin-top:14px;display:flex;gap:10px;flex-wrap:wrap;align-items:center">
      <button type="button" class="btn btn-primary btn-sm" data-checkup-share="${esc(shareTxt)}">${icon('share', 15)} 카톡 내게 쓰기 · 동업자 공유</button>
      <a class="btn btn-sm" href="/policy-radar">최신 확정 정책 · 금리 전후 비교표 열기 →</a>
      <span class="toast" role="status" aria-live="polite" data-checkup-toast></span>
    </div>
  </div>

  <section class="sec" style="margin-top:0">
    <h2 style="font-size:20px;margin:0 0 14px">항목별 원 단위 진단 결과 &amp; 1클릭 정밀 계산 연결</h2>
    <div class="cat-calc-stack">
      ${res.items.map((it) => `
      <div class="card" style="padding:20px;border-left:5px solid ${it.eligible ? '#059669' : '#94a3b8'};display:flex;justify-content:space-between;align-items:flex-start;gap:16px;flex-wrap:wrap">
        <div style="flex:1 1 440px">
          <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-bottom:6px">
            <span class="pill" style="background:${it.eligible ? '#dcfce7;color:#166534' : '#f1f5f9;color:#475569'};font-weight:800">${it.eligible ? '✔ 해당 · 즉시 점검' : '해당 외 구간'}</span>
            <span class="pill">${esc(it.urgent)}</span>
          </div>
          <h3 style="margin:4px 0 6px;font-size:18px">${esc(it.title)}</h3>
          <p style="margin:0;color:var(--text-2);font-size:14.5px;line-height:1.6">${esc(it.desc)}</p>
        </div>
        <div style="text-align:right;min-width:190px;display:flex;flex-direction:column;align-items:flex-end;gap:8px">
          <strong class="tnum" style="font-size:22px;color:${it.eligible ? 'var(--good)' : 'var(--text-2)'}">${it.eligible ? '+' + E.won(it.amountKRW) : '0원'}</strong>
          <a class="btn btn-sm${it.eligible ? ' btn-primary' : ''}" href="${esc(it.href)}">${esc(it.cta)} →</a>
        </div>
      </div>`).join('')}

      ${res.sevRes ? `
      <div class="card" style="padding:20px;border-left:5px solid #e11d48;display:flex;justify-content:space-between;align-items:flex-start;gap:16px;flex-wrap:wrap">
        <div style="flex:1 1 440px">
          <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-bottom:6px">
            <span class="pill" style="background:#ffe4e6;color:#9f1239;font-weight:800">⚠️ 2027 노무·목돈 리스크</span>
            <span class="pill">2027 시급 10,700원 기준</span>
          </div>
          <h3 style="margin:4px 0 6px;font-size:18px">주 ${s.staffHours}시간 직원·알바 ${s.staffCnt}명 법정 퇴직금(통상임금 보호) &amp; 연차 충당금</h3>
          <p style="margin:0;color:var(--text-2);font-size:14.5px;line-height:1.6">1년 근속 후 퇴사 시 14일 이내 지급해야 할 정산 목돈이 합계 <strong>${E.won(res.sevRes.exitLumpTotalKRW)}</strong>(1인 ${E.won(res.sevRes.exitLumpPerStaffKRW)}, ${s.staffCnt >= 5 ? '5인 이상 미사용 연차 11일 포함' : '5인 미만 연차수당 법적 면제'})입니다. 매달 <strong>${E.won(res.sevRes.monthlyReserveTotalKRW)}</strong>씩 별도 통장에 적립하거나 주 14.5시간 피크타임 시간표와 비교해 보세요.</p>
        </div>
        <div style="text-align:right;min-width:190px;display:flex;flex-direction:column;align-items:flex-end;gap:8px">
          <strong class="tnum" style="font-size:21px;color:var(--bad)">월 ${E.won(res.sevRes.monthlyReserveTotalKRW)} 적립</strong>
          <a class="btn btn-sm btn-primary" href="/calculators/severance-annual-leave?year=2027&amp;hours=${s.staffHours}&amp;staffCount=${s.staffCnt}&amp;size5=${s.staffCnt >= 5 ? 1 : 0}">퇴직금·연차 정밀 계산 →</a>
        </div>
      </div>` : ''}
    </div>
  </section>

  ${faqHtml(faq, '통합 자가진단 자주 묻는 질문')}
  <aside class="trust-box"><h2>진단 기준 및 면책 안내</h2><p>본 통합 진단은 중소벤처기업부 공고(제2026-673호 등), 2026년 12월 국회 통과 부가가치세법 개정안, 고용노동부 2027 최저임금 고시(제2026-60호) 기준의 모의 추정치이며(검증일 <strong>${facts.VERIFIED_AT}</strong>), 실제 지원금 선정 및 세액은 국세청 과세자료와 공단 심사 결과에 따라 달라질 수 있습니다.</p></aside>
</div>`;

  return {
    body,
    jsonld: [
      breadcrumbLd(crumbs),
      {
        '@context': 'https://schema.org',
        '@type': 'WebApplication',
        name: '부자생각 30초 사업자 숨은 지원금·절세·노무 통합 자가진단기',
        url: 'https://boozathink.com/checkup',
        applicationCategory: 'BusinessApplication',
        operatingSystem: 'All',
        offers: { '@type': 'Offer', price: '0', priceCurrency: 'KRW' }
      },
      faqLd(faq)
    ]
  };
}

module.exports = { checkupView, evalCheckup };
