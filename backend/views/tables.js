'use strict';
/**
 * BoozaThink v3.3 — 검색엔진 직답형 실수령 · 세금 · 수수료 숫자 조견표 허브 (/tables & /tables/:slug)
 * - Google · Naver 검색에서 가장 검색량이 높은 정밀 숫자 조견표(시급·주휴·퇴직금 표, 배달 메뉴가격별 순수익 표,
 *   연매출 구간별 부가세·종소세 실수령액 표, 권리금 8.8% 원천징수 실입금액 표)를 calc-engine.js 실시간 연산으로 SSR 출력한다.
 * - 각 행의 [내 매장 대입 →] 버튼이 해당 수치가 미리 입력된 시뮬레이터 쿼리스트링으로 직결된다.
 */
const E = require('../lib/calc-engine.js');
const facts = require('../data/facts');
const { esc, breadcrumbHtml, breadcrumbLd, faqHtml, faqLd, abs, SITE, freeOpenBanner } = require('./layout');
const { icon } = require('./icons');

const won = (v) => Math.round(v).toLocaleString('ko-KR') + '원';
const man = (v) => Math.round(v).toLocaleString('ko-KR') + '만원';

const LOOKUP_TABLES = [
  {
    slug: '2027-part-time-pay-severance-table',
    badge: '노무 · 인건비 조견표',
    shortTitle: '2027 시급 10,700원 알바 월급 · 주휴 · 퇴직금 표',
    title: '2027 시급 10,700원 알바 근무시간별 월급 · 주휴수당 · 4대보험 · 1년 퇴직금 조견표 (주 10~40시간)',
    description: '2027년 확정 최저시급 10,700원(고용노동부 고시 제2026-60호) 기준 주 10시간부터 40시간까지 세전 월급, 주휴수당, 사업주 4대보험(11.15%), 1년 법정 퇴직금(통상임금 하한 반영)과 월별 퇴직적립액을 한눈에 비교하는 표준 조견표입니다.',
    keywords: ['2027 최저시급 10700원 월급표', '주휴수당 조견표', '주15시간 알바 월급 퇴직금 표', '시급 10700원 주휴수당 계산표', '알바 퇴직금 조견표'],
    calcHref: '/calculators/severance-annual-leave',
    calcLabel: '퇴직금 · 5인미만 연차 정밀 계산기 열기'
  },
  {
    slug: 'delivery-app-net-profit-table',
    badge: '배달 · 외식 손익 조견표',
    shortTitle: '배민 · 쿠팡이츠 메뉴 가격별 진짜 순수익 표',
    title: '배달의민족 · 쿠팡이츠 메뉴 가격별 (12,000원~35,000원) 수수료 · 배달비 차감 후 1주문 순수익 조견표',
    description: '메뉴 가격 12,000원부터 35,000원까지 배민 상생요금제 1구간(7.8%+3,400원), 쿠팡이츠 스마트요금제(9.8%+2,900원), 쿠폰 유무별 1주문당 실제 남는 돈과 월 1,040건 판매 시 통장 실수령액을 비교한 영수증 조견표입니다.',
    keywords: ['배민 수수료 순수익 표', '치킨 2만원 사장님 남는돈', '배달의민족 상생요금제 정산금 표', '쿠팡이츠 수수료 계산표', '배달 마진율 조견표'],
    calcHref: '/calculators/delivery-margin',
    calcLabel: '배달앱 순수익 · 목표 메뉴가 역산기 열기'
  },
  {
    slug: 'vat-income-tax-net-table',
    badge: '세무 · 실수령액 조견표',
    shortTitle: '연매출 3천만~10억 부가세 · 종소세 실수령액 표',
    title: '개인사업자 연매출 3,000만~10억 구간별 부가세 (간이·일반) · 종합소득세 · 월 실수령액 조견표',
    description: '개인사업자 연매출 3,000만 원부터 10억 원까지 16개 구간별 간이·일반과세 적용 여부, 신용카드 1.3% 세액공제(연 1,000만 원 한도) 반영 부가가치세, 종합소득세, 노란우산 절세액과 세후 월 실수령 순익을 정리한 조견표입니다.',
    keywords: ['개인사업자 매출별 세금 표', '연매출 1억 2억 3억 부가세 종소세', '간이과세 1억400만원 부가세 표', '사업자 연매출 실수령액 조견표', '노란우산 절세 금액 표'],
    calcHref: '/calculators/vat-income-tax',
    calcLabel: '부가세 · 종소세 · 노란우산 계산기 열기'
  },
  {
    slug: 'key-money-88-tax-net-table',
    badge: '상가 양도 · 폐업 조견표',
    shortTitle: '상가 권리금 500만~2억 세금(8.8%) 실입금액 표',
    title: '상가 권리금 500만~2억 구간별 기타소득세 (8.8% 원천징수) · 중개보수 차감 후 통장 실입금액 조견표',
    description: '상가 점포 권리금 500만 원부터 2억 원까지 60% 의제 필요경비 공제 후 8.8% 기타소득세 원천징수 세액, 5월 종합소득세 합산 기준(권리금 750만 원 초과 시), 부동산 중개수수료 차감 후 실제 입금액을 계산한 조견표입니다.',
    keywords: ['권리금 세금 8.8% 계산표', '권리금 1000만원 2000만원 3000만원 세금', '상가 권리금 기타소득세 실수령액 표', '권리금 종합소득세 합산 기준', '점포 양도 실수령 조견표'],
    calcHref: '/calculators/store-exit-turnaround',
    calcLabel: '권리금 양도 vs 희망리턴 안전폐업 비교기 열기'
  }
];

function shareBarHtml(titleText) {
  return `<div class="card" style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;padding:14px 18px;margin:16px 0">
    <div style="font-size:14px;color:var(--text-2)">
      <strong style="color:var(--text)">사장님 단톡방 · 세무 메모 보관용:</strong> 현재 보고 계신 <span>${esc(titleText)}</span> 주소를 복사해 두실 수 있습니다.
    </div>
    <button type="button" class="btn btn-sm" id="bt-copy-table-link" aria-label="현재 조견표 페이지 링크 복사">${icon('share', 15)} 이 조견표 링크 복사</button>
  </div>
  <script>
  (function(){
    var btn = document.getElementById('bt-copy-table-link');
    if (!btn) return;
    btn.addEventListener('click', function(){
      var url = window.location.href;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url);
      }
      btn.textContent = '링크 복사 완료! 바로 붙여넣으세요';
      try {
        fetch('/api/biz/collect', {
          method: 'POST',
          headers: {'Content-Type': 'application/json'},
          body: JSON.stringify({ type: 'share', action: 'copy_link', path: window.location.pathname })
        });
      } catch (_) {}
    });
  })();
  </script>`;
}

