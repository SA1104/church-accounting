/* 7. 프랜차이즈 가맹점 vs 개인 독립매장 3년 실제 남는 돈 비교기 */
(function () {
  'use strict';
  var E = window.BTEngine, C = window.BTCalc;
  if (!E || !C) return;

  function cross36Svg(cum) {
    var W = 560, H = 225, padL = 66, padR = 20, padT = 24, padB = 30;
    var pw = W - padL - padR, ph = H - padT - padB;
    var minV = 0, maxV = 10000000;
    cum.forEach(function (p) {
      minV = Math.min(minV, p.fr, p.ind);
      maxV = Math.max(maxV, p.fr, p.ind);
    });
    var span = Math.max(1, maxV - minV);
    var xOf = function (m) { return padL + (m / 36) * pw; };
    var yOf = function (v) { return padT + ph - ((v - minV) / span) * ph; };
    var pFr = cum.map(function (p, i) { return (i ? 'L' : 'M') + xOf(p.m).toFixed(1) + ',' + yOf(p.fr).toFixed(1); }).join(' ');
    var pInd = cum.map(function (p, i) { return (i ? 'L' : 'M') + xOf(p.m).toFixed(1) + ',' + yOf(p.ind).toFixed(1); }).join(' ');
    var yZero = yOf(0);
    var shortWon = function (v) {
      var a = Math.abs(v), s = v < 0 ? '−' : '';
      return a >= 100000000 ? s + (a / 100000000).toFixed(1) + '억' : s + Math.round(a / 10000).toLocaleString('ko-KR') + '만';
    };
    return '<svg viewBox="0 0 ' + W + ' ' + H + '" aria-hidden="true">' +
      '<line x1="' + padL + '" y1="' + yZero.toFixed(1) + '" x2="' + (W - padR) + '" y2="' + yZero.toFixed(1) + '" stroke="currentColor" stroke-opacity="0.28" stroke-dasharray="4,3"/>' +
      '<text x="' + (padL - 6) + '" y="' + (yZero + 4).toFixed(1) + '" text-anchor="end">원금회수(0)</text>' +
      '<path d="' + pFr + '" fill="none" stroke="#3182f6" stroke-width="2.4" stroke-dasharray="6,3"/>' +
      '<path d="' + pInd + '" fill="none" stroke="#0e9f6e" stroke-width="2.8"/>' +
      '<text x="' + padL + '" y="' + (H - 8) + '">오픈</text>' +
      '<text x="' + xOf(12).toFixed(1) + '" y="' + (H - 8) + '" text-anchor="middle">1년</text>' +
      '<text x="' + xOf(24).toFixed(1) + '" y="' + (H - 8) + '" text-anchor="middle">2년</text>' +
      '<text x="' + xOf(36).toFixed(1) + '" y="' + (H - 8) + '" text-anchor="end">3년(36개월)</text>' +
      '<text x="' + (padL - 6) + '" y="' + (padT + 8) + '" text-anchor="end">' + shortWon(maxV) + '</text>' +
      '<text x="' + (padL - 6) + '" y="' + (padT + ph) + '" text-anchor="end">' + shortWon(minV) + '</text>' +
      '<text x="' + (W - padR) + '" y="' + (padT + 11) + '" text-anchor="end" font-weight="700">-- 가맹점(청색 점선) · 실선 개인 독립매장(녹색)</text>' +
      '</svg>';
  }

  C.mount({
    slug: 'franchise-vs-independent',
    defaults: {
      biz: 'coffee', deposit: 3000, frFee: 500, frEdu: 300, frGuar: 200, frInt: 7800, indInt: 5400, indSub: 168,
      frSales: 2400, indRatio: 82, frCogs: 38, indCogs: 31, varFee: 5.0,
      frRoyFixed: 25, frRoyPct: 0, frAd: 15, indMkt: 45, rentMaint: 230, labor: 420, frRenew: 0, vat: 1
    },
    onBeforeCalc: function (s, changedKey) {
      if (changedKey === 'biz' && E.FRANCHISE_PRESETS && E.FRANCHISE_PRESETS[s.biz]) {
        var P = E.FRANCHISE_PRESETS[s.biz];
        ['deposit', 'frFee', 'frEdu', 'frGuar', 'frInt', 'indInt', 'indSub', 'frSales', 'indRatio', 'frCogs', 'indCogs', 'varFee', 'frRoyFixed', 'frRoyPct', 'frAd', 'indMkt', 'rentMaint', 'labor', 'frRenew'].forEach(function (k) {
          s[k] = P[k];
        });
      }
    },
    render: function (s, h, srv) {
      if (!srv || !srv.r) return {};
      var r = srv.r;
      h.setHeroStatus(r.status);
      var winTxt = r.winner === 'independent'
        ? '개인 독립매장 +' + E.won(r.diff36) + ' 우위'
        : '프랜차이즈 가맹점 +' + E.won(r.diff36) + ' 우위';
      h.setOut('bizTip', r.tip);
      h.setOut('winHero', winTxt);
      h.setOut('frNet36', E.won(r.frNet36));
      h.setOut('indNet36', E.won(r.indNet36));
      h.setOut('frSunk', E.won(r.frSunkKRW));
      h.setOut('indSunk', E.won(r.indSunkKRW));
      var frPb = r.frPayback != null ? E.fmt(r.frPayback, 1) + '개월' : '적자';
      var indPb = r.indPayback != null ? E.fmt(r.indPayback, 1) + '개월' : '적자';
      h.setOut('frMonthly', E.won(r.frMonthlyNet) + ' (' + frPb + ')');
      h.setOut('indMonthly', E.won(r.indMonthlyNet) + ' (' + indPb + ')');

      h.setHtml('beSalesHtml',
        '개인 독립매장이 월 <strong class="tnum">' + E.won(r.indSalesKRW) + '</strong>을 팔 때, 프랜차이즈 가맹점이 높은 초기 창업비와 물류마진·로열티를 모두 이기고 3년 누적 순수익에서 역전하려면 월 최소 <strong class="tnum">' +
        (r.breakEvenFrSalesKRW != null ? E.won(r.breakEvenFrSalesKRW) : '-') + '</strong>(개인 매장 대비 <strong class="tnum">' +
        (r.breakEvenSalesMultiple != null ? E.pct(r.breakEvenSalesMultiple, 0) : '-') + '</strong>) 이상 매출을 올려야 합니다.');

      h.setHtml('drainHtml',
        '3년 동안 가맹비·교육비·로열티 및 직거래 대비 추가 물류원가(차액가맹금 추정)로 본사 측에 더 지출되는 누적 브랜드 비용은 약 <strong class="tnum">' +
        E.won(r.totalFrBrandDrain36) + '</strong>입니다.');

      h.setChart('cross36', cross36Svg(r.cum));

      var bestPb = r.winner === 'independent' ? r.indPayback : r.frPayback;
      return {
        benchPayload: bestPb != null ? { calculator: 'franchise-vs-independent', industry: r.benchInd || 'food', payback_months: Number(bestPb.toFixed(1)) } : null,
        compare: {
          defaultTitle: r.bizName.split(' ')[0] + ' (개인매출 ' + r.indRatio + '%)',
          metrics: [
            { label: '개인 3년 순현금', val: Math.round(r.indNet36), unit: '원', higherIsBetter: true },
            { label: '가맹 3년 순현금', val: Math.round(r.frNet36), unit: '원', higherIsBetter: true },
            { label: '개인 원금회수 기간', val: r.indPayback != null ? Number(r.indPayback.toFixed(1)) : null, unit: '개월', higherIsBetter: false }
          ]
        },
        receipt: {
          filename: 'boozathink-franchise-vs-independent-receipt.png',
          subtitle: '프랜차이즈 vs 개인 독립매장 3년 실수익 진단서',
          heroLabel: '3년(36개월) 창업비 회수 후 최종 승자',
          heroValue: winTxt,
          heroSub: '가맹 회수 ' + frPb + ' vs 개인 회수 ' + indPb,
          rows: [
            ['업종 기준 모델', r.bizName],
            ['가맹 매몰 창업비 / 개인 매몰 창업비', E.manwon(Math.round(r.frSunkKRW / 10000)) + ' / ' + E.manwon(Math.round(r.indSunkKRW / 10000))],
            ['가맹 월매출 / 개인 월매출(' + r.indRatio + '%)', E.manwon(Math.round(r.frSalesKRW / 10000)) + ' / ' + E.manwon(Math.round(r.indSalesKRW / 10000))],
            ['가맹 원가율 / 개인 직거래 원가율', r.frCogs + '% / ' + r.indCogs + '%'],
            ['가맹 월 실수익 / 개인 월 실수익', E.won(r.frMonthlyNet) + ' / ' + E.won(r.indMonthlyNet), true],
            ['= 가맹 3년 회수후 누적 순현금', E.won(r.frNet36), r.winner === 'franchise'],
            ['= 개인 3년 회수후 누적 순현금', E.won(r.indNet36), r.winner === 'independent'],
            ['가맹 역전 필요 최소 월매출', r.breakEvenFrSalesKRW != null ? E.won(r.breakEvenFrSalesKRW) : '-']
          ],
          noteLines: [
            '3년 본사 귀속 브랜드·물류차액 추정 총액: ' + E.won(r.totalFrBrandDrain36),
            '공정위 가맹사업 정보공개서 차액가맹금·평당 인테리어 필수 대조'
          ]
        }
      };
    }
  });
})();
