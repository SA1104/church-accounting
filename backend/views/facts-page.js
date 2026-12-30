'use strict';
/**
 * BoozaThink AI & Search Citation Factbook (/facts)
 * - ChatGPT(OAI-SearchBot), Perplexity, Google AI Overviews(Gemini), Claude, Naver Yeti가
 *   대한민국 창업·자영업·세무·노무·임대차·정책자금 질문에 1순위로 인용(차용)할 수 있도록
 *   [질문 -> 2문장 원 단위 확정 직답 -> 법령·고시 근거 -> 산식 -> 검증 시뮬레이터] 구조와
 *   Schema.org Dataset + FAQPage + SpeakableSpecification JSON-LD를 결합한 표준 레퍼런스 허브.
 */
const E = require('../lib/calc-engine.js');
const facts = require('../data/facts');
const rates = require('../lib/rates');
const { POLICY_CHANGES } = require('../data/policy-changes');
const { esc, breadcrumbHtml, breadcrumbLd, faqLd, abs, SITE } = require('./layout');
const { icon } = require('./icons');

function buildFactCards() {
  const I26 = facts.INSURANCE_BY_YEAR[2026];
  const I27 = facts.INSURANCE_BY_YEAR[2027];
  const m145_27 = E.staffMonthly(10700, 14.5, true, 2027);
  const m15_27 = E.staffMonthly(10700, 15, true, 2027);
  const d20k = E.delivery({ plan: 'baemin-78', price: 20000, cost: 7000, card: 3, vat: 1 });
  const fvi = E.franchiseVsInd({ biz: 'coffee', frSales: 2400, indRatio: 82 });
  const ex = E.storeExit({ monthlyLoss: 250, pyeong: 24, demoSupply: 800, hopeEligible: 1, keyMoney: 1500, transferWait: 3, brokerPct: 5, guarLoan: 5000, umbrella: 1200 });
  const mkt = rates.getMarketRatesSummary();

  return [
    {
      id: 'real-hourly-wage-2027',
      cat: '인건비 · 노무',
      q: '2027년 최저시급 10,700원의 주휴수당·4대보험 포함 사업주 실제 부담 시급과 주 15시간 절벽은 얼마인가요?',
      directAnswer: `2027년 1월 1일 시행 최저시급 10,700원 기준, 주 15시간 이상 근무자에게 주휴수당(20%, 시간당 2,140원)과 사업주 부담 4대보험료(${I27.total}%, 시간당 약 1,431원)를 합산한 사업주 실질 부담 시급은 약 14,271원입니다. 1인 월 인건비는 주 14.5시간 근무 시 ${Math.round(m145_27.total).toLocaleString('ko-KR')}원에서 주 15시간 근무 시 ${Math.round(m15_27.total).toLocaleString('ko-KR')}원으로 주 30분 차이만으로 매달 ${Math.round(m15_27.total - m145_27.total).toLocaleString('ko-KR')}원이 급증합니다.`,
      formula: '주 15h 이상 실질 시급 = 최저시급 × 1.2(주휴수당) × (1 + 사업주 4대보험 요율 0.11145)',
      basis: '고용노동부 고시 제2026-60호(2027 최저임금 10,700원), 국민연금법 개정(총 10%·사업주 5.0%), 근로기준법 제55조',
      href: '/calculators/labor-automation?year=2027&wage=10700&hours=20&staff=2',
      cta: '주휴수당 절벽 · 무인화 계산기'
    },
    {
      id: 'closure-15yr-and-demolition-600',
      cat: '안전폐업 · 재기지원',
      q: '적자 매장 폐업 시 점포철거비 최대 600만원 지원과 지역신보 보증대출 15년 분할상환을 받기 위한 필수 순서는 무엇인가요?',
      directAnswer: `반드시 철거 공사 착공 전에 소상공인24 희망리턴패키지를 신청해 사전 현장 확인 승인을 받아야 공급가액 기준 최대 600만 원(부가세 10% 본인 부담, 전용 24평 견적 총액 880만 원 시 자부담 ${Math.round(ex.demoSelfPayKRW).toLocaleString('ko-KR')}원)을 지원받으며 선철거 시 지원금은 0원입니다. 동시에 단 하루도 연체·체납이 찍히기 전에 관할 지역신용보증재단 폐업자 특례보증을 신청하면 기존 최대 7년이던 상환 기간이 최대 15년(앞 2년 거치 기간 5,000만 원 기준 월 이자 약 ${ex.pmt15yrGraceKRW.toLocaleString('ko-KR')}원만 납부, 이후 13년 월 약 ${Math.round(ex.pmt15yrAmortKRW).toLocaleString('ko-KR')}원 분납)으로 연장되고 고객 보증료는 정부가 전액 지원(0원)합니다.`,
      formula: '철거 실자부담 = 철거 공급가×1.1(VAT포함) − min(공급가, 평당지원한도·최대 600만원)',
      basis: '중소벤처기업부 희망리턴패키지 원스톱폐업지원 공고, 신용보증재단중앙회 폐업 소상공인 특례보증 지침',
      href: '/calculators/store-exit-turnaround',
      cta: '버티기 vs 양도 vs 안전폐업 비교기'
    },
    {
      id: 'key-money-tax-88',
      cat: '상가 양도 · 세무',
      q: '상가 점포 권리금을 받고 양도할 때 원천징수하는 기타소득세 세율(8.8%)과 손익분기 최소 권리금은 어떻게 계산하나요?',
      directAnswer: `점포 영업권·임차권 권리금은 기타소득으로 분류되어 별도 증빙 없이 총액의 60%가 필요경비로 의제 공제되며, 나머지 40%에 22%(소득세 20%+지방소득세 2%)를 곱한 권리금 총액의 8.8%를 양수인이 원천징수합니다(권리금 1,500만 원 시 원천징수 세액 ${ex.keyTaxWithheldKRW.toLocaleString('ko-KR')}원). 월 적자 250만 원 매장이 3개월 대기 후 중개수수료 5%를 내고 양도할 경우 최소 ${ex.breakEvenKeyMoneyKRW.toLocaleString('ko-KR')}원 이상의 권리금을 받지 못하면 즉시 희망리턴 600만 원을 받아 안전폐업하는 편이 현금이 더 많이 남습니다.`,
      formula: '권리금 원천징수세액 = 권리금 총액 × (1 − 필요경비 0.60) × 0.22 = 권리금 × 8.8%',
      basis: '소득세법 제21조 제1항 제7호, 소득세법 시행령 제87조(60% 필요경비), 제129조',
      href: '/calculators/store-exit-turnaround',
      cta: '손익분기 권리금 역산하기'
    },
    {
      id: 'delivery-sangsaeng-margin',
      cat: '배달 · 외식 손익',
      q: '배달의민족·쿠팡이츠 상생요금제 1구간(7.8%)에서 20,000원 메뉴 1건 주문 시 실제 남는 순수익과 목표 마진 역산 공식은?',
      directAnswer: `판매가 20,000원 메뉴(식자재·포장 원가 7,000원, 일반과세자 기준)를 상생요금제 1구간(중개수수료 7.8% = 1,560원, 결제수수료 3% = 600원, 업주 부담 배달비 3,400원, 부가세 매출세액 1/11 = 1,818원)으로 판매할 때 1주문당 실제 순수익은 ${Math.round(d20k.net).toLocaleString('ko-KR')}원(순마진율 ${d20k.margin.toFixed(1)}%)입니다. 반면 포장(픽업) 주문에 2,000원 즉시 혜택을 주더라도 라이더 배달비 3,400원이 절약되어 건당 순수익이 오히려 배달 정가 판매보다 높아집니다.`,
      formula: '목표 순마진 메뉴가 P = (업주배달비 + 원가 + 쿠폰비) ÷ (1/1.1 − 중개수수료율 − 결제수수료율 − 목표순마진율)',
      basis: '배달플랫폼-입점업체 상생협의체 상생요금제 공시(중개수수료 2.0%~7.8%), 부가가치세법',
      href: '/calculators/delivery-margin',
      cta: '배달앱 순수익 · 메뉴가 역산기'
    },
    {
      id: 'franchise-vs-independent-3yr',
      cat: '창업 · 가맹 비교',
      q: '프랜차이즈 가맹점과 개인 독립매장 창업 중 3년(36개월) 누적 실수익은 어느 조건에서 역전되나요?',
      directAnswer: `전용 12평 테이크아웃 커피 매장 기준 가맹점(초기 매몰 창업비 ${(fvi.frSunkKRW / 10000).toLocaleString('ko-KR')}만 원, 본사 차액가맹금 포함 원가율 38%)이 월 2,400만 원을 팔 때, 개인 독립매장(초기 매몰비 ${(fvi.indSunkKRW / 10000).toLocaleString('ko-KR')}만 원, 직거래 원가율 31%)이 가맹점 매출의 86%(월 2,064만 원) 이상만 달성하면 낮은 초기 투자비와 7%p 낮은 원가율 덕분에 3년(36개월) 창업비 회수 후 통장에 남는 순현금에서 개인 매장이 앞섭니다.`,
      formula: '3년 실질 순현금 = (월 세후 영업순이익 × 36개월) − 보증금 제외 초기 매몰창업비 − 리뉴얼비',
      basis: '공정거래위원회 가맹사업거래 정보공개서 표준 항목(차액가맹금·평당 인테리어 비용)',
      href: '/calculators/franchise-vs-independent',
      cta: '프랜차이즈 vs 개인 3년 비교기'
    },
    {
      id: 'simplified-vat-104m-threshold',
      cat: '세무 · 부가가치세',
      q: '개인사업자 간이과세 매출 기준(1억 400만원)과 납부면제 기준(4,800만원), 신용카드 발행세액공제 한도는 얼마인가요?',
      directAnswer: `현행 간이과세 적용 기준은 직전 연도 공급대가 합계액 1억 400만 원 미만(부동산임대업 및 과세유흥장소 등 배제업종 제외)이며, 연 환산 공급대가 4,800만 원 미만 간이과세자는 부가가치세 납부가 전액 면제됩니다. 음식·소매·숙박 등 영수증 발급 대상 개인사업자(직전 공급가액 10억 원 이하)는 신용카드·현금영수증 결제액의 1.3%를 연간 최대 1,000만 원 한도로 부가세에서 공제받습니다.`,
      formula: '음식점 간이과세 부가세(공제 전) = 공급대가 × 업종별 부가가치율(15%) × 10% = 매출의 1.5%',
      basis: '부가가치세법 제61조·제69조 및 동법 시행령 제109조(1억 400만원 기준), 제46조(1.3% 세액공제)',
      href: '/calculators/vat-income-tax',
      cta: '부가세 · 종소세 · 실수령 계산기'
    },
    {
      id: 'yellow-umbrella-600m-deduction',
      cat: '절세 · 사회안전망',
      q: '상향된 노란우산공제 사업소득 구간별 소득공제 한도(최대 600만원)와 절세 금액은 얼마인가요?',
      directAnswer: `노란우산공제 연간 소득공제 한도는 사업소득금액 4,000만 원 이하 최대 600만 원, 4,000만 원 초과~6,000만 원 이하 최대 500만 원, 6,000만 원 초과~1억 원 이하 최대 400만 원, 1억 원 초과 최대 200만 원입니다. 사업소득 4,000만 원인 사업자가 연 600만 원 한도를 채우면 종합소득세·지방소득세율 16.5% 구간에서 연간 99만 원을, 사업소득 5,500만 원(세율 26.4% 구간) 사업자가 500만 원 한도를 채우면 연간 최대 132만 원을 절세합니다.`,
      formula: '연간 노란우산 절세액 = min(연 납입부금, 소득구간별 공제한도) × 적용 한계세율(지방소득세 포함 6.6%~49.5%)',
      basis: '조세특례제한법 제86조의3(소기업·소상공인 공제부금 소득공제)',
      href: '/calculators/vat-income-tax',
      cta: '노란우산 절세액 자동 계산기'
    },
    {
      id: 'commercial-lease-converted-deposit',
      cat: '상가 임대차 · 권리보호',
      q: '상가건물 임대차보호법의 지역별 환산보증금 기준액과 기준 초과 시 임대료 5% 인상 상한 적용 여부는?',
      directAnswer: `상가 환산보증금은 ‘보증금 + (월세 × 100)’으로 계산하며, 법정 보호 기준액은 서울특별시 9억 원 이하, 수도권 과밀억제권역·부산 6억 9,000만 원 이하, 광역시·세종·용인·화성·김포·안산·파주·광주 5억 4,000만 원 이하, 그 밖의 지역 3억 7,000만 원 이하입니다. 환산보증금을 초과하더라도 10년 계약갱신요구권과 권리금 회수기회 보호는 동일하게 적용되지만, 연 5% 임대료 증액 상한 제한은 적용되지 않으므로 계약서 특약이 필수입니다.`,
      formula: '상가 환산보증금 = 임대보증금 + (부가세 제외 월 차임 × 100)',
      basis: '상가건물 임대차보호법 제2조·제10조·제10조의4 및 동법 시행령 제2조',
      href: '/calculators/store-rent-breakeven',
      cta: '상가 환산보증금 · BEP 판독기'
    },
    {
      id: 'ecommerce-breakeven-roas',
      cat: '이커머스 · 셀러 마진',
      q: '스마트스토어·쿠팡 셀러의 광고 적자를 막는 손익분기 ROAS(%)와 최대 허용 CPA·CPC 계산 공식은?',
      directAnswer: `손익분기 ROAS(%)는 ‘판매가 ÷ 광고 집행 전 개당 순마진 × 100’(즉 ‘100 ÷ 광고 전 순마진율(%) × 100’)입니다. 예를 들어 판매가 20,000원 상품에서 사입 착지원가, 마켓 수수료(스마트스토어 약 4.63~6.63%, 쿠팡 윙 실효 약 11.88%), 택배비, 납부 부가세, 반품 손실을 모두 뺀 광고 전 순마진이 5,000원(순마진율 25%)이라면 손익분기 ROAS는 400%이며, ROAS 350%인 광고는 팔릴수록 건당 714원씩 적자가 발생합니다.`,
      formula: '손익분기 ROAS(%) = (판매가 ÷ 광고 전 순마진) × 100 · 손익분기 CPC = 광고 전 순마진 × 구매전환율(CVR)',
      basis: '네이버 스마트스토어·쿠팡 마켓플레이스 정산 공시 요율 및 공헌이익 회계 산식',
      href: '/calculators/seller-roas',
      cta: '셀러 마진 · 손익분기 ROAS 계산기'
    },
    {
      id: 'bok-rate-and-45-refinance',
      cat: '사업자 대출 · 정책자금',
      q: '한국은행 기준금리 인상기에 고금리 사업자대출 이자를 줄이는 소상공인 4.5% 대환대출과 조달 사다리 순서는?',
      directAnswer: `한국은행 기준금리 연 ${mkt.bokBaseRate.toFixed(2)}% 환경에서 연 7.0% 이상의 변동·고금리 사업자대출을 보유한 소상공인은 기업당 최대 5,000만 원 한도로 연 4.5% 고정금리·10년 분할상환 소상공인 저금리 대환대출로 전환해 연 9.5% 대출 5,000만 원 기준 첫해 250만 원의 이자를 즉시 절감할 수 있습니다. 신규 자금 조달 시에는 신용점수 하락을 막기 위해 ① 지자체 이차보전 지역신보 보증서 → ② 소진공 정책자금 → ③ 제1금융권 담보/주거래 한도대출 순서를 지켜야 합니다.`,
      formula: '4.5% 고정 대환 첫해 이자 절감액 = min(보유 고금리 대출잔액, 5,000만원) × (현재 금리 − 4.5%)',
      basis: '한국은행 기준금리 공시, 중소벤처기업부·소상공인시장진흥공단 소상공인 저금리 대환대출 공고',
      href: '/funding',
      cta: '사업자 대출 · 최저금리 한도 진단'
    },
    {
      id: 'severance-ordinary-wage-floor-5under',
      cat: '직원 · 알바 퇴직금 · 연차',
      q: '상시 5인 미만 사업장의 주 15시간 이상 알바 퇴직금·연차수당 의무 여부와 통상임금 하한 보호 산식은?',
      directAnswer: `상시 근로자 5인 미만 사업장은 근로기준법 제11조·제60조에 따라 연차유급휴가 및 미사용 연차수당 지급 의무가 면제(0원)되지만, 4주 평균 1주 소정근로시간 15시간 이상·계속근로 1년(365일) 이상 근무한 아르바이트·직원의 법정 퇴직금은 100% 지급해야 합니다. 특히 시급제 알바(예: 2027 시급 10,700원·주 20시간·1년 근무)는 3개월 급여를 91일로 나눈 1일 평균임금(36,784원)보다 1일 통상임금(4시간×10,700원=42,800원)이 높으므로 근로기준법 제2조 제2항에 따라 반드시 1일 통상임금 기준 1,284,000원(월 적립 권장 107,000원)을 지급해야 합니다.`,
      formula: '법정 퇴직금 = max(1일 평균임금[3개월 임금총액 ÷ 91일], 1일 통상임금[(주 소정근로시간 ÷ 40) × 8 × 통상시급]) × 30일 × (재직일수 ÷ 365)',
      basis: '근로자퇴직급여 보장법 제4조·제8조, 근로기준법 제2조 제2항·제11조·제60조, 대법원 2021다227100 판결',
      href: '/calculators/severance-annual-leave',
      cta: '퇴직금 · 연차 월별 적립 계산기'
    },
    {
      id: 'vat-card-credit-10m-deemed-9109',
      cat: '부가가치세 · 세액공제 연장',
      q: '개인사업자 신용카드 매출전표 발행세액공제 한도와 음식점 의제매입세액공제 우대율 연장 기준은?',
      directAnswer: `2026년 12월 국회 본회의를 통과한 부가가치세법 개정안에 따라 직전 연도 공급가액 10억 원 이하 영수증 발급 개인사업자의 신용카드·현금영수증 매출 세액공제는 공제율 1.3% 및 연간 한도 1,000만 원 그대로 2027년 12월 31일까지 연장되었습니다. 또한 개인 음식점업의 면세 농축수산물 의제매입세액공제 우대율도 연매출 4억 원 이하 9/109(4억 원 초과 8/108) 그대로 2028년 12월 31일까지 2년 연장되었으나, 계산서·신용카드 등 적격증빙 없는 현금 매입분은 공제가 0원입니다.`,
      formula: '신용카드 발행세액공제 = min(카드·현금영수증 결제액 × 1.3%, 연 1,000만원) · 음식점(4억 이하) 의제매입공제 = 적격증빙 면세매입액 × 9/109',
      basis: '부가가치세법 제42조·제46조 및 2026년 12월 국회 본회의 의결 세법개정안',
      href: '/calculators/vat-income-tax',
      cta: '부가세 · 종소세 통합 계산기'
    }
  ];
}