function otherTablesNav(currentSlug) {
  const others = LOOKUP_TABLES.filter((t) => t.slug !== currentSlug);
  return `<section class="sec">
    <div class="sec-head"><h2>함께 가장 많이 찾는 사업자 실수령 · 세금 조견표</h2><a href="/tables">전체 조견표 허브 →</a></div>
    <div class="why-grid">
      ${others.map((t) => `<a class="card" href="/tables/${esc(t.slug)}" style="display:block;text-decoration:none">
        <span class="pill">${esc(t.badge)}</span>
        <h3 style="margin:8px 0 6px;font-size:17px">${esc(t.shortTitle)}</h3>
        <p style="margin:0;font-size:13.5px;color:var(--text-2)">${esc(t.description.slice(0, 82))}…</p>
      </a>`).join('')}
    </div>
  </section>`;
}

/* 1. 2027 시급 10,700원 알바 근무시간별 월급·주휴·퇴직금 조견표 */
function buildPartTime2027Body(meta) {
  const hoursList = [10, 12, 14, 14.5, 15, 16, 18, 20, 22, 24, 25, 28, 30, 32, 35, 36, 40];
  const rows = hoursList.map((h) => {
    const m = E.staffMonthly(10700, h, true, 2027);
    const s = E.severance({ year: 2027, wage: 10700, hours: h, months: 12, size5: 0, exact365: 1, staffCount: 1 });
    return { h, m, s };
  });
  const r145 = rows.find((x) => x.h === 14.5);
  const r150 = rows.find((x) => x.h === 15);
  const annualGap = Math.round(r150.s.cliff30MinAnnualGapKRW);

  const faq = [
    {
      q: '2027년 최저시급 10,700원일 때 주 14.5시간과 주 15시간 알바의 1년 총 인건비 차이는 얼마인가요?',
      a: `주 14.5시간 근무자는 주휴수당과 퇴직금, 국민연금·건강보험 사업주 부담이 발생하지 않아 1년 총 부담이 약 ${won(r145.s.annual145KRW)}입니다. 반면 주 15시간 근무자는 주휴수당(20%)과 4대보험(11.15%), 1년 퇴직금(${won(r150.s.sevLegalKRW)})이 동시에 발생해 1년 총 부담이 약 ${won(r150.s.annual150KRW)}으로 주 30분 차이만으로 연간 ${won(annualGap)}이 늘어납니다.`
    },
    {
      q: '상시 근로자 5인 미만 매장도 주 15시간 이상 1년 일한 알바에게 퇴직금을 줘야 하나요?',
      a: '네. 근로자퇴직급여 보장법상 퇴직금은 상시 근로자 1인 이상 모든 사업장에 100% 의무 적용됩니다. 다만 연차유급휴가 및 미사용 연차수당(근로기준법 제60조)은 상시 5인 미만 사업장에 법적으로 적용되지 않아 0원입니다.'
    },
    {
      q: '월급에 퇴직금을 매달 나눠서 미리 주기로 합의하면 퇴사할 때 안 줘도 되나요?',
      a: '아니요. 대법원 판례상 재직 중 매월 급여에 퇴직금 명목으로 분할 지급한 약정은 무효입니다. 퇴사 시 법정 퇴직금을 전액 다시 지급해야 하므로 반드시 사장님 별도 통장에 매달 퇴직적립액만 따로 모아두셔야 합니다.'
    }
  ];

  const out = `
  <div class="kpi-grid tnum" style="margin:18px 0">
    <div><span>2027 확정 최저시급</span><strong>10,700원<small>전년 대비 +3.7% 인상</small></strong></div>
    <div><span>주 15h↑ 실질 시급 <b class="nw" style="font-weight:600">(주휴·보험)</b></span><strong>14,271원<small>시간당 사업주 부담</small></strong></div>
    <div><span>14.5h → 15.0h 1년 총비용 격차</span><strong>+${won(annualGap)}<small>주 30분 차이 연간 절벽</small></strong></div>
    <div><span>주 40h 세전 월급 <b class="nw" style="font-weight:600">(4.345주)</b></span><strong>2,231,592원<small>209h 고시 2,236,300원</small></strong></div>
  </div>
  ${shareBarHtml(meta.shortTitle)}
  <section class="sec">
    <div class="sec-head">
      <h2>주 10시간 ~ 40시간 월급 · 주휴수당 · 4대보험 · 1년 퇴직금 원 단위 조견표</h2>
      <a class="btn btn-primary btn-sm" href="${esc(meta.calcHref)}">${esc(meta.calcLabel)} →</a>
    </div>
    <p class="sec-desc">2027년 1월 1일 시행 최저시급 10,700원 · 상시 5인 미만 매장(연차 면제) · 만 1년(365일) 개근 기준입니다. 행 우측 버튼을 누르면 해당 근무시간이 시뮬레이터에 바로 입력됩니다.</p>
    <div class="table-scroll">
      <table class="rate-board tnum" aria-label="2027 시급 10,700원 근무시간별 월급 주휴수당 퇴직금 조견표">
        <thead>
          <tr>
            <th>주 근무시간</th>
            <th>월 주휴수당</th>
            <th>세전 월 급여</th>
            <th>사업주 4대보험</th>
            <th>1년 법정 퇴직금</th>
            <th>월별 퇴직적립액</th>
            <th>실질 시급(퇴직포함)</th>
            <th>정밀 대입</th>
          </tr>
        </thead>
        <tbody>
          ${rows.map(({ h, m, s }) => {
            const isCliff = h === 14.5 || h === 15;
            const rowStyle = h === 15 ? ' style="background:rgba(239,68,68,0.07)"' : (h === 14.5 ? ' style="background:rgba(16,185,129,0.07)"' : '');
            return `<tr${rowStyle}>
              <td><strong>주 ${h}시간</strong>${h === 14.5 ? ' <span class="pill">절벽 직전</span>' : (h === 15 ? ' <span class="pill">주휴·퇴직 발생</span>' : '')}</td>
              <td>${h >= 15 ? won(m.holiday) : '0원 (미발생)'}</td>
              <td><strong>${won(m.pay)}</strong></td>
              <td>${won(m.ins)}</td>
              <td>${s.sevEligible ? '<strong>' + won(s.sevLegalKRW) + '</strong>' : '0원 (미발생)'}</td>
              <td>${s.sevEligible ? won(s.monthlyReservePerStaffKRW) + '/월' : '0원'}</td>
              <td>${isCliff ? '<strong>' + won(s.realHourlyCostKRW) + '</strong>' : won(s.realHourlyCostKRW)}</td>
              <td><a class="btn btn-sm" href="/calculators/severance-annual-leave?year=2027&amp;wage=10700&amp;hours=${h}&amp;months=12&amp;size5=0&amp;staffCount=1">계산 →</a></td>
            </tr>`;
          }).join('')}
        </tbody>
      </table>
    </div>
    <p class="footnote-meta">※ 월 환산 주수 4.345주(365÷7÷12) 기준 · 주 15시간 미만은 고용·국민·건강 제외 산재보험(0.9%)만 반영 · 1년 퇴직금은 근로기준법 제2조 제2항 통상임금 하한 보호 조항 자동 반영.</p>
  </section>
  <section class="sec prose">
    <h2>2027 알바 근무시간 설계 핵심 판독법 — 왜 주 14.5시간과 15시간에서 396만 원이 갈릴까?</h2>
    <p>매장 시간표를 짤 때 시급 액면가(10,700원)만 곱해서 인건비 예산을 세우면 연말 정산 시 큰 현금 누수가 발생합니다. 근로기준법 제18조 제3항과 제55조에 따라 4주 평균 1주 소정근로시간이 <strong>15시간 미만인 초단시간 근로자</strong>에게는 주휴수당과 법정 퇴직금(근로자퇴직급여 보장법), 국민연금·건강보험 직장가입 의무가 적용되지 않습니다. 반면 주 15시간이 되는 순간 ① 유급 주휴수당(소정근로시간의 20%, 시간당 +2,140원), ② 국민연금(사업주 5.0%)·건강·장기요양·고용·산재보험 합계 약 11.15%(시간당 +1,431원), ③ 1년 이상 근속 시 30일분 법정 퇴직금이 한꺼번에 결합됩니다.</p>
    <p>특히 단시간 시급제 근로자의 퇴직금을 계산할 때 흔히 범하는 실수가 ‘퇴직 직전 3개월 총급여 ÷ 91일’의 평균임금 공식만 적용하는 것입니다. 주 20시간 근무자의 경우 1일 평균임금보다 <strong>1일 통상임금(4시간 × 10,700원 = 42,800원)</strong>이 더 높게 산출되는데, 근로기준법 제2조 제2항에 따라 평균임금이 통상임금보다 적으면 반드시 통상임금을 퇴직금 산정 기준으로 삼아야 합니다. 위 조견표의 모든 퇴직금과 월 적립액은 이 통상임금 하한 보호 조항을 원 단위까지 반영해 계산한 확정 수치입니다.</p>
    <h3>시간표 편성 및 근로계약서 작성 시 3대 실무 점검 사항</h3>
    <ul>
      <li><strong>퇴직금 월급 분할 지급 약정 금지:</strong> 매달 급여에 퇴직금 명목으로 8.33%를 얹어 주더라도 대법원 판례상 퇴직금 지급으로서의 효력이 인정되지 않으므로, 퇴직적립액은 반드시 사업주 명의의 별도 예비비 계좌에 모아두어야 합니다.</li>
      <li><strong>상시 5인 미만 vs 5인 이상 연차 구분:</strong> 상시 근로자 5인 미만 매장은 미사용 연차수당 지급 의무가 면제(0원)되지만, 5인 이상 매장은 만 1년(365일) 근무 후 퇴사 시 최대 11일분, 366일 이상 근무 시 추가로 15일분이 발생하므로 상단 계산기에서 사업장 규모를 전환해 확인하시기 바랍니다.</li>
      <li><strong>심층 바이블 함께 읽기:</strong> <a href="/bible/part-time-severance-annual-leave-5under">5인 미만 매장 알바 퇴직금 vs 연차수당 완벽 정리</a> · <a href="/bible/weekly-holiday-pay-15-hours">주휴수당 15시간 절벽과 피크타임 교대 시간표 설계법</a></li>
    </ul>
  </section>
  ${faqHtml(faq, '2027 시급 · 주휴수당 · 퇴직금 조견표 핵심 Q&A')}`;
  return { html: out, faq };
}

