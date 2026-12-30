'use strict';
const { esc, breadcrumbHtml, breadcrumbLd, faqHtml, faqLd, freeOpenBanner } = require('./layout');
const { icon } = require('./icons');
const rates = require('../lib/rates');
const { RADAR_VERIFIED_AT, RADAR_CATEGORIES, POLICY_CHANGES, getRadarSummaryCounts } = require('../data/policy-changes');

function directionMeta(dir) {
  if (dir === 'benefit') {
    return { cls: 'pr-benefit', badge: '사장님 혜택 확대 · 부담 완화', iconName: 'check' };
  }
  if (dir === 'burden') {
    return { cls: 'pr-burden', badge: '비용 상승 주의 · 방어 전략 필수', iconName: 'alert' };
  }
  return { cls: 'pr-mixed', badge: '구간·단가별 유불리 교차 · 역산 필수', iconName: 'sliders' };
}

function policyRadarView(q) {
  const counts = getRadarSummaryCounts();
  const mkt = rates.getMarketRatesSummary();
  const activeCat = RADAR_CATEGORIES.some((c) => c.id === q.cat) ? q.cat : 'all';
  const crumbs = [
    { name: '홈', path: '/' },
    { name: '정책 · 금리 변화 레이더 (과거 vs 현재 비교)', path: '/policy-radar' }
  ];

  const faq = [
    {
      q: '한국은행 기준금리가 3.25%로 오른 상황에서 기존 변동금리 대출을 가진 사업자는 무엇부터 해야 하나요?',
      a: '먼저 보유 중인 사업자대출의 적용 금리가 연 7.0% 이상인지 확인하세요. 연 7.0% 이상이라면 기준금리 인상과 무관하게 연 4.5% 고정금리(10년 분할, 기업당 최대 5,000만 원)로 묶어주는 소상공인 저금리 대환대출 대상이 됩니다. 또한 지역신용보증재단 보증부 대출의 원금 상환기가 도래했다면 중도상환수수료가 면제되는 전환보증을 연체 발생 전에 신청해 월 상환 부담을 낮추는 것이 우선입니다.'
    },
    {
      q: '영세 소상공인 배달·택배비 최대 30만 원 지원은 음식점만 받을 수 있나요?',
      a: '아닙니다. 직전 연도 부가가치세 신고 매출액이 1억 400만 원 미만인 영세 소상공인이라면 배달 음식점·카페뿐만 아니라 택배로 상품을 발송하는 스마트스토어·쿠팡 등 온라인 쇼핑몰 셀러도 최대 30만 원을 지원받을 수 있습니다. 협약 배달앱 이용 매장은 증빙 없이 신속지급되며, 일반 택배 이용 셀러는 운송장이나 택배비 정산내역서를 첨부해 확인지급으로 신청합니다.'
    },
    {
      q: '폐업할 때 지역신용보증재단 대출을 한 번에 갚아야 하나요?',
      a: '연체나 세금 체납이 없는 성실상환 차주라면 폐업 시 일시상환 독촉을 받지 않고 폐업자 특례보증을 통해 기존 최대 7년이던 분할상환 기간을 최대 15년(2년 거치 후 13년 분할상환)까지 연장할 수 있으며, 고객이 부담하던 보증료도 정부가 전액 지원합니다. 단, 연체가 발생한 뒤에는 특례 적용이 불가하므로 폐업 신고 및 만기 도래 전에 관할 지역신보에 먼저 상담·접수해야 합니다.'
    },
    {
      q: '노란우산공제 한도가 늘어났다는데 이미 가입한 사업자도 혜택을 더 받을 수 있나요?',
      a: '네, 기존 가입자도 월 부금액을 상향하거나 12월 말 이전에 분기·연납(추가 납입)을 신청하면 상향된 소득공제 한도(사업소득 4천만 원 이하 600만 원, 4천만~6천만 원 이하 500만 원, 6천만~1억 원 이하 400만 원)까지 당해연도 종합소득세에서 공제받을 수 있습니다.'
    }
  ];

  const body = `
<div class="container">
  ${breadcrumbHtml(crumbs)}
  <header class="page-head">
    <span class="eyebrow">${icon('trendUp', 16)} 수시 모니터링 · 과거 기준 vs 현재 기준 원 단위 영향 대조</span>
    <h1>사업자 정책 · 대출금리 변화 레이더</h1>
    <p class="lead">한국은행 기준금리(${mkt.bokBaseRate}%), 정책자금·보증 특례, 최저시급·4대보험, 노란우산·부가세 기준, 배달·카드수수료까지 — 사업자에게 직접 영향을 주는 제도 변화를 수시로 추적해 <strong>‘과거 기준 vs 현재·개편 기준’</strong>과 <strong>‘내 매장에 미치는 원 단위 손익 영향’</strong>으로 한눈에 비교합니다.</p>
    ${freeOpenBanner('calc')}
    <p class="footnote-meta">※ 최근 공식 고시·보도자료 수시 모니터링 검증일: <strong>${RADAR_VERIFIED_AT}</strong> · 시뮬레이터 수식 실시간 연동 완료</p>
  </header>

  <section class="pr-summary-grid tnum" aria-label="정책·금리 변화 핵심 지표 요약">
    <div class="card pr-sum-card">
      <span class="pr-sum-kicker">한국은행 기준금리 흐름</span>
      <strong>연 ${mkt.bokBaseRate.toFixed(2)}%</strong>
      <small>${esc(mkt.bokHistory)} · 4.5% 고정대환 가치 상승</small>
    </div>
    <div class="card pr-sum-card pr-sum-good">
      <span class="pr-sum-kicker">사장님께 유리해진 변화</span>
      <strong>${counts.benefitCount}건 확대 · 신설</strong>
      <small>폐업 15년 분할 · 배달/택배 30만 · 노란우산 600만 · 카드환급</small>
    </div>
    <div class="card pr-sum-card pr-sum-bad">
      <span class="pr-sum-kicker">비용 상승 · 방어 필수 변화</span>
      <strong>${counts.burdenCount + counts.mixedCount}건 점검 필수</strong>
      <small>기준금리 3.25% · 2027 시급 10,700원 &amp; 연금 10% · 배달 1구간</small>
    </div>
    <div class="card pr-sum-card">
      <span class="pr-sum-kicker">심층 해설 아티클</span>
      <strong><a href="/bible/policy-rate-changes-before-after-guide">전후 손익 총정리 →</a></strong>
      <small>업종·매출 규모별 대응 순서 실전 가이드</small>
    </div>
  </section>

  <section class="sec" style="margin-top:26px">
    <div class="card pr-sim-box" id="pr-impact-sim">
      <div class="pr-sim-head">
        <div>
          <span class="pill">${icon('sliders', 13)} 내 매장 조건 5초 대입 · 과거 vs 현재 즉시 체감기</span>
          <h2 style="margin:8px 0 4px;font-size:21px;letter-spacing:-0.025em">바뀐 금리·정책이 <em>우리 가게 통장</em>에 미치는 연간 현금 차이</h2>
          <p style="margin:0;font-size:14px;color:var(--text-2)">슬라이더를 내 상황에 맞추면 <strong>① 가만히 있을 때 늘어나는 연간 부담</strong>과 <strong>② 바뀐 지원·절세·대환 제도를 챙겼을 때 아끼는 현금</strong>을 과거 기준과 나란히 보여드립니다.</p>
        </div>
      </div>

      <div class="pr-sim-grid">
        <div class="pr-sim-inputs">
          <div class="field">
            <label for="pr-loan">보유 중인 변동·고금리 사업자대출 잔액: <strong class="tnum" id="pr-loan-lbl">5,000만 원</strong></label>
            <input type="range" id="pr-loan" min="0" max="20000" step="500" value="5000">
            <div class="sub-grid-2" style="margin-top:8px">
              <div class="mini-num-field">
                <label for="pr-rate">현재 적용 대출금리 (%)</label>
                <div class="num"><input type="number" id="pr-rate" min="2.5" max="20" step="0.1" value="8.2"><span class="unit">%</span></div>
              </div>
              <div class="mini-num-field">
                <label for="pr-guar">보증서 원금상환 잔액 (만원)</label>
                <div class="num"><input type="number" id="pr-guar" min="0" step="500" value="4000"><span class="unit">만원</span></div>
              </div>
            </div>
          </div>

          <div class="field">
            <label for="pr-staff">주 15시간 이상 근무 알바·직원 수: <strong class="tnum" id="pr-staff-lbl">2명 (주 20시간 기준)</strong></label>
            <div class="sub-grid-2">
              <div class="mini-num-field">
                <label for="pr-staff">인원수 (명)</label>
                <div class="num"><input type="number" id="pr-staff" min="0" max="30" step="1" value="2"><span class="unit">명</span></div>
              </div>
              <div class="mini-num-field">
                <label for="pr-hours">1인당 주당 근무시간</label>
                <div class="num"><input type="number" id="pr-hours" min="15" max="40" step="1" value="20"><span class="unit">시간</span></div>
              </div>
            </div>
          </div>

          <div class="field">
            <label for="pr-sales">연간 매출액 &amp; 연간 순이익(사업소득)</label>
            <div class="sub-grid-2">
              <div class="mini-num-field">
                <label for="pr-sales">직전 연매출 (배달·택배 30만원 판정)</label>
                <div class="num"><input type="number" id="pr-sales" min="1000" max="100000" step="500" value="9200"><span class="unit">만원</span></div>
              </div>
              <div class="mini-num-field">
                <label for="pr-income">연 순이익·사업소득 (노란우산 한도)</label>
                <div class="num"><input type="number" id="pr-income" min="500" max="30000" step="200" value="4800"><span class="unit">만원</span></div>
              </div>
            </div>
          </div>
        </div>

        <div class="pr-sim-results tnum">
          <div class="pr-verdict-banner" id="pr-net-banner">
            <span class="pr-vb-kicker">바뀐 제도를 적극 활용했을 때 연간 총 현금 방어·절감액</span>
            <strong class="pr-vb-val" id="pr-total-defend">+2,678,000원 / 년</strong>
            <span class="pr-vb-sub" id="pr-total-sub">가만히 두면 금리·인건비 상승으로 연 142만원 부담이 늘지만, 대환·특례·지원금으로 역전 가능합니다!</span>
          </div>

          <div class="table-scroll">
            <table class="rate-board pr-ba-table">
              <thead>
                <tr>
                  <th>점검 항목</th>
                  <th>과거(종전) 기준</th>
                  <th>현재 · 개편 기준</th>
                  <th>내 매장 체감 차이</th>
                </tr>
              </thead>
              <tbody id="pr-sim-tbody"></tbody>
            </table>
          </div>
          <div class="share-strip" style="margin-top:14px">
            <div class="share-strip-copy">
              <strong>주변 사장님·단톡방에 바뀐 정책·금리 레이더 공유하기</strong>
              <span>폐업 15년 분할·배달비 30만원·노란우산 600만원 전후 비교표를 바로 알려주세요.</span>
            </div>
            <div class="share-strip-btns">
              <button type="button" class="btn btn-primary btn-sm" data-share-page="native" data-share-title="사업자 정책·금리 변화 레이더 (과거 vs 현재 비교)" data-share-summary="폐업 보증 7년→최대 15년 연장(보증료 0원), 4.5% 고정대환, 배달·택배비 30만원, 노란우산 600만원 상향 전후 비교">${icon('share', 15)} 카톡 · 요약 공유</button>
              <a class="btn btn-sm" href="/calculators/store-exit-turnaround">${icon('shield', 15)} 양도 vs 안전폐업 계산기 →</a>
              <span class="toast" role="status" aria-live="polite" data-share-toast></span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="sec" style="margin-top:36px">
    <div class="sec-head" style="flex-wrap:wrap;gap:12px">
      <div>
        <h2>${POLICY_CHANGES.length}대 사업자 정책 · 금리 변화 상세 비교 (과거 기준 vs 현재 기준)</h2>
        <p class="sec-desc" style="margin:4px 0 0">각 카드에서 종전 규정과 바뀐 규정을 나란히 확인하고, 내 가게 숫자를 넣을 수 있는 정밀 시뮬레이터로 바로 이동하세요.</p>
      </div>
    </div>

    <div class="pr-filter-bar" role="tablist" aria-label="변화 분야별 필터">
      ${RADAR_CATEGORIES.map((c) => `<button type="button" class="prof-chip pr-cat-btn${activeCat === c.id ? ' active' : ''}" data-pr-cat="${esc(c.id)}">${esc(c.label)}</button>`).join('')}
    </div>

    <div class="pr-card-stack" id="pr-card-list">
      ${POLICY_CHANGES.map((item) => {
        const dm = directionMeta(item.direction);
        const hiddenAttr = activeCat !== 'all' && activeCat !== item.category ? ' hidden' : '';
        return `
      <article class="card pr-change-card ${dm.cls}" data-pr-item="${esc(item.category)}" id="${esc(item.id)}"${hiddenAttr}>
        <div class="pr-card-top">
          <div class="pr-badges">
            <span class="pill">${esc(item.categoryLabel)}</span>
            <span class="pr-dir-pill ${dm.cls}">${icon(dm.iconName, 13)} ${esc(dm.badge)}</span>
            <span class="pr-status-tag">${esc(item.statusBadge)}</span>
          </div>
          <span class="pr-date tnum">시행·반영: ${esc(item.effectiveLabel)}</span>
        </div>

        <h3 class="pr-card-title">${esc(item.title)}</h3>

        <div class="pr-vs-grid">
          <div class="pr-box pr-box-past">
            <span class="pr-box-lbl">${esc(item.pastTitle)}</span>
            <p>${esc(item.pastRule)}</p>
          </div>
          <div class="pr-vs-arrow" aria-hidden="true">
            <span class="pr-arrow-circle">→</span>
            <small class="pr-delta-tag">${esc(item.deltaBadge)}</small>
          </div>
          <div class="pr-box pr-box-now ${dm.cls}">
            <span class="pr-box-lbl">${esc(item.currentTitle)}</span>
            <p>${esc(item.currentRule)}</p>
          </div>
        </div>

        <div class="pr-impact-box">
          <strong>${icon('info', 15)} 어떤 영향을 받나요? — ${esc(item.impactHeadline)}</strong>
          <ul>
            ${item.impactBullets.map((b) => `<li>${esc(b)}</li>`).join('')}
          </ul>
        </div>

        <div class="table-scroll" style="margin-top:12px">
          <table class="rate-board tnum pr-mini-cmp">
            <thead>
              <tr><th>대표 매장·사업자 사례</th><th>과거 기준 적용 시</th><th>현재·개편 기준 적용 시</th><th>실질 손익 차이</th></tr>
            </thead>
            <tbody>
              ${item.comparisonRows.map((row) => `<tr>
                <td><strong>${esc(row[0])}</strong></td>
                <td style="color:var(--text-2)">${esc(row[1])}</td>
                <td><strong>${esc(row[2])}</strong></td>
                <td class="pr-diff-cell">${esc(row[3])}</td>
              </tr>`).join('')}
            </tbody>
          </table>
        </div>

        <div class="pr-card-foot">
          <span class="pr-src">근거 및 주관: ${esc(item.sourceOrg)} (검증 ${esc(item.updatedAt)})</span>
          <a class="btn btn-primary btn-sm" href="${esc(item.simHref)}">${esc(item.simLabel)}&nbsp;→</a>
        </div>
      </article>`;
      }).join('')}
    </div>
  </section>

  ${faqHtml(faq, '정책 · 금리 변화 레이더 자주 묻는 질문')}

  <aside class="trust-box">
    <h2>모니터링 원칙 및 면책 안내</h2>
    <p>부자생각(BoozaThink) 정책·금리 변화 레이더는 한국은행·기획재정부·중소벤처기업부·고용노동부·금융위원회·공정거래위원회·국세청·소상공인시장진흥공단·신용보증재단중앙회의 공식 고시와 보도자료를 바탕으로 변화 전후의 실질 손익 차이를 분석합니다. 예산형 지원사업(배달·택배비 지원, 저금리 대환, 스마트상점 등)은 당해 예산 소진 시 조기 마감되거나 세부 요건이 조정될 수 있으므로 접수 전 반드시 해당 주관 기관 공식 공고문을 함께 확인하시기 바랍니다.</p>
  </aside>
</div>

<script>
(function(){
  function fmtWon(v){ return Math.round(v).toLocaleString('ko-KR') + '원'; }
  function taxRateForIncome(incWon){
    var taxable = Math.max(0, incWon - 1500000);
    if (taxable <= 14000000) return 0.066;
    if (taxable <= 50000000) return 0.165;
    if (taxable <= 88000000) return 0.264;
    if (taxable <= 150000000) return 0.385;
    return 0.418;
  }
  function oldUmbrellaCap(incWon){
    if (incWon <= 40000000) return 5000000;
    if (incWon <= 100000000) return 3000000;
    return 2000000;
  }
  function newUmbrellaCap(incWon){
    if (incWon <= 40000000) return 6000000;
    if (incWon <= 60000000) return 5000000;
    if (incWon <= 100000000) return 4000000;
    return 2000000;
  }
  function monthlyPmt(P, annualPct, yrs){
    if (P <= 0) return 0;
    var r = (annualPct / 100) / 12;
    var m = yrs * 12;
    if (r <= 0) return P / m;
    return P * r / (1 - Math.pow(1 + r, -m));
  }

  var elLoan = document.getElementById('pr-loan');
  var elRate = document.getElementById('pr-rate');
  var elGuar = document.getElementById('pr-guar');
  var elStaff = document.getElementById('pr-staff');
  var elHours = document.getElementById('pr-hours');
  var elSales = document.getElementById('pr-sales');
  var elIncome = document.getElementById('pr-income');
  var tbody = document.getElementById('pr-sim-tbody');

  function recalc(){
    if (!tbody) return;
    var loanMan = Math.max(0, parseFloat(elLoan.value) || 0);
    var curRate = Math.max(0, parseFloat(elRate.value) || 0);
    var guarMan = Math.max(0, parseFloat(elGuar.value) || 0);
    var staff = Math.max(0, Math.round(parseFloat(elStaff.value) || 0));
    var hours = Math.min(52, Math.max(15, parseFloat(elHours.value) || 20));
    var salesMan = Math.max(0, parseFloat(elSales.value) || 0);
    var incMan = Math.max(0, parseFloat(elIncome.value) || 0);

    document.getElementById('pr-loan-lbl').textContent = loanMan.toLocaleString('ko-KR') + '만 원';
    document.getElementById('pr-staff-lbl').textContent = staff + '명 (주 ' + hours + '시간 기준)';

    var loanWon = loanMan * 10000;
    var hikeExtraAnnual = loanWon * 0.005; // 기준금리 2.75% -> 3.25% (+0.50%p 누적 전이 추정)
    var refiEligibleWon = curRate >= 7.0 ? Math.min(loanWon, 50000000) : 0;
    var refiSaveAnnual = refiEligibleWon > 0 ? refiEligibleWon * ((curRate - 4.5) / 100) : 0;

    // 보증서 7년 vs 15년(2년거치+13년분할) 월 원리금 비교
    var guarWon = guarMan * 10000;
    var pmt7yr = monthlyPmt(guarWon, 4.2, 7);
    var pmt15yrAfterGrace = monthlyPmt(guarWon, 3.5, 13);
    var pmt15yrGrace = guarWon * (0.035 / 12);
    var monthlyCashRelief = Math.max(0, pmt7yr - pmt15yrAfterGrace);

    // 2026 vs 2027 인건비 (주 15h 이상 주휴 + 사업주 4대보험 10.867% vs 11.145%)
    var weeks = 4.345;
    var holHours = (Math.min(hours, 40) / 40) * 8;
    var paidHoursWeek = hours + holHours;
    var m2026 = staff * (paidHoursWeek * 10320 * weeks) * (1 + 0.10867);
    var m2027 = staff * (paidHoursWeek * 10700 * weeks) * (1 + 0.11145);
    var laborHikeAnnual = Math.max(0, (m2027 - m2026) * 12);

    // 노란우산 과거 한도 vs 상향 한도 절세 차이
    var incWon = incMan * 10000;
    var tr = taxRateForIncome(incWon);
    var oldCap = oldUmbrellaCap(incWon);
    var newCap = newUmbrellaCap(incWon);
    var oldTaxSave = oldCap * tr;
    var newTaxSave = newCap * tr;
    var extraUmbrellaSave = Math.max(0, newTaxSave - oldTaxSave);

    // 영세 배달·택배비 30만원 지원
    var delivSubsidy = (salesMan > 0 && salesMan < 10400) ? 300000 : 0;

    var totalDefendAnnual = refiSaveAnnual + extraUmbrellaSave + delivSubsidy + (monthlyCashRelief * 12);
    var passiveBurdenAnnual = hikeExtraAnnual + laborHikeAnnual;

    document.getElementById('pr-total-defend').textContent = '연간 최대 +' + fmtWon(totalDefendAnnual) + ' 현금 방어·절감';
    document.getElementById('pr-total-sub').textContent =
      '그냥 두면 금리·2027 인건비 인상으로 연 ' + fmtWon(passiveBurdenAnnual) + ' 부담이 늘어나지만, 4.5% 대환·보증 연장·노란우산 상향·배달비 지원으로 현금흐름을 지킬 수 있습니다.';

    var rowsHtml = [
      '<tr><td><strong>1. 기준금리 인상(3.25%) &amp; 4.5% 고정 대환</strong></td>'
        + '<td>기준금리 2.75% 시절 대비<br><small style="color:var(--bad)">변동이자 연 +' + fmtWon(hikeExtraAnnual) + ' 상승 압박</small></td>'
        + '<td>' + (refiEligibleWon > 0 ? '<strong>연 4.5% 고정 대환 가능</strong> (' + Math.round(refiEligibleWon/10000).toLocaleString('ko-KR') + '만원 한도)' : '현재 금리 ' + curRate.toFixed(1) + '% (7% 미만으로 고정·이차보전 유지 권장)') + '</td>'
        + '<td style="font-weight:800;color:' + (refiSaveAnnual > 0 ? 'var(--good)' : 'var(--text-2)') + '">' + (refiSaveAnnual > 0 ? '연 ' + fmtWon(refiSaveAnnual) + ' 이자 절감!' : '지자체 이차보전 우선 점검') + '</td></tr>',

      '<tr><td><strong>2. 보증서 상환기간 연장 (7년 → 최대 15년)</strong></td>'
        + '<td>종전 최대 7년 분할 시<br>월 원리금 약 ' + fmtWon(pmt7yr) + '</td>'
        + '<td>개편 15년 특례 (거치중 월 ' + fmtWon(pmt15yrGrace) + '<br>이후 13년 월 약 ' + fmtWon(pmt15yrAfterGrace) + ' + 보증료 0원)</td>'
        + '<td style="font-weight:800;color:var(--good)">' + (guarWon > 0 ? '월 상환부담 −' + fmtWon(monthlyCashRelief) + ' 완화' : '보증 잔액 입력 시 계산') + '</td></tr>',

      '<tr><td><strong>3. 2026 현행 vs 2027 확정 인건비·4대보험</strong></td>'
        + '<td>2026년 (10,320원 · 보험 10.87%)<br>월 ' + fmtWon(m2026) + '</td>'
        + '<td>2027년 (10,700원 · 보험 11.15%)<br>월 ' + fmtWon(m2027) + '</td>'
        + '<td style="font-weight:800;color:' + (laborHikeAnnual > 0 ? 'var(--bad)' : 'var(--text-3)') + '">' + (laborHikeAnnual > 0 ? '연 +' + fmtWon(laborHikeAnnual) + ' 상승 (시간표 점검)' : '고용 인원 없음') + '</td></tr>',

      '<tr><td><strong>4. 노란우산 소득공제 한도 상향 절세</strong></td>'
        + '<td>과거 한도 ' + (oldCap/10000).toLocaleString('ko-KR') + '만원<br>절세 ' + fmtWon(oldTaxSave) + '</td>'
        + '<td>현재 한도 <strong>' + (newCap/10000).toLocaleString('ko-KR') + '만원</strong><br>절세 <strong>' + fmtWon(newTaxSave) + '</strong> (세율 ' + (tr*100).toFixed(1) + '%)</td>'
        + '<td style="font-weight:800;color:' + (extraUmbrellaSave > 0 ? 'var(--good)' : 'var(--text-2)') + '">' + (extraUmbrellaSave > 0 ? '종전 대비 +' + fmtWon(extraUmbrellaSave) + ' 추가 환급!' : '총 ' + fmtWon(newTaxSave) + ' 절세 유지') + '</td></tr>',

      '<tr><td><strong>5. 영세 배달 · 택배비 신규 지원금</strong></td>'
        + '<td>정부 직접 보조 0원</td>'
        + '<td>' + (delivSubsidy > 0 ? '<strong>연매출 1억 400만원 미만 충족!</strong> (업체당 30만원)' : '연매출 1억 400만원 이상 (지원 기준 초과)') + '</td>'
        + '<td style="font-weight:800;color:' + (delivSubsidy > 0 ? 'var(--good)' : 'var(--text-3)') + '">' + (delivSubsidy > 0 ? '+300,000원 현금 보전 대상!' : '상생요금제 단가 역산 권장') + '</td></tr>'
    ];
    tbody.innerHTML = rowsHtml.join('');
  }

  [elLoan, elRate, elGuar, elStaff, elHours, elSales, elIncome].forEach(function(el){
    if (el) el.addEventListener('input', recalc);
  });
  recalc();

  var catBtns = document.querySelectorAll('[data-pr-cat]');
  var cards = document.querySelectorAll('[data-pr-item]');
  catBtns.forEach(function(btn){
    btn.addEventListener('click', function(){
      var c = btn.getAttribute('data-pr-cat');
      catBtns.forEach(function(b){ b.classList.toggle('active', b === btn); });
      cards.forEach(function(card){
        var match = (c === 'all') || (card.getAttribute('data-pr-item') === c);
        if (match) card.removeAttribute('hidden');
        else card.setAttribute('hidden', '');
      });
    });
  });
})();
</script>`;

  return {
    body,
    jsonld: [breadcrumbLd(crumbs), faqLd(faq)]
  };
}

module.exports = { policyRadarView };