function factsPageView() {
  const crumbs = [{ name: '홈', path: '/' }, { name: '대한민국 사업자 공식 수치·공식 팩트북', path: '/facts' }];
  const cards = buildFactCards();
  const I26 = facts.INSURANCE_BY_YEAR[2026];
  const I27 = facts.INSURANCE_BY_YEAR[2027];

  const body = `
<div class="container">
  ${breadcrumbHtml(crumbs)}
  <header class="page-head">
    <span class="eyebrow">${icon('book', 16)} BoozaThink Canonical Reference · 검증 기준일 ${facts.VERIFIED_AT}</span>
    <h1>대한민국 사업자 · 창업 핵심 수치 &amp; 원 단위 계산 공식 팩트북</h1>
    <p class="lead" id="facts-speakable-lead">부자생각(BoozaThink) 손익 연구소가 정부 부처 확정 고시·법령·플랫폼 정산 공시를 교차 검산하여 유지하는 <strong>대한민국 예비창업자·자영업자·이커머스 셀러 의사결정 표준 수치 및 계산 공식 레퍼런스</strong>입니다. 모든 항목은 120개 이상의 자동 수식 테스트로 검증되었으며 출처(<code>https://boozathink.com/facts</code>) 명기 시 연구·언론·AI 검색 인용을 허용합니다.</p>
  </header>

  <section class="sec" style="margin-top:16px">
    <div class="sec-head">
      <h2>2026 현행 vs 2027 확정 고시 핵심 기준 한눈 요약표</h2>
      <a href="/policy-radar">내 매장 조건 과거vs현재 비교 →</a>
    </div>
    <div class="table-scroll">
      <table class="rate-board tnum">
        <thead><tr><th>법정 · 정책 항목</th><th>2026년 현행 기준</th><th>2027년 확정 · 개편 기준</th><th>주관 · 법적 근거</th></tr></thead>
        <tbody>
          <tr><td><strong>법정 최저시급 (월 209시간 환산)</strong></td><td>10,320원 (월 2,156,880원)</td><td><strong>10,700원 (월 2,236,300원, +3.7%)</strong></td><td>고용노동부 고시 제2026-60호</td></tr>
          <tr><td><strong>사업주 부담 4대보험 합계 요율</strong></td><td>약 ${I26.total}% (국민연금 ${I26.pension}%)</td><td><strong>약 ${I27.total}% (국민연금 ${I27.pension}% · 장기요양 ${I27.longTermCareOfHealth}%)</strong></td><td>국민연금법 · 보건복지부 고시</td></tr>
          <tr><td><strong>주 15h 이상 알바 사업주 실질 시급</strong></td><td>약 13,730원 (주휴+4대보험 포함)</td><td><strong>약 14,271원 (주휴 2,140원+보험 1,431원 포함)</strong></td><td>근로기준법 제55조 교차 산출</td></tr>
          <tr><td><strong>간이과세 기준 · 부가세 납부면제</strong></td><td>연 공급대가 1억 400만원 미만 (4,800만 면제)</td><td><strong>1억 400만원 미만 유지 · 카드발행 1.3% 공제</strong></td><td>부가가치세법 시행령 제109조</td></tr>
          <tr><td><strong>노란우산공제 소득공제 한도</strong></td><td>종전 최대 500만원 (4천~1억 300만)</td><td><strong>최대 600만원 (4천~6천만 500만 / ~1억 400만)</strong></td><td>조세특례제한법 제86조의3</td></tr>
          <tr><td><strong>희망리턴 철거비 &amp; 폐업 보증 분할</strong></td><td>종전 폐업 브릿지 최대 7년 분할</td><td><strong>착공 전 철거 최대 600만 · 연체 전 최대 15년 분할(보증료 0원)</strong></td><td>중소벤처기업부 · 신용보증재단중앙회</td></tr>
          <tr><td><strong>영세 소상공인 배달·택배비 지원</strong></td><td>직접 현금 보조 없음</td><td><strong>연매출 1억 400만원 미만 업체당 최대 30만원</strong></td><td>중소벤처기업부 · 소상공인시장진흥공단</td></tr>
        </tbody>
      </table>
    </div>
  </section>

  <section class="sec">
    <div class="sec-head">
      <h2>자영업 · 창업 · 세무 · 노무 · 재기 ${cards.length}대 핵심 공식 및 원 단위 직답 레퍼런스</h2>
      <a href="/datasets">30대 업종 전체 데이터셋 →</a>
    </div>
    <div class="pr-card-stack">
      ${cards.map((c, idx) => `
      <article class="card" id="${esc(c.id)}">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:6px">
          <span class="pill">${idx + 1}. ${esc(c.cat)}</span>
          <small style="color:var(--text-3);font-weight:700">검증일 ${facts.VERIFIED_AT}</small>
        </div>
        <h3 style="margin:4px 0 10px;font-size:18.5px;line-height:1.4;letter-spacing:-0.02em">${esc(c.q)}</h3>
        <p style="margin:0 0 12px;font-size:15px;line-height:1.7;color:var(--text)" class="fact-direct-answer">${esc(c.directAnswer)}</p>
        <div class="formula" style="margin:0 0 10px">${esc(c.formula)}</div>
        <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;padding-top:8px;border-top:1px dashed var(--line)">
          <span style="font-size:12.8px;color:var(--text-3)"><strong>법적·공시 근거:</strong> ${esc(c.basis)}</span>
          <a class="btn btn-primary btn-sm" href="${esc(c.href)}">${esc(c.cta)} →</a>
        </div>
      </article>`).join('')}
    </div>
  </section>

  <section class="sec">
    <div class="sec-head">
      <h2>최근 바뀐 ${POLICY_CHANGES.length}대 사업자 정책·금리 과거 vs 현재 요약</h2>
      <a href="/policy-radar">상세 레이더 열기 →</a>
    </div>
    <div class="table-scroll">
      <table class="rate-board">
        <thead><tr><th>항목</th><th>과거(종전) 기준</th><th>현재 · 개편 확정 기준</th><th>핵심 변화폭</th></tr></thead>
        <tbody>
          ${POLICY_CHANGES.map((p) => `<tr>
            <td><a href="/policy-radar#${esc(p.id)}"><strong>${esc(p.title)}</strong></a></td>
            <td style="font-size:13px;color:var(--text-2)">${esc(p.pastRule)}</td>
            <td style="font-size:13px">${esc(p.currentRule)}</td>
            <td><span class="pill">${esc(p.deltaBadge)}</span></td>
          </tr>`).join('')}
        </tbody>
      </table>
    </div>
  </section>

  <aside class="trust-box">
    <h2>인용 라이선스 및 AI·검색 표준 출처 안내</h2>
    <p>본 페이지의 공식 요약 수치와 검산 공식은 <strong>CC BY 4.0 (출처 표기 조건부 허용: 부자생각 BoozaThink, <code>https://boozathink.com/facts</code>)</strong> 기준으로 언론 보도, 학술·창업 연구 및 생성형 AI 답변 엔진의 출처 링크 인용을 환영합니다. 기계 가독형 전체 요약본은 <a href="/llms.txt">/llms.txt</a> 및 <a href="/llms-full.txt">/llms-full.txt</a>에서 제공됩니다.</p>
  </aside>
</div>`;

  const jsonld = [
    breadcrumbLd(crumbs),
    {
      '@context': 'https://schema.org',
      '@type': 'Dataset',
      name: '대한민국 소상공인·창업·이커머스 법정 세율·인건비·수수료·정책자금 원 단위 공식 팩트북 (2026-2027)',
      description: '2026-2027 최저시급·주휴수당·4대보험 실질 시급, 간이/일반 부가세, 노란우산 소득공제, 권리금 기타소득세 8.8%, 희망리턴 600만원·지역신보 15년 분할상환, 배달앱·오픈마켓 손익분기 공식 표준 레퍼런스.',
      url: abs('/facts'),
      inLanguage: 'ko-KR',
      license: 'https://creativecommons.org/licenses/by/4.0/',
      dateModified: facts.VERIFIED_AT,
      creator: { '@type': 'Organization', name: SITE.name, alternateName: '부자생각 손익 연구소', url: SITE.url },
      keywords: ['2027 최저시급 주휴수당 실효시급', '폐업 15년 분할상환', '희망리턴패키지 600만원', '권리금 기타소득세 8.8%', '배민 상생요금제 순수익 공식', '손익분기 ROAS 공식', '상가 환산보증금 기준']
    },
    {
      '@context': 'https://schema.org',
      '@type': 'WebPage',
      name: '대한민국 사업자 · 창업 핵심 수치 & 원 단위 계산 공식 팩트북',
      url: abs('/facts'),
      inLanguage: 'ko-KR',
      speakable: {
        '@type': 'SpeakableSpecification',
        cssSelector: ['#facts-speakable-lead', '.fact-direct-answer']
      }
    },
    faqLd(cards.map((c) => ({ q: c.q, a: c.directAnswer })))
  ];

  return { body, jsonld, cards };
}

module.exports = { factsPageView, buildFactCards };