/* 2. 배민·쿠팡이츠 메뉴 가격별 진짜 1주문 순수익 조견표 */
function buildDeliveryNetBody(meta) {
  const prices = [12000, 14000, 15000, 16000, 18000, 19000, 20000, 22000, 23000, 25000, 28000, 30000, 32000, 35000];
  const rows = prices.map((price) => {
    const cost = Math.round(price * 0.35);
    const bNoPromo = E.delivery({ plan: 'baemin-78', price, cost, promo: 0, card: 3, vat: 1, orders: 40, days: 26, fixed: 2300000 });
    const bWith2k = E.delivery({ plan: 'baemin-78', price, cost, promo: 2000, card: 3, vat: 1, orders: 40, days: 26, fixed: 2300000 });
    const cpWith2k = E.delivery({ plan: 'coupang-98', price, cost, promo: 2000, card: 3, vat: 1 });
    return { price, cost, bNoPromo, bWith2k, cpWith2k };
  });
  const r20 = rows.find((x) => x.price === 20000);

  const faq = [
    {
      q: '배달앱에서 20,000원짜리 치킨 1마리를 팔면 사장님 통장에 실제로 얼마가 남나요?',
      a: `식자재·포장 원가 7,000원(35%), 상생요금제 1구간 중개수수료 7.8%(1,560원), 결제수수료 3%(600원), 업주 부담 배달비 3,400원, 부가세 매출세액(1,818원)을 빼면 쿠폰이 없을 때 ${won(r20.bNoPromo.net)}, 2,000원 할인쿠폰·광고 적용 시 ${won(r20.bWith2k.net)}(순마진율 ${r20.bWith2k.margin.toFixed(1)}%)이 남습니다. 하루 40마리씩 월 2,080만 원을 팔아도 매장 월세·공과금 230만 원을 빼면 월 실수령은 약 ${won(r20.bWith2k.monthlyNet)} 수준입니다.`
    },
    {
      q: '배달 주문 대신 포장(픽업) 주문에 2,000원 할인을 해주면 손해 아닌가요?',
      a: '손해가 아니라 오히려 이익이 늘어납니다. 업주 부담 라이더 배달비(2,900~3,400원)가 0원이 되기 때문에 고객에게 2,000원 포장 혜택을 드려도 건당 남는 순수익이 배달 정가 판매보다 약 1,400원 더 높습니다.'
    },
    {
      q: '낮은 객단가(12,000~15,000원) 메뉴가 배달앱에서 적자가 나는 이유는 무엇인가요?',
      a: '중개수수료(7.8~9.8%)는 비율로 빠지지만 업주 부담 배달비(2,900~3,400원)는 정액으로 차감되기 때문입니다. 14,000원 메뉴는 배달비 하나만으로 매출의 24%가 사라지므로 사이드 구성을 묶어 최소 주문 객단가를 20,000~23,000원 이상으로 설계해야 합니다.'
    }
  ];

  const out = `
  <div class="kpi-grid tnum" style="margin:18px 0">
    <div><span>20,000원 메뉴 <b class="nw" style="font-weight:600">(쿠폰 0원)</b></span><strong>건당 ${won(r20.bNoPromo.net)}<small>순마진율 ${r20.bNoPromo.margin.toFixed(1)}%</small></strong></div>
    <div><span>20,000원 메뉴 <b class="nw" style="font-weight:600">(2천원 쿠폰)</b></span><strong>건당 ${won(r20.bWith2k.net)}<small>순마진율 ${r20.bWith2k.margin.toFixed(1)}%</small></strong></div>
    <div><span>배민 1구간 차감 <b class="nw" style="font-weight:600">(2만원 기준)</b></span><strong>5,560원<small>수수료 2,160 + 배달비 3,400</small></strong></div>
    <div><span>하루 40건 <b class="nw" style="font-weight:600">(고정비 230만 차감)</b></span><strong>${won(r20.bWith2k.monthlyNet)}<small>월 추정 실수령 순익</small></strong></div>
  </div>
  ${shareBarHtml(meta.shortTitle)}
  <section class="sec">
    <div class="sec-head">
      <h2>메뉴 판매가별(1.2만 ~ 3.5만) 배달앱 수수료 · 배달비 차감 후 실수령 조견표</h2>
      <a class="btn btn-primary btn-sm" href="${esc(meta.calcHref)}">${esc(meta.calcLabel)} →</a>
    </div>
    <p class="sec-desc">식자재·포장 원가율 35%, 결제수수료 3.0%, 부가세(1/11) 반영 기준입니다. 배민 1구간(중개 7.8% + 배달비 3,400원)과 쿠팡이츠(중개 9.8% + 배달비 2,900원)의 건당 순수익을 나란히 비교했습니다.</p>
    <div class="table-scroll">
      <table class="rate-board tnum" aria-label="배달앱 메뉴 가격별 수수료 차감 후 순수익 조견표">
        <thead>
          <tr>
            <th>메뉴 판매가</th>
            <th>식자재·포장(35%)</th>
            <th>중개+결제+부가세</th>
            <th>배민 1구간 (쿠폰 0원)</th>
            <th>배민 1구간 (쿠폰 2천원)</th>
            <th>쿠팡이츠 (쿠폰 2천원)</th>
            <th>하루 40건 월순익(고정비 230만)</th>
            <th>내 원가 대입</th>
          </tr>
        </thead>
        <tbody>
          ${rows.map(({ price, cost, bNoPromo, bWith2k, cpWith2k }) => {
            const hl = price === 20000 ? ' style="background:rgba(37,99,235,0.08)"' : '';
            const feeVat = Math.round(bWith2k.commission + bWith2k.cardFee + bWith2k.vat);
            return `<tr${hl}>
              <td><strong>${won(price)}</strong>${price === 20000 ? ' <span class="pill">대표 치킨값</span>' : ''}</td>
              <td>−${won(cost)}</td>
              <td>−${won(feeVat)}</td>
              <td><strong>${won(bNoPromo.net)}</strong> (${bNoPromo.margin.toFixed(1)}%)</td>
              <td><strong>${won(bWith2k.net)}</strong> (${bWith2k.margin.toFixed(1)}%)</td>
              <td>${won(cpWith2k.net)} (${cpWith2k.margin.toFixed(1)}%)</td>
              <td>${bWith2k.monthlyNet >= 0 ? won(bWith2k.monthlyNet) : '적자 ' + won(Math.abs(bWith2k.monthlyNet))}</td>
              <td><a class="btn btn-sm" href="/calculators/delivery-margin?plan=baemin-78&amp;price=${price}&amp;cost=${cost}&amp;promo=2000&amp;orders=40&amp;days=26&amp;fixed=2300000">역산 →</a></td>
            </tr>`;
          }).join('')}
        </tbody>
      </table>
    </div>
    <p class="footnote-meta">※ 일반과세자 기준 매출부가세(판매가÷11) 예수금 선차감 반영 · 1월·7월 부가세 확정신고 시 매입세액공제 및 의제매입세액공제(9/109)·카드발행공제(1.3%) 환급분은 아래 2단계 정산 해설을 참고하세요.</p>
  </section>
  <section class="sec prose">
    <h2>배달앱 20,000원 치킨 영수증 정밀 해부 — 매출부가세 예수금(3,622원) vs 매입공제 정산 후(4,481원)</h2>
    <p>외식업 현장에서 “배달 매출은 월 2,000만 원이 넘는데 왜 통장에 돈이 남지 않는가”를 정확히 진단하려면 <strong>주문 즉시 빠져나가는 현금흐름(1단계)</strong>과 <strong>반기별 부가가치세 확정신고 정산(2단계)</strong>을 구분해서 읽어야 합니다. 판매가 20,000원 메뉴(식자재·포장박스 원가 7,000원, 상생요금제 1구간 중개수수료 7.8% = 1,560원, 결제수수료 3.0% = 600원, 업주 부담 배달비 3,400원, 가게부담 쿠폰·노출비 2,000원)의 경우, 고객 결제액에 포함된 매출부가세(20,000원 ÷ 11 = 1,818원)를 세금 통장에 먼저 떼어두는 보수적 예수금 기준으로 건당 <strong>3,622원(순마진율 18.1%)</strong>이 남습니다.</p>
    <p>여기에 실제 세무 정산 디테일을 더하면 두 가지 상반된 항목이 상계됩니다. 첫째, 배달 플랫폼은 정산 입금 시 중개·결제수수료와 배달비 합계(5,560원)에 대한 <strong>부가세 10%(556원)를 추가로 원천 차감</strong>하고 입금합니다. 둘째, 사업자는 1월·7월 부가세 신고 때 그 수수료·배달비 매입세액(556원)과 식용유·포장박스 과세 매입세액(약 227원), 생닭·치킨무 등 면세 농축산물 <strong>의제매입세액공제(음식점 9/109, 약 372원)</strong>, 그리고 연 공급가액 10억 원 이하 개인사업자에게 적용되는 <strong>신용카드 발행세액공제(결제액의 1.3% = 260원, 연 1,000만 원 한도)</strong>를 공제받습니다. 이 공제를 누락 없이 모두 챙기면 실제 세무서에 추가 납부하는 순부가세는 약 403원으로 줄어들어, 건당 최종 세후 순익은 <strong>약 4,481원(쿠폰 미사용 시 약 6,481원)</strong>까지 방어할 수 있습니다.</p>
    <h3>배달 마진율을 18%에서 26% 이상으로 끌어올리는 3가지 실전 공식</h3>
    <ul>
      <li><strong>정액 배달비 희석을 위한 최소 객단가 설계:</strong> 업주 부담 배달비(2,900~3,400원)는 메뉴 가격과 무관하게 정액으로 빠지므로, 15,000원 이하 단품 주문 비중이 높으면 팔수록 적자가 누적됩니다. 사이드·음료 세트 구성으로 평균 주문 단가를 23,000~25,000원 구간으로 올리면 배달비 비중이 17%에서 13% 이하로 떨어집니다.</li>
      <li><strong>포장(픽업) 전용 혜택 전환:</strong> 포장 주문에 2,000원 즉시 혜택을 제공하더라도 라이더 배달비 3,400원이 전액 절감되므로 배달 정가 판매보다 건당 약 1,400원의 순이익이 더 남습니다.</li>
      <li><strong>심층 바이블 함께 읽기:</strong> <a href="/bible/baemin-sangsaeng-fee-2026">배민 상생요금제 구간별 수수료 완벽 비교</a> · <a href="/bible/delivery-menu-price-formula">목표 순마진율을 지키는 배달 메뉴 가격 역산 공식</a> · <a href="/bible/january-vat-filing-mistakes-checklist">1월 부가세 신고 전 카드 1.3% · 의제매입 9/109 체크리스트</a></li>
    </ul>
  </section>
  ${faqHtml(faq, '배달앱 수수료 · 메뉴 가격별 순수익 조견표 핵심 Q&A')}`;
  return { html: out, faq };
}

