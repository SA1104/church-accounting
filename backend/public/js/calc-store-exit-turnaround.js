/* 8. 적자·만기 매장 버티기 vs 권리금 양도 vs 정부지원 안전폐업 3갈래 비교기 */
(function () {
  'use strict';
  var E = window.BTEngine, C = window.BTCalc;
  if (!E || !C) return;

  C.mount({
    slug: 'store-exit-turnaround',
    defaults: {
      monthlyLoss: 250, remainMonths: 12, deposit: 3000, pyeong: 24,
      demoSupply: 800, hopeEligible: 1, keyMoney: 1500, transferWait: 3,
      brokerPct: 5, guarLoan: 5000, umbrella: 1200
    },
    render: function (s, h, srv) {
      if (!srv || !srv.r) return {};
      var r = srv.r;
      h.setHeroStatus(r.status);
      var exitHead = r.bestKey === 'transfer' ? '권리금 양도 우위' : (r.bestKey === 'safe_close' ? '즉시 정석 안전폐업 우위' : '계약 만기까지 영업 유지');
      var exitCond = r.bestKey === 'transfer' ? (r.transferWait + '개월 내 양수인 매칭 시') : (r.bestKey === 'safe_close' ? '희망리턴 600만 + 15년 분할 특례' : '');
      h.setHtml('bestLabelHtml', h.esc(exitHead) + (exitCond ? '<span class="rh-verdict-cond">' + h.esc(exitCond) + '</span>' : ''));
      h.setOut('bestCash', E.won(r.bestCashKRW));
      h.setOut('savedVsHold', (r.cashSavedVsHoldKRW >= 0 ? '+' : '') + E.won(r.cashSavedVsHoldKRW));

      h.setOut('pathACash', E.won(r.pathACashKRW));
      h.setOut('pathBCash', E.won(r.pathBCashKRW));
      h.setOut('pathCCash', E.won(r.pathCCashKRW));
      h.setOut('delay167', '−' + E.won(r.avgDelay167LossKRW));

      h.setHtml('beKeyHtml',
        '양수인을 구하는 <strong class="tnum">' + r.transferWait + '개월</strong> 동안 빠져나갈 대기 적자(<strong class="tnum">' + E.won(r.waitLossKRW) +
        '</strong>)와 권리금 기타소득세 원천징수 8.8%(<strong class="tnum">' + E.won(r.keyTaxWithheldKRW) + '</strong>)·수수료(<strong class="tnum">' + E.won(r.brokerFeeKRW) +
        '</strong>)를 모두 감안하면, 최소 <strong class="tnum">' + E.won(r.breakEvenKeyMoneyKRW) +
        '</strong> 이상의 권리금을 받을 수 없을 때는 지체 없이 <strong>희망리턴패키지 사전 승인 후 안전폐업</strong>하는 편이 현금이 더 남습니다.');

      h.setHtml('demoHtml',
        '철거 견적 총액 <strong class="tnum">' + E.won(r.demoTotalKRW) + '</strong>(VAT <strong class="tnum">' + E.won(r.demoVatKRW) +
        '</strong> 포함) 중 착공 전 희망리턴 승인 시 국비 <strong class="tnum">' + E.won(r.hopeGrantKRW) +
        '</strong>을 지원받아 사장님 실자부담은 <strong class="tnum">' + E.won(r.demoSelfPayKRW) + '</strong>(' +
        (r.lossMonthlyKRW > 0 ? '적자 중단 ' + E.fmt(r.demoPaybackMonths, 1) + '개월 만에 회수' : '부가세 등 실비') + ')으로 줄어듭니다.');

      h.setOut('guarLoanOut', E.won(r.guarLoanKRW));
      h.setOut('pmt7yr', E.won(r.pmt7yrKRW) + '/월');
      h.setOut('pmt15Grace', E.won(r.pmt15yrGraceKRW) + '/월 (이자만)');
      h.setOut('pmt15Amort', E.won(r.pmt15yrAmortKRW) + '/월 · 보증료 0원');
      h.setOut('guarNote',
        '폐업 신고 전·연체 발생 전에 관할 지역신용보증재단(보증드림) 폐업자 특례보증을 신청하면 첫 2년 동안 매달 약 ' +
        E.won(r.first2YrMonthlyReliefKRW) + '의 상환 현금 유출을 줄이고 고객 보증료(연 약 ' + E.won(r.oldAnnualGuarFeeKRW) + ')도 전액 정부가 지원합니다.');

      h.setChart('exitBars', h.compareBarSvg([
        { label: '① 만기까지 버티기', value: r.pathACashKRW, color: '#ef4444' },
        { label: '② 권리금 받고 양도', value: r.pathBCashKRW, color: r.bestKey === 'transfer' ? '#0e9f6e' : '#3182f6' },
        { label: '③ 즉시 안전폐업', value: r.pathCCashKRW, color: r.bestKey === 'safe_close' ? '#0e9f6e' : '#3182f6' }
      ]));

      return {
        benchPayload: { calculator: 'store-exit-turnaround', industry: 'food', monthly_saving_krw: Math.max(0, Math.round(r.cashSavedVsHoldKRW)) },
        compare: {
          defaultTitle: '월적자 ' + r.monthlyLoss + '만 · 권리금 ' + r.keyMoney + '만(' + r.transferWait + '개월)',
          metrics: [
            { label: '최적 경로 확보 현금', val: Math.round(r.bestCashKRW), unit: '원', higherIsBetter: true },
            { label: '손익분기 최소 권리금', val: Math.round(r.breakEvenKeyMoneyKRW), unit: '원', higherIsBetter: false },
            { label: '버티기 대비 방어 현금', val: Math.round(r.cashSavedVsHoldKRW), unit: '원', higherIsBetter: true }
          ]
        },
        receipt: {
          filename: 'boozathink-store-exit-turnaround-receipt.png',
          subtitle: '매장 버티기 vs 권리금 양도 vs 안전폐업 진단서',
          heroLabel: '재기 종잣돈을 가장 많이 지키는 선택',
          heroValue: r.bestKey === 'transfer' ? '권리금 양도 (' + E.won(r.pathBCashKRW) + ')' : (r.bestKey === 'safe_close' ? '즉시 안전폐업 (' + E.won(r.pathCCashKRW) + ')' : '만기 유지'),
          heroSub: '손익분기 최소 권리금 ' + E.won(r.breakEvenKeyMoneyKRW) + ' · 버티기 대비 +' + E.won(r.cashSavedVsHoldKRW),
          rows: [
            ['현재 월 적자 / 남은 계약기간', E.manwon(r.monthlyLoss) + ' / ' + r.remainMonths + '개월'],
            ['① 만기 버티기 후 남는 현금', E.won(r.pathACashKRW)],
            ['② 권리금 양도 실수령(세금8.8%·복비 차감후)', E.won(r.pathBCashKRW), r.bestKey === 'transfer'],
            ['③ 즉시 안전폐업(희망리턴 적용후) 현금', E.won(r.pathCCashKRW), r.bestKey === 'safe_close'],
            ['철거 총액 / 국비지원 / 내 실자부담', E.manwon(Math.round(r.demoTotalKRW / 10000)) + ' / −' + E.manwon(Math.round(r.hopeGrantKRW / 10000)) + ' / ' + E.won(r.demoSelfPayKRW)],
            ['= 안전폐업보다 유리한 최소 권리금', E.won(r.breakEvenKeyMoneyKRW), true],
            ['지역신보 15년 특례 앞 2년 월 납입액', E.won(r.pmt15yrGraceKRW) + ' (보증료 0원)', true]
          ],
          noteLines: [
            '철거 착공 전 소상공인24 희망리턴 사전 승인 필수 (선철거 시 0원)',
            '연체·체납 0일 상태에서 관할 지역신보 15년 특례보증 & 노란우산 희망통장 신청'
          ]
        }
      };
    }
  });
})();
