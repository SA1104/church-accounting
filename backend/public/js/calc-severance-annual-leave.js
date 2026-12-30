/* 9. 직원·알바 퇴직금(통상임금 하한) & 5인 미만/이상 연차수당 · 월별 적립 계산기 */
(function () {
  'use strict';
  var E = window.BTEngine, C = window.BTCalc;
  if (!E || !C) return;

  C.mount({
    slug: 'severance-annual-leave',
    defaults: {
      year: '2027', wage: 10700, hours: 20, months: 12,
      size5: '0', exact365: 1, usedLeave: 0, extraMonthly: 0, staffCount: 2
    },
    onBeforeCalc: function (s, changedKey, h) {
      if (changedKey === 'year') {
        var nextMin = String(s.year) === '2026' ? 10320 : 10700;
        if (Number(s.wage) === 10320 || Number(s.wage) === 10700) {
          s.wage = nextMin;
          if (h && h.form) {
            h.form.querySelectorAll('[data-bind="wage"]').forEach(function (el) { el.value = nextMin; });
          }
        }
      }
    },
    render: function (s, h, srv) {
      if (!srv || !srv.r) return {};
      var r = srv.r;
      h.setHeroStatus(r.status);

      var heroTitle = r.sevEligible ? E.won(r.exitLumpPerStaffKRW) : '0원 (법정 미발생)';
      h.setOut('heroTitle', heroTitle);
      h.setOut('staffSummary', r.sevEligible
        ? ('1인 매달 ' + E.won(r.monthlyReservePerStaffKRW) + ' 적립 권장 · ' + r.staffCount + '명 총 충당금 ' + E.won(r.exitLumpTotalKRW) + ' (매장 월 ' + E.won(r.monthlyReserveTotalKRW) + ')')
        : '주 15시간 미만 또는 계속근로 1년 미만 구간은 법정 퇴직금이 발생하지 않습니다.');

      h.setOut('sevLegal', E.won(r.sevLegalKRW));
      h.setOut('sevAvg', E.won(r.sevByAvgKRW));
      h.setOut('leaveDaysLbl', r.size5 === 1 ? r.unusedLeaveDays + '일' : '5인미만 면제');
      h.setOut('leavePay', E.won(r.leavePayKRW));
      h.setOut('monthlyRes', E.won(r.monthlyReservePerStaffKRW) + '/월');

      if (r.sevEligible && r.ordinaryBoostApplied) {
        h.setHtml('ordTrapHtml',
          '단순히 최근 3개월 급여를 91일로 나눈 1일 평균임금(<strong class="tnum">' + E.won(r.avgDailyWageKRW) +
          '</strong>)보다 1일 통상임금(<strong class="tnum">' + E.won(r.ordDailyWageKRW) +
          '</strong>)이 더 높습니다! <strong>근로기준법 제2조 제2항</strong>에 따라 반드시 통상임금 기준(<strong class="tnum">' + E.won(r.sevLegalKRW) +
          '</strong>)으로 지급해야 하며, 평균임금으로 잘못 주면 <strong class="tnum">' + E.won(r.ordinaryGapKRW) + '</strong> 과소지급(임금체불)이 됩니다.');
      } else if (r.sevEligible) {
        h.setHtml('ordTrapHtml',
          '퇴직 전 3개월 1일 평균임금(<strong class="tnum">' + E.won(r.avgDailyWageKRW) +
          '</strong>)이 1일 통상임금 이상이므로 평균임금 기준 <strong class="tnum">' + E.won(r.sevLegalKRW) + '</strong>을 퇴사 후 14일 이내 지급하면 적법합니다.');
      } else {
        h.setHtml('ordTrapHtml',
          '현재 1주 소정근로시간(<strong class="tnum">' + r.hours + '시간</strong>) 또는 근속기간(<strong class="tnum">' + r.months +
          '개월</strong>)이 법정 퇴직금 발생 요건(주 15시간 이상 &amp; 1년 이상) 미만이어서 법정 퇴직금은 <strong class="tnum">0원</strong>입니다.');
      }

      if (r.size5 === 0) {
        h.setHtml('leaveRuleHtml',
          '<strong>상시 5인 미만 사업장</strong>은 퇴직금 지급 의무는 100% 동일하지만, <strong>근로기준법 제11조·제60조에 따라 연차유급휴가 및 미사용 연차수당 지급 의무가 법적으로 면제(0원)</strong>되어 5인 이상 매장 대비 1인당 약 <strong class="tnum">' +
          E.won(r.savedBy5UnderKRW) + '</strong>의 연차수당 부담이 없습니다.');
      } else {
        h.setHtml('leaveRuleHtml',
          '<strong>상시 5인 이상 사업장</strong>은 미사용 연차 <strong class="tnum">' + r.unusedLeaveDays +
          '일</strong>분(<strong class="tnum">' + E.won(r.leavePayKRW) +
          '</strong>)을 정산해야 합니다. (대법원 2021다227100 판례: 만 1년 365일만 채우고 퇴사 시 최대 11일, 366일 이상 근무 시 최대 26일 발생)');
      }

      h.setOut('ann145', E.won(r.annual145KRW));
      h.setOut('ann150', E.won(r.annual150KRW));
      h.setOut('cliffGap', '+' + E.won(r.cliff30MinAnnualGapKRW));
      h.setOut('allInMonth', E.won(r.monthlyAllInPerStaffKRW) + '/월');

      h.setChart('sevBars', h.compareBarSvg([
        { label: '주 14.5h 1년 총부담', value: r.annual145KRW, color: '#0e9f6e' },
        { label: '주 15.0h 1년 총부담(퇴직포함)', value: r.annual150KRW, color: '#ef4444' },
        { label: '현재(' + r.hours + 'h) 1년 환산 총부담', value: r.monthlyAllInPerStaffKRW * 12, color: '#3182f6' }
      ]));

      return {
        benchPayload: { calculator: 'severance-annual-leave', industry: 'food', monthly_reserve_krw: Math.round(r.monthlyReserveTotalKRW) },
        compare: {
          defaultTitle: r.year + '년 주 ' + r.hours + 'h · ' + r.months + '개월 (' + (r.size5 ? '5인이상' : '5인미만') + ')',
          metrics: [
            { label: '1인 퇴사 정산 목돈', val: Math.round(r.exitLumpPerStaffKRW), unit: '원', higherIsBetter: false },
            { label: '매장 전체 월 적립 권장액', val: Math.round(r.monthlyReserveTotalKRW), unit: '원', higherIsBetter: false },
            { label: '진짜 시간당 인건비', val: Math.round(r.realHourlyCostKRW), unit: '원', higherIsBetter: false }
          ]
        },
        receipt: {
          filename: 'boozathink-severance-reserve-receipt.png',
          subtitle: '직원·알바 법정 퇴직금 & 연차수당 월별 적립 진단서',
          heroLabel: r.staffCount + '명 퇴사 충당 총액 & 월별 적립 권장액',
          heroValue: E.won(r.exitLumpTotalKRW) + ' (월 ' + E.won(r.monthlyReserveTotalKRW) + ')',
          heroSub: '1인 퇴직금 ' + E.won(r.sevLegalKRW) + ' + 연차 ' + E.won(r.leavePayKRW) + ' · 진짜 시급 ' + E.won(r.realHourlyCostKRW),
          rows: [
            ['근로 조건 / 사업장 규모', r.year + '년 시급 ' + E.won(r.wage) + ' · 주 ' + r.hours + 'h · ' + r.months + '개월 / ' + (r.size5 ? '5인 이상' : '5인 미만')],
            ['1일 평균임금 vs 1일 통상임금', E.won(r.avgDailyWageKRW) + ' vs ' + E.won(r.ordDailyWageKRW)],
            ['1인 법정 퇴직금 (통상임금 보호 반영)', E.won(r.sevLegalKRW), true],
            ['1인 미사용 연차수당', r.size5 ? E.won(r.leavePayKRW) + ' (' + r.unusedLeaveDays + '일)' : '0원 (5인 미만 법적 면제)'],
            ['= 1인 퇴사 시 14일 내 지급 총액', E.won(r.exitLumpPerStaffKRW), true],
            ['매달 별도 통장 적립 권장액 (' + r.staffCount + '명)', E.won(r.monthlyReserveTotalKRW) + '/월', true],
            ['주 14.5h vs 15.0h 1년 총부담 격차', '+' + E.won(r.cliff30MinAnnualGapKRW)]
          ],
          noteLines: [
            '근로기준법 제2조 제2항: 1일 통상임금이 평균임금보다 높으면 통상임금으로 퇴직금 산정',
            '월급 내 퇴직금 분할 지급 약정은 무효 — 사장님 별도 적립 통장에 매월 이체 보관 권장'
          ]
        }
      };
    }
  });
})();