/* 3. 개인사업자 연매출 구간별 부가세·종소세·실수령 조견표 */
function buildVatIncomeBody(meta) {
  const salesTiersMan = [3000, 4500, 4800, 6000, 8000, 9600, 10000, 10400, 12000, 15000, 20000, 25000, 30000, 50000, 70000, 100000];
  const rows = salesTiersMan.map((sales) => {
    const labor = Math.round(sales * 0.25);
    const r = E.vatIncome({ ind: 'food', regime: 'auto', sales, buy: 38, labor, cardpct: 90, deps: 1, umb: 50 });
    return { sales, labor, r };
  });

  const faq = [
    {
      q: '연 매출 1억 원과 1억 400만 원 사이에서 왜 세후 실수령액이 갑자기 역전되나요?',
      a: '직전 연도 공급대가 1억 400만 원 미만까지는 간이과세(음식점 부가가치율 15% → 매출의 1.5%에서 카드발행 세액공제 1.3% 차감 시 실효 부가세 거의 0원)가 적용되지만, 1억 400만 원 이상부터 일반과세자로 전환되어 매출세액 10%에서 과세 매입세액만 공제한 부가가치세를 납부하기 때문입니다.'
    },
    {
      q: '신용카드 매출전표 발행세액공제(1.3%) 연간 1,000만 원 한도는 언제까지 유지되나요?',
      a: '음식·숙박·소매 등 영수증 발급 대상 개인사업자(직전 연도 공급가액 10억 원 이하)에게 결제금액의 1.3%를 연간 최대 1,000만 원까지 부가세에서 빼주는 특례와 면세 농축수산물 의제매입세액공제(음식점 9/109) 특례는 국회 세법 개정을 통해 일몰이 연장되어 계속 적용됩니다.'
    },
    {
      q: '노란우산공제 월 50만 원(연 600만 원) 납입 시 실제 줄어드는 종합소득세는 얼마인가요?',
      a: '사업소득금액 4,000만 원 이하 구간에서는 연 최대 600만 원까지 소득공제되어 세율 16.5%(지방세 포함) 기준 연 최대 99만 원을 절세하며, 사업소득 4,000만~6,000만 원(한도 500만 원, 세율 26.4%) 구간에서는 연 최대 132만 원의 세금이 직접 줄어듭니다.'
    }
  ];

  const out = `
  <div class="kpi-grid tnum" style="margin:18px 0">
    <div><span>간이과세 부가세 납부면제 선</span><strong>연 매출 4,800만원 미만</strong></div>
    <div><span>간이 → 일반과세 전환 기준선</span><strong>연 매출 1억 400만원 이상</strong></div>
    <div><span>카드발행 세액공제 (1.3%)</span><strong>연 최대 1,000만원 한도</strong></div>
    <div><span>노란우산 소득공제 최대 한도</span><strong>연 최대 600만원 공제</strong></div>
  </div>
  ${shareBarHtml(meta.shortTitle)}
  <section class="sec">
    <div class="sec-head">
      <h2>연매출 3,000만 ~ 10억 구간별 부가세 · 종소세 · 세후 월 실수령액 조견표</h2>
      <a class="btn btn-primary btn-sm" href="${esc(meta.calcHref)}">${esc(meta.calcLabel)} →</a>
    </div>
    <p class="sec-desc">외식·소매업 표준 구조(과세 매입원가 38%, 인건비·임차료 등 필요경비 25%, 카드매출 비중 90%, 본인 1인 공제, 노란우산 월 50만 원 납입) 기준입니다.</p>
    <div class="table-scroll">
      <table class="rate-board tnum" aria-label="개인사업자 연매출 구간별 부가세 종합소득세 월 실수령액 조견표">
        <thead>
          <tr>
            <th>연 매출 (월평균)</th>
            <th>적용 과세유형</th>
            <th>연 부가가치세</th>
            <th>종합소득세+지방세</th>
            <th>노란우산 절세액</th>
            <th>세후 월 실수령 순익</th>
            <th>내 경비 대입</th>
          </tr>
        </thead>
        <tbody>
          ${rows.map(({ sales, labor, r }) => {
            const isCliff = sales === 4800 || sales === 10400;
            const hl = sales === 10400 ? ' style="background:rgba(239,68,68,0.07)"' : (sales === 10000 ? ' style="background:rgba(16,185,129,0.07)"' : '');
            const salesLabel = sales >= 10000
              ? (sales % 10000 === 0 ? (sales / 10000) + '억원' : Math.floor(sales / 10000) + '억 ' + (sales % 10000).toLocaleString('ko-KR') + '만원')
              : man(sales);
            const regimeBadge = r.vatExempt ? '간이 (납부면제)' : (r.effectiveRegime === 'simplified' ? '간이과세 (15%)' : '일반과세 (10%)');
            return `<tr${hl}>
              <td><strong>${salesLabel}</strong> <small style="color:var(--text-3)">(월 ${man(Math.round(sales / 12))})</small>${isCliff ? ' <span class="pill">기준선</span>' : ''}</td>
              <td>${regimeBadge}</td>
              <td>${won(r.actualVatPayable)}</td>
              <td>${won(r.totalIncomeTax)}</td>
              <td>−${won(r.umbTaxSaved)}</td>
              <td><strong>${won(r.cashNetMonthly)}/월</strong></td>
              <td><a class="btn btn-sm" href="/calculators/vat-income-tax?ind=food&amp;sales=${sales}&amp;buy=38&amp;labor=${labor}&amp;cardpct=90&amp;deps=1&amp;umb=50">계산 →</a></td>
            </tr>`;
          }).join('')}
        </tbody>
      </table>
    </div>
    <p class="footnote-meta">※ 부동산임대업·전문직 및 간이과세 배제 지역/업종은 매출과 무관하게 일반과세가 적용됩니다 · 실제 세액은 면세 매입 비중과 부양가족 공제에 따라 달라집니다.</p>
  </section>
  <section class="sec prose">
    <h2>연매출 구간별 세금 역전(절벽) 해부 — 4,800만 원 · 1억 400만 원 · 노란우산 절세 전략</h2>
    <p>개인사업자의 연간 세후 실수령액은 매출에 비례해 매끄럽게 올라가지 않고 두 번의 법정 기준선에서 계단식 절벽이 나타납니다. 첫 번째 기준선은 <strong>연 환산 공급대가 4,800만 원</strong>으로, 이 금액 미만인 간이과세자는 부가가치세 납부 의무가 전액 면제(0원)됩니다. 두 번째이자 가장 큰 충격 구간은 <strong>연 공급대가 1억 400만 원</strong>입니다. 직전 연도 매출이 1억 400만 원 미만인 외식·소매 간이과세자는 업종별 부가가치율 15%(매출의 1.5%)만 부가세로 산출된 뒤 신용카드 발행세액공제(1.3%)를 빼면 실제 납부 부가세가 연 10만~20만 원대에 불과하지만, 1억 400만 원을 넘는 순간 다음 해 7월 1일부터 일반과세자(10% 세율)로 자동 전환되어 부가세 부담이 수백만 원 단위로 급증합니다.</p>
    <p>따라서 연 매출 9,800만~1억 1,500만 원 경계선에 있는 매장은 무리한 저마진 매출 볼륨 확대보다 메뉴 마진율 개선과 적격증빙(세금계산서·사업자 신용카드·현금영수증) 수취율 점검이 훨씬 중요합니다. 일반과세 전환 이후에는 인테리어·집기 매입세액 환급과 사업용 고정비(임차료·공과금·포장재·플랫폼 수수료) 세금계산서 누락 방지, 그리고 종합소득세 과세표준 구간(15% → 24% → 35%)을 한 단계 낮춰주는 노란우산공제 납입 한도(사업소득 4,000만 원 이하 연 600만 원, 6,000만 원 이하 연 500만 원) 활용이 세후 실수령액을 좌우합니다.</p>
    <h3>부가세 · 종합소득세 신고 전 대표자 필수 점검 3원칙</h3>
    <ul>
      <li><strong>사업용 신용카드 · 한전/도시가스 사업자 명의 전환:</strong> 홈택스에 사업용 카드를 등록하지 않거나 전기·가스·통신요금을 개인 명의로 두면 일반과세 매입세액(10%) 공제를 한 푼도 받지 못합니다.</li>
      <li><strong>인건비 원천세 신고와 필요경비 인정:</strong> 단기 아르바이트 급여라도 원천징수이행상황신고 및 지급명세서를 제출해야 5월 종합소득세에서 100% 인건비 경비로 인정되어 16.5~26.4%의 소득세 폭탄을 막을 수 있습니다.</li>
      <li><strong>심층 바이블 함께 읽기:</strong> <a href="/bible/simplified-vs-general-vat">간이과세 1억 400만 원 기준과 일반과세 유불리 정밀 비교</a> · <a href="/bible/january-vat-filing-mistakes-checklist">1월 부가가치세 확정신고 실수 방지 체크리스트</a></li>
    </ul>
  </section>
  ${faqHtml(faq, '개인사업자 연매출별 부가세 · 종소세 조견표 핵심 Q&A')}`;
  return { html: out, faq };
}

