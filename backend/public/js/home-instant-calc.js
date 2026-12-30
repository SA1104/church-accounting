/* BoozaThink v3.4 — Homepage Zero-Scroll 0.1s Live Receipt Calculator & Viral Share Loop */
(function () {
  'use strict';

  var root = document.getElementById('bt-instant-hero');
  if (!root) return;

  var E = window.BTEngine;
  var WEEKS = 4.345;

  function fmt(v) {
    return Math.round(Number(v) || 0).toLocaleString('ko-KR');
  }
  function won(v) {
    var n = Math.round(Number(v) || 0);
    return (n < 0 ? '−' : '') + Math.abs(n).toLocaleString('ko-KR') + '원';
  }

  var state = {
    tab: 'delivery',
    deliv: { price: 20000, plan: 'baemin-78', cogsPct: 35, promo: 2000 },
    sev: { hours: 15, size5: 0, staff: 1 },
    tax: { sales: 12000, expPct: 63, umb: 50 }
  };

  var PLANS = {
    'baemin-78': { label: '배민 1구간 (7.8% + 배달비 3,400원)', fee: 0.078, card: 0.03, dfee: 3400, planParam: 'baemin-78' },
    'coupang-98': { label: '쿠팡이츠 (9.8% + 배달비 2,900원)', fee: 0.098, card: 0.03, dfee: 2900, planParam: 'coupang-98' },
    'pickup-0': { label: '포장 픽업 (중개 0% · 배달비 0원)', fee: 0.0, card: 0.03, dfee: 0, planParam: 'baemin-store' }
  };

  function calcDelivery(d) {
    var pl = PLANS[d.plan] || PLANS['baemin-78'];
    var price = d.price;
    var cost = Math.round(price * (d.cogsPct / 100));
    var comm = Math.round(price * pl.fee);
    var card = Math.round(price * pl.card);
    var dfee = pl.dfee;
    var promo = d.promo;
    var vat = Math.round(price / 11);
    var net = price - cost - comm - card - dfee - promo - vat;
    var margin = price > 0 ? (net / price) * 100 : 0;
    var monthlyNet = Math.round((price - cost - price * pl.fee - price * pl.card - dfee - promo - price / 11) * 40 * 26 - 2300000);
    var hourly = Math.round(monthlyNet / (26 * 12));
    return {
      title: '배달 · 포장 1주문 손익 영수증',
      sub: pl.label,
      rows: [
        ['고객 결제금액', fmt(price) + '원', ''],
        ['식자재·포장 원가 (' + d.cogsPct + '%)', '−' + fmt(cost) + '원', ''],
        ['중개 + 결제수수료', '−' + fmt(comm + card) + '원', ''],
        ['사장님 부담 배달비', dfee > 0 ? '−' + fmt(dfee) + '원' : '0원 (절약!)', dfee === 0 ? 'good' : ''],
        ['가게쿠폰 · 노출비', promo > 0 ? '−' + fmt(promo) + '원' : '0원', ''],
        ['매출부가세 예수금 (1/11)', '−' + fmt(vat) + '원', '']
      ],
      totalLabel: '1건 튀겨서 남는 순수익',
      totalValue: won(net) + ' (' + margin.toFixed(1) + '%)',
      totalTone: net <= 1500 ? 'bad' : (margin >= 22 ? 'good' : 'warn'),
      footBadge: monthlyNet >= 0
        ? '하루 40건·고정비 230만 차감 시 월 실수령 ' + fmt(Math.round(monthlyNet / 10000)) + '만원 (내 시급 ' + fmt(Math.max(0, hourly)) + '원)'
        : '주의: 하루 40건 팔아도 고정비 230만 빼면 월 ' + fmt(Math.abs(Math.round(monthlyNet / 10000))) + '만원 적자 구조!',
      deepHref: '/calculators/delivery-margin?plan=' + pl.planParam + '&price=' + price + '&cost=' + cost + '&promo=' + promo + '&orders=40&days=26&fixed=2300000',
      deepLabel: '내 가게 원가·주문수로 정밀 역산하기 →',
      tableHref: '/tables/delivery-app-net-profit-table',
      tableLabel: '가격별 순수익표 보기',
      shareText: '[부자생각 실측 영수증] ' + fmt(price) + '원 메뉴 (' + pl.label + ') → 원가·수수료·배달비·부가세 빼면 1건 순수익 ' + won(net) + ' (' + margin.toFixed(1) + '%)! 내 메뉴 계산: https://boozathink.com/calculators/delivery-margin?price=' + price + '&cost=' + cost + '&promo=' + promo
    };
  }

  function calcSeverance(s) {
    var wage = 10700;
    var h = s.hours;
    var insRate = h >= 15 ? 0.11145 : 0.009;
    var baseMonth = Math.round(wage * h * WEEKS);
    var holMonth = h >= 15 ? Math.round(wage * (Math.min(h, 40) / 40) * 8 * WEEKS) : 0;
    var grossMonth = baseMonth + holMonth;
    var insMonth = Math.round(grossMonth * insRate);
    var ordDaily = wage * ((Math.min(h, 40) / 40) * 8);
    var avgDaily = (grossMonth * 3) / 91;
    var effDaily = Math.max(ordDaily, avgDaily);
    var sev1yr = h >= 15 ? Math.round(effDaily * 30) : 0;
    var leave1yr = (s.size5 === 1 && h >= 15) ? Math.round(ordDaily * 11) : 0;
    var reserveMonth = Math.round((sev1yr + leave1yr) / 12);
    var annual145 = Math.round((wage * 14.5 * WEEKS * 1.009) * 12);
    var annualCur = (grossMonth + insMonth) * 12 + sev1yr + leave1yr;
    var diffVs145 = annualCur - annual145;

    return {
      title: '2027 시급 10,700원 노무 영수증',
      sub: '주 ' + h + '시간 · ' + (s.size5 === 1 ? '5인 이상(연차 11일)' : '5인 미만(연차 면제)') + ' · ' + s.staff + '명',
      rows: [
        ['기본 근무 급여 (월)', fmt(baseMonth * s.staff) + '원', ''],
        ['주휴수당 (주 15h↑ 20%)', holMonth > 0 ? '+' + fmt(holMonth * s.staff) + '원' : '0원 (미발생!)', holMonth === 0 ? 'good' : 'warn'],
        ['사업주 4대보험 부담', '+' + fmt(insMonth * s.staff) + '원', ''],
        ['1년 뒤 퇴직금 (통상임금 보호)', sev1yr > 0 ? '+' + fmt(sev1yr * s.staff) + '원' : '0원 (미발생!)', sev1yr === 0 ? 'good' : 'bad'],
        ['미사용 연차수당 (만 1년)', leave1yr > 0 ? '+' + fmt(leave1yr * s.staff) + '원' : '0원 (5인미만 면제)', leave1yr === 0 ? 'good' : 'warn'],
        ['매달 떼어둘 퇴직·연차 적립액', fmt(reserveMonth * s.staff) + '원/월', '']
      ],
      totalLabel: s.staff + '명 1년 총 인건비 지출',
      totalValue: fmt(Math.round((annualCur * s.staff) / 10000)) + '만 ' + fmt((annualCur * s.staff) % 10000) + '원',
      totalTone: h >= 15 ? 'warn' : 'good',
      footBadge: h >= 15
        ? '주 14.5시간 대비 1인당 연간 +' + fmt(Math.round(diffVs145 / 10000)) + '만원 더 지출 (주 30분 절벽 작동 중!)'
        : '주 15시간 미만 초단시간 구간: 주휴수당·퇴직금·국민/건보 사업주 부담 0원!',
      deepHref: '/calculators/severance-annual-leave?year=2027&wage=10700&hours=' + h + '&months=12&size5=' + s.size5 + '&staffCount=' + s.staff,
      deepLabel: '근무 개월·수당 넣어 정밀 계산하기 →',
      tableHref: '/tables/2027-part-time-pay-severance-table',
      tableLabel: '시간별 월급·퇴직금표 보기',
      shareText: '[부자생각 2027 노무 영수증] 시급 10,700원 주 ' + h + '시간 (' + s.staff + '명) → 월 급여+보험 ' + fmt((grossMonth + insMonth) * s.staff) + '원, 1년 퇴직·연차 목돈 ' + fmt((sev1yr + leave1yr) * s.staff) + '원! 시간별 조견표: https://boozathink.com/tables/2027-part-time-pay-severance-table'
    };
  }

  function progressiveTax(base) {
    if (base <= 0) return 0;
    var br = [
      [14000000, 0.06, 0],
      [50000000, 0.15, 1260000],
      [88000000, 0.24, 5760000],
      [150000000, 0.35, 15440000],
      [300000000, 0.38, 19940000],
      [500000000, 0.40, 25940000],
      [1000000000, 0.42, 35940000],
      [Infinity, 0.45, 65940000]
    ];
    for (var i = 0; i < br.length; i++) {
      if (base <= br[i][0]) return base * br[i][1] - br[i][2];
    }
    return 0;
  }

  function calcTax(t) {
    var salesKRW = t.sales * 10000;
    var buyPct = Math.round(t.expPct * 0.6);
    var laborPct = t.expPct - buyPct;
    var buyKRW = salesKRW * (buyPct / 100);
    var laborKRW = salesKRW * (laborPct / 100);
    var cardCreditCap = salesKRW <= 1000000000 ? Math.min(salesKRW * 0.9 * 0.013, 10000000) : 0;
    var canSimp = salesKRW < 104000000;
    var exempt = canSimp && salesKRW < 48000000;
    var vat = 0;
    if (canSimp) {
      if (!exempt) {
        var sRaw = Math.max(0, salesKRW * 0.15 * 0.10 - Math.min(salesKRW * 0.015, buyKRW * 0.005));
        vat = Math.max(0, Math.round(sRaw - Math.min(sRaw, cardCreditCap)));
      }
    } else {
      var gRaw = (salesKRW - buyKRW) / 11;
      vat = Math.round(gRaw > 0 ? gRaw - Math.min(gRaw, cardCreditCap) : gRaw);
    }
    var netRev = canSimp ? (salesKRW - Math.max(0, vat)) : Math.round(salesKRW * 10 / 11);
    var recExp = canSimp ? (buyKRW + laborKRW) : (Math.round(buyKRW * 10 / 11) + laborKRW);
    var bizInc = Math.max(0, netRev - recExp);
    var umbCap = bizInc <= 40000000 ? 6000000 : (bizInc <= 60000000 ? 5000000 : (bizInc <= 100000000 ? 4000000 : 2000000));
    var umbDed = Math.min(t.umb * 12 * 10000, bizInc, umbCap);
    var baseBefore = Math.max(0, bizInc - 1500000);
    var baseAfter = Math.max(0, bizInc - 1500000 - umbDed);
    var itaxBefore = Math.max(0, progressiveTax(baseBefore) - (bizInc > 0 ? 70000 : 0)) * 1.1;
    var itaxAfter = Math.max(0, progressiveTax(baseAfter) - (bizInc > 0 ? 70000 : 0)) * 1.1;
    var umbSaved = Math.round(Math.max(0, itaxBefore - itaxAfter));
    var itax = Math.round(itaxAfter);
    var monthlyNet = Math.round((salesKRW - buyKRW - laborKRW - vat - itax) / 12);
    var regimeName = exempt ? '간이과세 (부가세 납부면제!)' : (canSimp ? '간이과세 (1억 400만 미만)' : '일반과세 (1억 400만 이상)');

    return {
      title: '개인사업자 세후 실수령 영수증',
      sub: '연매출 ' + (t.sales >= 10000 ? (t.sales / 10000).toFixed(t.sales % 10000 === 0 ? 0 : 1) + '억원' : fmt(t.sales) + '만원') + ' · 총경비율 ' + t.expPct + '%',
      rows: [
        ['적용 과세 유형', regimeName, canSimp ? 'good' : 'warn'],
        ['매입원가 + 인건비·임차료', '−' + fmt(Math.round((buyKRW + laborKRW) / 10000)) + '만원/년', ''],
        ['연 부가가치세 (카드 1.3% 공제후)', vat <= 0 ? '0원 (면제/환급)' : '−' + fmt(vat) + '원', vat === 0 ? 'good' : ''],
        ['연 종합소득세 + 지방소득세', '−' + fmt(itax) + '원', ''],
        ['노란우산 소득공제 절세액', umbSaved > 0 ? '+' + fmt(umbSaved) + '원 아낌!' : '미가입 (0원)', umbSaved > 0 ? 'good' : '']
      ],
      totalLabel: '세금 다 뺀 월 실수령 순익',
      totalValue: won(monthlyNet) + ' / 월',
      totalTone: monthlyNet >= 3000000 ? 'good' : 'warn',
      footBadge: !canSimp && t.sales <= 13000
        ? '1억 400만원 초과 일반과세 전환 구간! 매입 세금계산서·사업용카드 누락 시 부가세가 급증합니다.'
        : '카드매출 1.3% 세액공제(연 1,000만 한도) 및 노란우산 절세가 자동 반영된 수치입니다.',
      deepHref: '/calculators/vat-income-tax?ind=food&sales=' + t.sales + '&buy=' + buyPct + '&labor=' + Math.round(t.sales * laborPct / 100) + '&umb=' + t.umb,
      deepLabel: '간이 vs 일반 유불리 정밀 비교하기 →',
      tableHref: '/tables/vat-income-tax-net-table',
      tableLabel: '매출별 세금 조견표 보기',
      shareText: '[부자생각 세후 실수령 영수증] 연매출 ' + fmt(t.sales) + '만원(' + regimeName + ') → 연 부가세 ' + fmt(Math.max(0, vat)) + '원, 종소세 ' + fmt(itax) + '원 빼고 월 실수령 ' + won(monthlyNet) + '! 매출별 세금표: https://boozathink.com/tables/vat-income-tax-net-table'
    };
  }

  var els = {
    tabs: root.querySelectorAll('[data-ih-tab]'),
    panes: root.querySelectorAll('[data-ih-pane]'),
    rTitle: document.getElementById('ih-r-title'),
    rSub: document.getElementById('ih-r-sub'),
    rRows: document.getElementById('ih-r-rows'),
    rTotLbl: document.getElementById('ih-r-tot-lbl'),
    rTotVal: document.getElementById('ih-r-tot-val'),
    rBadge: document.getElementById('ih-r-badge'),
    mobLbl: document.getElementById('ih-mob-lbl'),
    mobVal: document.getElementById('ih-mob-val'),
    deepBtn: document.getElementById('ih-deep-btn'),
    tblLink: document.getElementById('ih-table-link'),
    shareBtn: document.getElementById('ih-share-btn')
  };

  var currentResult = calcDelivery(state.deliv);

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c];
    });
  }

  function renderReceipt() {
    if (state.tab === 'delivery') currentResult = calcDelivery(state.deliv);
    else if (state.tab === 'severance') currentResult = calcSeverance(state.sev);
    else currentResult = calcTax(state.tax);

    els.rTitle.textContent = currentResult.title;
    els.rSub.textContent = currentResult.sub;
    els.rRows.innerHTML = currentResult.rows.map(function (r) {
      var cls = r[2] ? ' class="ih-tone-' + esc(r[2]) + '"' : '';
      return '<div class="ih-r-line"' + cls + '><span>' + esc(r[0]) + '</span><strong>' + esc(r[1]) + '</strong></div>';
    }).join('');
    els.rTotLbl.textContent = currentResult.totalLabel;
    els.rTotVal.textContent = currentResult.totalValue;
    els.rTotVal.setAttribute('data-tone', currentResult.totalTone || 'good');
    if (els.mobLbl) els.mobLbl.textContent = currentResult.totalLabel;
    if (els.mobVal) {
      els.mobVal.textContent = currentResult.totalValue;
      els.mobVal.setAttribute('data-tone', currentResult.totalTone || 'good');
    }
    els.rBadge.textContent = currentResult.footBadge;
    els.deepBtn.setAttribute('href', currentResult.deepHref);
    els.deepBtn.textContent = currentResult.deepLabel;
    els.tblLink.setAttribute('href', currentResult.tableHref);
    els.tblLink.textContent = currentResult.tableLabel;
  }

  function syncActiveChips(groupAttr, val) {
    root.querySelectorAll('[' + groupAttr + ']').forEach(function (btn) {
      var on = String(btn.getAttribute(groupAttr)) === String(val);
      btn.classList.toggle('is-on', on);
      btn.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
  }

  els.tabs.forEach(function (btn) {
    btn.addEventListener('click', function () {
      var t = btn.getAttribute('data-ih-tab');
      state.tab = t;
      els.tabs.forEach(function (b) {
        var on = b === btn;
        b.classList.toggle('is-on', on);
        b.setAttribute('aria-selected', on ? 'true' : 'false');
      });
      els.panes.forEach(function (p) {
        p.hidden = p.getAttribute('data-ih-pane') !== t;
      });
      renderReceipt();
    });
  });

  // Delivery bindings
  root.querySelectorAll('[data-d-price]').forEach(function (b) {
    b.addEventListener('click', function () {
      state.deliv.price = Number(b.getAttribute('data-d-price'));
      syncActiveChips('data-d-price', state.deliv.price);
      renderReceipt();
    });
  });
  root.querySelectorAll('[data-d-plan]').forEach(function (b) {
    b.addEventListener('click', function () {
      state.deliv.plan = b.getAttribute('data-d-plan');
      syncActiveChips('data-d-plan', state.deliv.plan);
      renderReceipt();
    });
  });
  var cogsInp = document.getElementById('ih-d-cogs');
  var cogsOut = document.getElementById('ih-d-cogs-out');
  if (cogsInp) {
    cogsInp.addEventListener('input', function () {
      state.deliv.cogsPct = Number(cogsInp.value);
      if (cogsOut) cogsOut.textContent = state.deliv.cogsPct + '% (' + fmt(Math.round(state.deliv.price * state.deliv.cogsPct / 100)) + '원)';
      renderReceipt();
    });
  }
  root.querySelectorAll('[data-d-promo]').forEach(function (b) {
    b.addEventListener('click', function () {
      state.deliv.promo = Number(b.getAttribute('data-d-promo'));
      syncActiveChips('data-d-promo', state.deliv.promo);
      renderReceipt();
    });
  });

  // Severance bindings
  root.querySelectorAll('[data-s-hours]').forEach(function (b) {
    b.addEventListener('click', function () {
      state.sev.hours = Number(b.getAttribute('data-s-hours'));
      syncActiveChips('data-s-hours', state.sev.hours);
      renderReceipt();
    });
  });
  root.querySelectorAll('[data-s-size5]').forEach(function (b) {
    b.addEventListener('click', function () {
      state.sev.size5 = Number(b.getAttribute('data-s-size5'));
      syncActiveChips('data-s-size5', state.sev.size5);
      renderReceipt();
    });
  });
  root.querySelectorAll('[data-s-staff]').forEach(function (b) {
    b.addEventListener('click', function () {
      state.sev.staff = Number(b.getAttribute('data-s-staff'));
      syncActiveChips('data-s-staff', state.sev.staff);
      renderReceipt();
    });
  });

  // Tax bindings
  root.querySelectorAll('[data-t-sales]').forEach(function (b) {
    b.addEventListener('click', function () {
      state.tax.sales = Number(b.getAttribute('data-t-sales'));
      syncActiveChips('data-t-sales', state.tax.sales);
      renderReceipt();
    });
  });
  var expInp = document.getElementById('ih-t-exp');
  var expOut = document.getElementById('ih-t-exp-out');
  if (expInp) {
    expInp.addEventListener('input', function () {
      state.tax.expPct = Number(expInp.value);
      if (expOut) expOut.textContent = state.tax.expPct + '%';
      renderReceipt();
    });
  }
  root.querySelectorAll('[data-t-umb]').forEach(function (b) {
    b.addEventListener('click', function () {
      state.tax.umb = Number(b.getAttribute('data-t-umb'));
      syncActiveChips('data-t-umb', state.tax.umb);
      renderReceipt();
    });
  });

  // Viral share button
  if (els.shareBtn) {
    els.shareBtn.addEventListener('click', function () {
      var txt = currentResult.shareText;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(txt);
      }
      els.shareBtn.textContent = '영수증 복사 완료! 카톡·스레드에 붙여넣기';
      setTimeout(function () {
        els.shareBtn.textContent = '이 영수증 결과 복사·공유';
      }, 2800);
      try {
        fetch('/api/biz/collect', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ type: 'share', action: 'hero_instant_receipt', path: '/' })
        });
      } catch (_) {}
      if (E && E.evalSim) {
        // Also ping anon benchmark telemetry cleanly when shared
        try { E.evalSim('mini', null, { type: 'delivery-net', vals: { price: state.deliv.price, fee: 7.8, dfee: 3400, cost: 7000 } }); } catch (_) {}
      }
    });
  }
})();