/* 4. 상가 권리금 구간별 8.8% 원천징수 세금 & 통장 실입금액 조견표 */
function buildKeyMoneyBody(meta) {
  const tiersMan = [500, 750, 1000, 1500, 2000, 2500, 3000, 4000, 5000, 6000, 8000, 10000, 15000, 20000];
  const rows = tiersMan.map((k) => {
    const r = E.storeExit({ monthlyLoss: 200, pyeong: 20, demoSupply: 700, hopeEligible: 1, keyMoney: k, transferWait: 2, brokerPct: 5, guarLoan: 3000, umbrella: 1000 });
    const taxable40 = k * 10000 * 0.4;
    return { k, r, taxable40 };
  });

  const faq = [
    {
      q: '상가 권리금 세금이 왜 22%가 아니라 8.8%인가요?',
      a: '점포 임차권·영업권 양도 권리금은 소득세법상 기타소득에 해당하여 별도 영수증이 없어도 권리금 총액의 60%를 필요경비로 자동 공제해 줍니다. 남은 40% 과세대상 금액에 기타소득 원천징수 세율 22%(소득세 20% + 지방소득세 2%)를 곱하므로 총액 대비 8.8%(0.4 × 22%)를 양수인이 원천징수합니다.'
    },
    {
      q: '권리금 얼마부터 내년 5월 종합소득세에 합산 신고해야 하나요?',
      a: '기타소득금액(60% 필요경비를 뺀 나머지 40% 금액)이 연 300만 원을 초과하면 5월 종합소득세 합산 신고 대상입니다. 역산하면 권리금 총액 750만 원 이하(750만 × 40% = 300만 원)는 8.8% 원천징수만으로 분리과세 종결 선택이 가능하고, 750만 원 초과 시에는 타 사업·근로소득과 합산 정산합니다.'
    },
    {
      q: '적자 매장에서 권리금 1,000만 원을 받으려고 4개월 기다리는 게 유리할까요, 즉시 안전폐업이 유리할까요?',
      a: '월 적자가 250만 원이라면 4개월 양도 대기 동안 1,000만 원의 영업적자가 누적되는 반면, 권리금 1,000만 원에서 8.8% 세금(88만 원)과 중개보수(50만 원)를 빼면 실수령이 862만 원뿐이라 오히려 손해입니다. 대기 기간 적자와 희망리턴 철거지원금(최대 600만 원)을 함께 비교해야 합니다.'
    }
  ];

  const out = `
  <div class="kpi-grid tnum" style="margin:18px 0">
    <div><span>권리금 의제 필요경비율</span><strong>총액의 60% 자동 공제</strong></div>
    <div><span>양수인 원천징수 실효세율</span><strong>권리금 총액의 8.8%</strong></div>
    <div><span>분리과세 종결 가능 상한</span><strong>권리금 750만원 이하</strong></div>
    <div><span>희망리턴 철거비 국비 상한</span><strong>공급가 최대 600만원</strong></div>
  </div>
  ${shareBarHtml(meta.shortTitle)}
  <section class="sec">
    <div class="sec-head">
      <h2>권리금 500만 ~ 2억 구간별 기타소득세(8.8%) · 복비 차감 후 실입금액 조견표</h2>
      <a class="btn btn-primary btn-sm" href="${esc(meta.calcHref)}">${esc(meta.calcLabel)} →</a>
    </div>
    <p class="sec-desc">60% 필요경비 공제 후 8.8% 원천징수 세액과 통상 권리금 중개수수료(5%, VAT 별도 약정 전 표준치)를 차감한 양도인 통장 실입금액입니다.</p>
    <div class="table-scroll">
      <table class="rate-board tnum" aria-label="상가 권리금 구간별 8.8% 기타소득세 및 실수령액 조견표">
        <thead>
          <tr>
            <th>양도 권리금 총액</th>
            <th>과세대상 소득(40%)</th>
            <th>8.8% 원천징수 세액</th>
            <th>5월 종소세 합산 여부</th>
            <th>중개수수료(5% 기준)</th>
            <th>양도인 통장 실입금액</th>
            <th>폐업 대비 손익</th>
          </tr>
        </thead>
        <tbody>
          ${rows.map(({ k, r, taxable40 }) => {
            const label = k >= 10000 ? (k / 10000) + '억원' : man(k);
            const hl = k === 750 ? ' style="background:rgba(16,185,129,0.07)"' : (k === 3000 ? ' style="background:rgba(37,99,235,0.08)"' : '');
            return `<tr${hl}>
              <td><strong>${label}</strong>${k === 750 ? ' <span class="pill">분리과세 상한</span>' : ''}</td>
              <td>${won(taxable40)}</td>
              <td>−${won(r.keyTaxWithheldKRW)}</td>
              <td>${r.keySeparateTaxOk ? '분리과세 선택 가능' : '5월 종소세 합산'}</td>
              <td>−${won(r.brokerFeeKRW)}</td>
              <td><strong>${won(r.netKeyMoneyKRW)}</strong></td>
              <td><a class="btn btn-sm" href="/calculators/store-exit-turnaround?keyMoney=${k}&amp;monthlyLoss=250&amp;transferWait=3">비교 →</a></td>
            </tr>`;
          }).join('')}
        </tbody>
      </table>
    </div>
    <p class="footnote-meta">※ 권리금 세금계산서(부가세 10% 별도 수수) 발행 시 부가가치세는 양수인이 부담·환급받으며, 원천징수 8.8%는 공급가액(권리금 원금) 기준으로 계산합니다.</p>
  </section>
  <section class="sec prose">
    <h2>상가 권리금 양도 세무 &amp; 적자 매장 손익분기 퇴로 판독 가이드</h2>
    <p>점포 영업권과 시설·바닥 권리금을 양도할 때 많은 사장님이 “권리금은 현금으로 주고받으니 세금이 없다”고 오해하거나 반대로 “세금으로 22%나 떼인다”고 잘못 알고 계십니다. 실제로는 양수인이 권리금을 비용(무형자산 감가상각비)으로 경비 처리하기 위해 기타소득 원천징수 신고를 하는 것이 표준 실무입니다. 이때 소득세법 제21조 및 동법 시행령 제87조에 따라 별도 지출 영수증이 없더라도 <strong>권리금 총액의 60%가 필요경비로 자동 인정</strong>되고, 나머지 40%에 대해서만 22%(기타소득세 20% + 지방소득세 2%)를 원천징수하므로 양도 시점 실효 원천징수 세율은 정확히 <strong>8.8%</strong>가 됩니다.</p>
    <p>주의할 점은 다음 해 5월 종합소득세 정산입니다. 권리금 총액이 <strong>750만 원 이하</strong>(60% 경비 차감 후 기타소득금액 300만 원 이하)라면 8.8% 원천징수로 납세 의무를 끝내는 분리과세를 선택할 수 있지만, 권리금이 750만 원을 초과하면 해당 연도의 사업소득·근로소득과 합산하여 6.6%~49.5%의 종합소득세 누진세율로 재정산합니다. 만약 폐업 연도에 영업 적자(결손금)가 컸거나 다른 소득이 적다면 종합소득세 신고 시 기납부한 8.8% 원천징수 세액의 상당 부분을 오히려 환급받을 수도 있습니다.</p>
    <h3>권리금 양도 대기 vs 즉시 희망리턴 안전폐업 의사결정 체크포인트</h3>
    <ul>
      <li><strong>양도 대기 적자 함정 계산:</strong> 매달 250만 원씩 적자가 나는 매장이 권리금 1,500만 원을 받기 위해 5개월을 버티면 대기 손실만 1,250만 원이 누적되어, 세금(8.8%)과 중개보수를 뺀 권리금 실수령액(1,293만 원)이 사실상 모두 증발합니다.</li>
      <li><strong>희망리턴 철거비 600만 원 사전 승인 원칙:</strong> 권리금 매칭이 어려워 폐업을 선택할 때는 반드시 철거 공사를 시작하기 전에 소상공인24 희망리턴패키지 원스톱폐업지원을 신청해 현장 승인을 받아야 최대 600만 원(공급가 기준)을 보전받을 수 있습니다.</li>
      <li><strong>심층 바이블 함께 읽기:</strong> <a href="/bible/store-transfer-key-money-vs-closure-grant">가게 권리금 양도 vs 정부 철거지원금 안전폐업 손익분기 공식</a> · <a href="/bible/hope-return-package-closure">희망리턴패키지 철거비 600만 원 &amp; 지역신보 15년 분할상환 절차</a></li>
    </ul>
  </section>
  ${faqHtml(faq, '상가 권리금 8.8% 세금 · 양도 실수령 조견표 핵심 Q&A')}`;
  return { html: out, faq };
}

function tablesIndexView() {
  const crumbs = [{ name: '홈', path: '/' }, { name: '실수령 · 세금 · 수수료 조견표', path: '/tables' }];
  const body = `
<div class="container">
  ${breadcrumbHtml(crumbs)}
  <header class="page-head">
    <span class="eyebrow">${icon('layers', 16)} 슬라이더 조작 없이 1초 만에 확인하는 원 단위 확정 숫자표</span>
    <h1>사업자 실수령 · 세금 · 인건비 · 수수료 빠른 조견표</h1>
    <p class="lead">2027 시급 10,700원 근무시간별 월급·주휴·퇴직금 표부터 배민·쿠팡이츠 메뉴 가격별 순수익 표, 연매출 구간별 부가세·종소세 실수령액 표, 상가 권리금 8.8% 세금 실입금액 표까지 사장님이 가장 자주 검색하는 숫자 구간을 미리 계산해 정리했습니다.</p>
    ${freeOpenBanner('calc')}
    <p class="footnote-meta">※ 모든 표의 숫자는 부자생각 정밀 수식 엔진으로 실시간 연산되며, 각 행에서 내 매장 조건으로 바로 이어서 계산할 수 있습니다 · 검증일 ${facts.VERIFIED_AT}</p>
  </header>

  <section class="sec">
    <div class="sec-head"><h2>4대 핵심 숫자 조견표 바로 열람</h2></div>
    <div style="display:grid;gap:16px">
      ${LOOKUP_TABLES.map((t) => `
      <article class="card" style="display:flex;justify-content:space-between;align-items:center;gap:18px;flex-wrap:wrap">
        <div style="flex:1;min-width:260px">
          <span class="pill">${esc(t.badge)}</span>
          <h3 style="margin:8px 0 6px;font-size:19px"><a href="/tables/${esc(t.slug)}" style="text-decoration:none;color:inherit">${esc(t.title)}</a></h3>
          <p style="margin:0;font-size:14px;color:var(--text-2)">${esc(t.description)}</p>
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap">
          <a class="btn btn-primary" href="/tables/${esc(t.slug)}">조견표 전체 보기 →</a>
          <a class="btn" href="${esc(t.calcHref)}">계산기 열기</a>
        </div>
      </article>`).join('')}
    </div>
  </section>

  <section class="sec prose">
    <h2>왜 슬라이더 계산기 전에 ‘구간별 확정 조견표’를 먼저 확인해야 할까요?</h2>
    <p>대한민국 자영업 세법과 노동법, 플랫폼 수수료 체계는 비례 함수가 아니라 특정 숫자에서 세금과 인건비가 계단처럼 튀어 오르는 <strong>임계점(Threshold Cliff)</strong> 구조로 설계되어 있습니다. 알바 근무시간은 주 14.5시간에서 15.0시간이 되는 단 30분 차이로 주휴수당·4대보험·퇴직금이 동시 발생해 연간 약 396만 원의 격차가 생기고, 개인사업자 부가가치세는 연 매출 4,800만 원(납부면제 종료)과 1억 400만 원(간이→일반과세 전환)에서 세후 순익이 역전되며, 상가 권리금은 750만 원을 기준으로 분리과세 종결 여부가 갈립니다.</p>
    <p>부자생각 조견표 허브는 사장님이 계약서에 도장을 찍거나 메뉴 가격·근무시간표를 확정하기 전, 전체 구간의 흐름과 위험 절벽을 한눈에 조망할 수 있도록 법정 공식과 최신 부처 고시(` + facts.VERIFIED_AT + ` 검증)를 바탕으로 모든 구간을 사전 연산해 제공합니다. 표에서 내 매장이 위치한 구간을 확인한 뒤 우측 버튼을 누르면 10대 정밀 시뮬레이터로 값이 자동 연동되어 우리 가게 원가율·임대료·대출 조건에 맞춘 1원 단위 맞춤 설계가 가능합니다.</p>
  </section>
</div>`;

  const jsonld = [
    {
      '@context': 'https://schema.org',
      '@type': 'CollectionPage',
      name: '사업자 실수령 · 세금 · 인건비 · 수수료 빠른 조견표 허브',
      url: abs('/tables'),
      description: '2027 최저시급 알바 월급·퇴직금 조견표, 배달앱 메뉴 가격별 순수익 조견표, 연매출별 부가세·종소세 실수령액 조견표, 상가 권리금 8.8% 세금 실입금액 조견표.',
      publisher: { '@type': 'Organization', name: SITE.name, url: SITE.url },
      dateModified: facts.VERIFIED_AT
    },
    breadcrumbLd(crumbs)
  ];
  return { body, jsonld };
}

function tableDetailView(slug) {
  const meta = LOOKUP_TABLES.find((t) => t.slug === slug);
  if (!meta) return null;
  const crumbs = [
    { name: '홈', path: '/' },
    { name: '빠른 숫자 조견표', path: '/tables' },
    { name: meta.shortTitle, path: '/tables/' + meta.slug }
  ];

  let built = { html: '', faq: [] };
  if (slug === '2027-part-time-pay-severance-table') built = buildPartTime2027Body(meta);
  else if (slug === 'delivery-app-net-profit-table') built = buildDeliveryNetBody(meta);
  else if (slug === 'vat-income-tax-net-table') built = buildVatIncomeBody(meta);
  else if (slug === 'key-money-88-tax-net-table') built = buildKeyMoneyBody(meta);

  const body = `
<div class="container">
  ${breadcrumbHtml(crumbs)}
  <header class="page-head">
    <span class="eyebrow">${icon('layers', 16)} ${esc(meta.badge)} · 데이터 검증일 ${facts.VERIFIED_AT}</span>
    <h1>${esc(meta.title).replace(/\s*\(([^()]{1,16})\)/g, ' <span class="nw">($1)</span>')}</h1>
    <p class="lead">${esc(meta.description)}</p>
    ${freeOpenBanner('calc')}
  </header>
  ${built.html}
  ${otherTablesNav(slug)}
</div>`;

  const jsonld = [
    {
      '@context': 'https://schema.org',
      '@type': 'Dataset',
      name: meta.title,
      description: meta.description,
      url: abs('/tables/' + meta.slug),
      keywords: meta.keywords,
      license: 'https://creativecommons.org/licenses/by/4.0/',
      creator: { '@type': 'Organization', name: SITE.name, url: SITE.url },
      dateModified: facts.VERIFIED_AT
    },
    faqLd(built.faq),
    breadcrumbLd(crumbs)
  ];
  return { meta, body, jsonld };
}

module.exports = {
  LOOKUP_TABLES,
  tablesIndexView,
  tableDetailView
};
