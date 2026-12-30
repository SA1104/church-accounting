'use strict';
const E = require('../lib/calc-engine.js');
const { esc, CALCULATORS, breadcrumbHtml, breadcrumbLd, faqHtml, faqLd, abs, SITE, freeOpenBanner } = require('./layout');
const { icon } = require('./icons');
const facts = require('../data/facts');
const { PERSONAS } = require('../data/start-timeline');
const { POLICY_CHANGES, RADAR_VERIFIED_AT } = require('../data/policy-changes');
const monetizeSlot = require('./monetize-slot');

function fmtDate(d) { const [y, m, dd] = String(d).split('-'); return `${y}년 ${Number(m)}월 ${Number(dd)}일`; }

function articleCard(a, cat) {
  return `<a class="a-card card" href="/bible/${a.slug}"><span class="a-cat">${cat ? `${icon(cat.iconKey || 'book', 14)} ${esc(cat.short)}` : ''}</span><h3>${esc(a.title)}</h3><p>${esc(a.description)}</p><span class="a-meta">${a.readingMinutes}분 읽기 · ${fmtDate(a.updatedAt)} 업데이트</span></a>`;
}

function miniCalc(m) {
  const def = E.MINI[m.type];
  if (!def) return '';
  const values = {};
  def.inputs.forEach((i) => { values[i[0]] = m.values && m.values[i[0]] != null ? Number(m.values[i[0]]) : (i[2] + i[3]) / 2; });
  const rows = E.mini(m.type, values);
  const id = 'mc-' + m.type;
  return `<aside class="mini-calc card" data-mini="${esc(m.type)}" id="${id}" aria-label="${esc(m.title)}">
  <div class="mc-head"><span class="pill">${icon('sliders', 13)} 3초 미니 계산기</span><h3>${esc(m.title)}</h3></div>
  <div class="mc-body">
    <div class="mc-inputs">${def.inputs.map(([k, label, min, max, step, unit]) => {
      const v = values[k];
      const lo = Math.min(min, v), hi = Math.max(max, v);
      return `<div class="mc-field"><label for="${id}-${k}">${esc(label)} <output class="tnum" data-mc-val="${k}">${E.fmt(v, 2)}${esc(unit)}</output></label><input type="range" id="${id}-${k}" data-mc="${k}" min="${lo}" max="${hi}" step="${step}" value="${v}" data-unit="${esc(unit)}"></div>`;
    }).join('')}</div>
    <dl class="mc-out tnum" data-mc-out>${rows.map((r) => `<div class="${r[2] || ''}"><dt>${esc(r[0])}</dt><dd>${esc(r[1])}</dd></div>`).join('')}</dl>
  </div>
  <a class="btn btn-primary mc-cta" href="${esc(m.cta.href)}">${esc(m.cta.label)} →</a>
</aside>`;
}

function home(ctx) {
  const { categories, byCategory, articles } = ctx;
  const is2027 = facts.currentYearMode() >= 2027;
  const sample = E.delivery({ plan: 'baemin-78', price: 20000, cost: 7000 });
  const masterCalc = CALCULATORS[0];
  const partCalcs = CALCULATORS.slice(1);
  const faq = [
    { q: 'BoozaThink는 누가, 어떤 목적으로 만든 프로그램인가요?', a: 'BoozaThink는 예비 창업가와 자영업 사장님, 이커머스 셀러가 계약서에 도장을 찍기 전과 매달 정산서를 받아 들 때 단 하나의 누락 항목 없이 실제 순수익과 자금 동선을 검증할 수 있도록 만든 실전 손익·자금 연구소입니다. 창업·운영 현장의 실무 경험 위에 정밀 수식 검증 엔진을 결합하여 진심을 담아 설계했습니다.' },
    { q: '창업 풀코스 설계와 부분별 손익 계산기는 어떻게 다른가요?', a: `창업 풀코스 A-to-Z 설계(/calculators/startup-master)는 업종을 고르면 보증금·인테리어·권리금·키오스크 보조금·계절별 12개월 매출 변동·부가세·종소세·대출 원리금까지 1년 전체 현금흐름을 처음부터 끝까지 시뮬레이션합니다. 반면 ${partCalcs.length}대 상황별 정밀 계산기는 프랜차이즈 vs 개인 3년 비교, 알바 퇴직금·연차 적립, 매장 양도 vs 안전폐업, 배달 메뉴가 역산, 셀러 ROAS처럼 당장 부딪힌 세부 이슈를 10초 만에 정밀 진단합니다.` },
    { q: '최신 세법·최저임금·금융 금리 데이터는 어떻게 반영되나요?', a: '소상공인시장진흥공단, 국세청, 고용노동부, 한국은행·은행연합회 등 공식 기관의 최신 확정 고시 데이터를 기준으로 연산하며, 당해 현행 요율과 차기 확정 고시 요율은 하단 데이터 각주에 기준 연도와 검증일을 투명하게 명기합니다.' },
    { q: '회원가입이나 비용이 필요한가요? 연말 이후 유료로 전환되나요?', a: '웹에서 제공하는 10대 정밀 계산기와 4대 조견표, A·B·C안 조건 비교, 영수증·비교표 이미지 저장 기능은 2027년 공식 운영정책에 따라 회원가입 없이 상시 무료로 개방됩니다(금융기관·소진공 제출용 15p 정밀 사업계획 PDF 리포트와 B2B 전용 위젯만 별도 Pro 트랙으로 분리 운영). 입력하시는 매출·원가·보증금·대출액은 서버 데이터베이스에 원본 저장되지 않고 연산 즉시 휘발 처리됩니다.' }
  ];
  const body = `
<section class="hero hero-instant" id="bt-instant-hero">
  <div class="container">
    <div class="ih-top">
      <div>
        <span class="eyebrow">${icon('compass', 15)} 회원가입 없이 0.1초 즉시 계산 · 최신 정부 고시 반영</span>
        <h1>내 가게 <em>진짜 남는 돈</em>, 지금 바로 찍어보세요</h1>
      </div>
      <div class="ih-quick-links">
        <a class="btn btn-sm" href="/checkup">${icon('check', 15)} 30초 숨은 지원금 진단</a>
        <a class="btn btn-sm" href="/calculators/startup-master">${icon('compass', 15)} 30업종 창업 풀코스 설계</a>
        <a class="btn btn-sm" href="/tables">${icon('layers', 15)} 실수령 조견표</a>
      </div>
    </div>

    <div class="ih-tabs" role="tablist" aria-label="즉시 손익 영수증 계산 모드">
      <button type="button" class="ih-tab is-on" role="tab" aria-selected="true" data-ih-tab="delivery"><span class="ih-tab-sub">1. 배달 · 포장</span><strong>1주문 순수익</strong></button>
      <button type="button" class="ih-tab" role="tab" aria-selected="false" data-ih-tab="severance"><span class="ih-tab-sub">2. 2027 시급</span><strong>주휴 · 퇴직금</strong></button>
      <button type="button" class="ih-tab" role="tab" aria-selected="false" data-ih-tab="tax"><span class="ih-tab-sub">3. 연매출 세금</span><strong>월 실수령액</strong></button>
    </div>

    <div class="ih-workbench">
      <div class="ih-controls card">
        <div class="ih-mob-live tnum" aria-live="polite">
          <span id="ih-mob-lbl">1건 튀겨서 남는 순수익</span>
          <strong id="ih-mob-val">3,622원 (18.1%)</strong>
        </div>
        <div data-ih-pane="delivery">
          <div class="ih-group">
            <span class="ih-lbl">메뉴 판매가 선택</span>
            <div class="ih-chips">
              <button type="button" class="ih-chip" data-d-price="15000">15,000원</button>
              <button type="button" class="ih-chip is-on" data-d-price="20000" aria-pressed="true">20,000원 (치킨)</button>
              <button type="button" class="ih-chip" data-d-price="25000">25,000원</button>
              <button type="button" class="ih-chip" data-d-price="32000">32,000원</button>
            </div>
          </div>
          <div class="ih-group">
            <span class="ih-lbl">주문 채널 · 수수료 구간</span>
            <div class="ih-chips">
              <button type="button" class="ih-chip is-on" data-d-plan="baemin-78" aria-pressed="true">배민 7.8% + 배달 3,400원</button>
              <button type="button" class="ih-chip" data-d-plan="coupang-98">쿠팡 9.8% + 배달 2,900원</button>
              <button type="button" class="ih-chip" data-d-plan="pickup-0">포장 픽업 (배달비 0원)</button>
            </div>
          </div>
          <div class="ih-group">
            <label class="ih-lbl" for="ih-d-cogs">식자재 · 포장박스 원가율 <strong id="ih-d-cogs-out" class="tnum">35% (7,000원)</strong></label>
            <input type="range" id="ih-d-cogs" min="20" max="55" step="1" value="35">
          </div>
          <div class="ih-group">
            <span class="ih-lbl">가게부담 쿠폰 · 노출 광고비</span>
            <div class="ih-chips">
              <button type="button" class="ih-chip" data-d-promo="0">0원 (쿠폰 없음)</button>
              <button type="button" class="ih-chip" data-d-promo="1000">1,000원</button>
              <button type="button" class="ih-chip is-on" data-d-promo="2000" aria-pressed="true">2,000원</button>
              <button type="button" class="ih-chip" data-d-promo="3000">3,000원</button>
            </div>
          </div>
        </div>

        <div data-ih-pane="severance" hidden>
          <div class="ih-group">
            <span class="ih-lbl">1주 소정근로시간 (2027 시급 10,700원 기준)</span>
            <div class="ih-chips">
              <button type="button" class="ih-chip" data-s-hours="14.5">주 14.5시간 (절벽 직전)</button>
              <button type="button" class="ih-chip is-on" data-s-hours="15" aria-pressed="true">주 15시간 (주휴·퇴직 발생!)</button>
              <button type="button" class="ih-chip" data-s-hours="20">주 20시간</button>
              <button type="button" class="ih-chip" data-s-hours="40">주 40시간 (풀타임)</button>
            </div>
          </div>
          <div class="ih-group">
            <span class="ih-lbl">사업장 상시 근로자 규모</span>
            <div class="ih-chips">
              <button type="button" class="ih-chip is-on" data-s-size5="0" aria-pressed="true">5인 미만 매장 (연차 면제)</button>
              <button type="button" class="ih-chip" data-s-size5="1">5인 이상 매장 (연차 포함)</button>
            </div>
          </div>
          <div class="ih-group">
            <span class="ih-lbl">동일 조건 근무 인원</span>
            <div class="ih-chips">
              <button type="button" class="ih-chip is-on" data-s-staff="1" aria-pressed="true">1명</button>
              <button type="button" class="ih-chip" data-s-staff="2">2명</button>
              <button type="button" class="ih-chip" data-s-staff="3">3명</button>
            </div>
          </div>
        </div>

        <div data-ih-pane="tax" hidden>
          <div class="ih-group">
            <span class="ih-lbl">연간 총매출 (공급대가 기준)</span>
            <div class="ih-chips">
              <button type="button" class="ih-chip" data-t-sales="4500">4,500만 (면제)</button>
              <button type="button" class="ih-chip" data-t-sales="9600">9,600만 (간이)</button>
              <button type="button" class="ih-chip is-on" data-t-sales="12000" aria-pressed="true">1.2억 (일반전환!)</button>
              <button type="button" class="ih-chip" data-t-sales="24000">2.4억</button>
              <button type="button" class="ih-chip" data-t-sales="40000">4억</button>
            </div>
          </div>
          <div class="ih-group">
            <label class="ih-lbl" for="ih-t-exp">매입원가 + 인건비·월세 총경비율 <strong id="ih-t-exp-out" class="tnum">63%</strong></label>
            <input type="range" id="ih-t-exp" min="40" max="85" step="1" value="63">
          </div>
          <div class="ih-group">
            <span class="ih-lbl">노란우산 소득공제 (최대 연 600만 공제)</span>
            <div class="ih-chips">
              <button type="button" class="ih-chip is-on" data-t-umb="50" aria-pressed="true">월 50만 납입 (절세 ON)</button>
              <button type="button" class="ih-chip" data-t-umb="0">미가입 (0원)</button>
            </div>
          </div>
        </div>
      </div>

      <div class="ih-receipt-panel">
        <div class="ih-receipt tnum" aria-live="polite">
          <div class="ih-r-head">
            <strong id="ih-r-title">배달 · 포장 1주문 손익 영수증</strong>
            <span id="ih-r-sub">배민 1구간 (7.8% + 배달비 3,400원)</span>
          </div>
          <div class="ih-r-body" id="ih-r-rows">
            <div class="ih-r-line"><span>고객 결제금액</span><strong>20,000원</strong></div>
            <div class="ih-r-line"><span>식자재·포장 원가 (35%)</span><strong>−7,000원</strong></div>
            <div class="ih-r-line"><span>중개 + 결제수수료</span><strong>−2,160원</strong></div>
            <div class="ih-r-line"><span>사장님 부담 배달비</span><strong>−3,400원</strong></div>
            <div class="ih-r-line"><span>가게쿠폰 · 노출비</span><strong>−2,000원</strong></div>
            <div class="ih-r-line"><span>매출부가세 예수금 (1/11)</span><strong>−1,818원</strong></div>
          </div>
          <div class="ih-r-total">
            <span id="ih-r-tot-lbl">1건 튀겨서 남는 순수익</span>
            <strong id="ih-r-tot-val" data-tone="warn">3,622원 (18.1%)</strong>
          </div>
          <p class="ih-r-note" id="ih-r-badge">하루 40건·고정비 230만 차감 시 월 실수령 147만원 (내 시급 4,701원)</p>
        </div>
        <div class="ih-actions">
          <a class="btn btn-primary" id="ih-deep-btn" href="/calculators/delivery-margin?plan=baemin-78&amp;price=20000&amp;cost=7000&amp;promo=2000&amp;orders=40&amp;days=26&amp;fixed=2300000">내 가게 원가·주문수로 정밀 역산하기 →</a>
          <div class="ih-sub-actions">
            <button type="button" class="btn btn-sm" id="ih-share-btn">${icon('share', 14)} 이 영수증 결과 복사·공유</button>
            <a class="btn btn-sm" id="ih-table-link" href="/tables/delivery-app-net-profit-table">가격별 순수익표 보기</a>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<div class="container">
  ${freeOpenBanner('hero')}
  <section class="triage-box" aria-label="10초 고민별 빠른 진단">
    <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px">
      <div>
        <span class="pill">${icon('sliders', 13)} 10초 고민별 바로가기 · 10대 정밀 시뮬레이터</span>
        <h2 style="margin:6px 0 0;font-size:20px;letter-spacing:-0.02em">오늘 사장님께 가장 급한 숫자부터 바로 찍어보세요</h2>
      </div>
      <button type="button" class="btn btn-sm" data-open-search="">${icon('search', 15)} 전체 키워드 검색 (/)</button>
    </div>
    <div class="triage-grid">
      <a class="triage-item" href="/checkup">
        <small>${is2027 ? '2027 사업자 필수 · 30초 검진' : '연말·신년 필수 · 30초 검진'}</small>
        <strong>놓친 지원금 · 세금 통합진단</strong>
        <span>${is2027 ? '배달·택배 30만·카드 1,000만·대환·퇴직금 합산!' : '바우처 55만·카드 1,000만·대환·퇴직금 한 번에!'}</span>
      </a>
      <a class="triage-item" href="/calculators/severance-annual-leave">
        <small>신규 출시 · 요청 1위(118표)</small>
        <strong>알바 퇴직금 · 5인미만 연차</strong>
        <span>통상임금 역전 함정 &amp; 매달 떼어둘 퇴직적립액</span>
      </a>
      <a class="triage-item" href="/calculators/franchise-vs-independent">
        <small>인기 계산기 · 3년 통장 비교</small>
        <strong>프랜차이즈 vs 개인창업</strong>
        <span>물류마진·로열티 빼고 3년 뒤 어디가 더 남을까?</span>
      </a>
      <a class="triage-item" href="/calculators/store-exit-turnaround">
        <small>안전 퇴로 · 손익분기 역산</small>
        <strong>버티기 vs 양도 vs 안전폐업</strong>
        <span>권리금 세금 8.8% vs 철거 600만+15년 분할 역산</span>
      </a>
      <a class="triage-item" href="/policy-radar">
        <small>${is2027 ? '2027 확정 정책 · 금리' : '12월 국회 확정 반영'}</small>
        <strong>바뀐 정책 · 세법 레이더</strong>
        <span>${is2027 ? '정책자금 4.55조 · 카드 1,000만 · 시급 10,700원' : '바우처 마감 연장 · 카드 1,000만 · 2027 정책자금'}</span>
      </a>
      <a class="triage-item" href="/tables">
        <small>1초 직답 · 4대 숫자표</small>
        <strong>실수령 · 세금 빠른 조견표</strong>
        <span>2027 시급·퇴직금 · 배민 2만원 · 매출별 세금 · 권리금 표</span>
      </a>
    </div>
  </section>

  <section class="sec">
    <div class="sec-head">
      <h2>화제의 실전 영수증 브리핑 — 쇼츠 속 숫자, 내 가게 조건으로 바로 대입하기</h2>
      <a href="https://www.youtube.com/@BoozaThink" target="_blank" rel="noopener">공식 유튜브 @BoozaThink 전체 보기 →</a>
    </div>
    <p class="sec-desc">부자생각 유튜브·쇼츠에서 해부한 실제 영수증 수치와 가격·시간별 조견표가 그대로 세팅되어 있습니다. 클릭 한 번으로 내 매장 메뉴가·근무시간·매출로 바꿔 계산해 보세요.</p>
    <div class="yt-hub-grid">
      <a class="yt-hub-card" href="/tables/delivery-app-net-profit-table">
        <span class="yt-pill">화제의 쇼츠 · 2만원 영수증</span>
        <h3>“배민으로 20,000원 치킨 시키면 사장님 통장엔 3,622원?” 메뉴 가격별 순수익 조견표</h3>
        <p>원가 7,000원·수수료 2,160원·배달비 3,400원·가게쿠폰 2,000원·부가세를 뺀 건당 마진과 가격별 정산표</p>
        <span class="cc-cta">2만원 치킨 영수증 &amp; 가격별 표 보기 →</span>
      </a>
      <a class="yt-hub-card" href="/tables/2027-part-time-pay-severance-table">
        <span class="yt-pill">최고 조회 · 알바 퇴직금</span>
        <h3>“5인 미만인데 1년 알바 퇴직금 100% 의무?” 2027 시급 10,700원 월급·주휴·퇴직금 표</h3>
        <p>주 14.5시간 vs 15시간 1년 396만 원 격차와 주 10~40시간 근무시간별 세전 월급·월별 퇴직적립액 조견표</p>
        <span class="cc-cta">근무시간별 월급·퇴직금 표 보기 →</span>
      </a>
      <a class="yt-hub-card" href="/calculators/store-exit-turnaround?monthlyLoss=250&amp;pyeong=24&amp;demoSupply=800&amp;guarLoan=5000&amp;hopeEligible=1">
        <span class="yt-pill">최신 브리핑 · 안전 퇴로</span>
        <h3>“적자 가게 접는데 당장 5,880만 원?” 순서 하나로 갈리는 철거 600만 + 15년 분할</h3>
        <p>평균 16.7개월 폐업 지연의 출혈을 멈추는 착공 전 희망리턴 사전 승인과 연체 전 지역신보 15년 특례 비교</p>
        <span class="cc-cta">24평 식당 사례 그대로 계산 →</span>
      </a>
      <a class="yt-hub-card" href="/calculators/labor-automation?year=2027&amp;wage=10700&amp;hours=20&amp;staff=2&amp;cut=14.5">
        <span class="yt-pill">인건비 브리핑 · 2027 고시</span>
        <h3>“알바생이 사장보다 더 가져갑니다” 2027 시급 10,700원의 진짜 체감 인건비 해부</h3>
        <p>주휴수당·4대보험·연차·퇴직 적립까지 얹힌 주 15시간 절벽과 시간표 재설계·테이블오더 회수 개월 수</p>
        <span class="cc-cta">내 매장 시간표 대입하기 →</span>
      </a>
      <a class="yt-hub-card" href="/calculators/franchise-vs-independent?biz=coffee&amp;frSales=2400&amp;indRatio=82">
        <span class="yt-pill">창업 비교 · 요청 1위</span>
        <h3>유명 저가커피 가맹점 월매출 2,400만 vs 내 브랜드 개인카페 1,968만, 3년 뒤 승자는?</h3>
        <p>초기 인테리어 단가 차이와 본사 물류 차액가맹금·로열티를 모두 뺀 36개월 통장 잔고 정면 승부</p>
        <span class="cc-cta">업종별 3년 실수익 비교 →</span>
      </a>
      <a class="yt-hub-card" href="/policy-radar#pr-impact-sim">
        <span class="yt-pill">금리 · 지원금 레이더</span>
        <h3>기준금리 3.25% 시대, 가만히 있으면 연 142만 원 손해 vs 챙기면 +268만 원 방어</h3>
        <p>4.5% 고정금리 대환, 영세 배달·택배비 30만 원, 노란우산 소득공제 600만 원 상향 과거 vs 현재 비교</p>
        <span class="cc-cta">과거 vs 현재 체감기 열기 →</span>
      </a>
    </div>
  </section>

  <section class="sec">
    <div class="sec-head"><h2>지금 내 상황에 딱 맞는 곳부터 시작해 보세요</h2><a href="/start-guide">창업 첫 1년 순서표 보기 →</a></div>
    <div class="calc-grid calc-grid-6">
      ${PERSONAS.map((ps) => `<a class="calc-card card" href="/start-guide?persona=${encodeURIComponent(ps.id)}">
        <span class="pill" style="align-self:flex-start">${esc(ps.tabLabel)}</span>
        <h3 style="margin-top:6px">${esc(ps.title)}</h3>
        <p style="font-size:13.5px">${esc(ps.monitoredQuestions[0])}</p>
        <span class="cc-cta">꼭 챙길 준비물 · 계산기 보기 →</span>
      </a>`).join('')}
    </div>
  </section>

  <section class="sec">
    <div class="sec-head"><h2>창업 첫 단추부터 1년 결산까지 <span class="nw">(계약 전 필독)</span></h2><a href="/start-guide">32가지 전체 순서표 →</a></div>
    <div class="cat-calc-stack">
      <a class="cat-calc card" href="/start-guide" style="padding:24px">
        <span class="ico-box">${icon('book', 22)}</span>
        <div>
          <span class="pill">계약 전 ~ 첫 세금 신고 32단계</span>
          <h3 style="margin:7px 0 5px;font-size:20px">개인사업자 첫 1년 할 일 순서표 (사업자등록 · 통장 · 카드 · 세금)</h3>
          <p style="margin:0;color:var(--text-2);font-size:14.5px">정화조·전기 용량 확인과 계약서 방어 문구 → 일반과세 등록(인테리어 부가세 환급) → 사업자 통장·카드 홈택스 등록 → 한전·통신비 부가세 전환 → 매달 원천세·1월/7월 부가세·12월 노란우산·5월 종소세까지 날짜 순서대로 알기 쉽게 안내합니다.</p>
        </div>
        <span class="cc-cta">1년 순서표 열기 →</span>
      </a>
      <a class="cat-calc card" href="/calculators/${masterCalc.slug}" style="padding:24px">
        <span class="ico-box">${icon(masterCalc.iconKey, 22)}</span>
        <div>
          <span class="pill">30대 업종 · 12개월 손익 · 대출 올인원</span>
          <h3 style="margin:7px 0 5px;font-size:20px">${esc(masterCalc.name)}</h3>
          <p style="margin:0;color:var(--text-2);font-size:14.5px">업종을 고르면 일반적인 원가율과 성수기·비수기 12개월 매출 차이, 키오스크 국비보조, 부가세·종소세, 대출 원리금 상환 후 실제로 손에 쥐는 1년 수익과 손님 모으는 팁까지 한 번에 계산합니다.</p>
        </div>
        <span class="cc-cta">전체 수익 계산하기 →</span>
      </a>
    </div>
  </section>

  <section class="sec">
    <div class="sec-head"><h2>수시 모니터링 · 최근 바뀐 사업자 정책·금리 (과거 기준 vs 현재 기준)</h2><a href="/policy-radar">${POLICY_CHANGES.length}대 변화 전체 비교 &amp; 내 매장 영향 계산 →</a></div>
    <p class="sec-desc">한국은행 기준금리, 정책자금·보증 상환 특례, 지원금, 최저시급·세법 변화를 수시로 추적해 종전 기준과 바뀐 기준의 원 단위 손익 차이를 알려드립니다. (최신 점검 ${RADAR_VERIFIED_AT})</p>
    <div class="a-grid">
      ${POLICY_CHANGES.slice(0, 3).map((pc) => `<a class="a-card card" href="/policy-radar#${esc(pc.id)}">
        <span class="a-cat">${icon('trendUp', 14)} ${esc(pc.statusBadge)} · ${esc(pc.categoryLabel)}</span>
        <h3>${esc(pc.title)}</h3>
        <p><strong>과거:</strong> ${esc(pc.pastRule.slice(0, 48))}… → <strong>현재:</strong> ${esc(pc.deltaBadge)}</p>
        <span class="cc-cta">과거 vs 현재 비교표 열기 →</span>
      </a>`).join('')}
    </div>
  </section>

  <section class="sec">
    <div class="sec-head"><h2>사업자금 마련 & 우리 가게 자리 알아보기</h2></div>
    <div class="calc-grid" style="grid-template-columns:repeat(auto-fit,minmax(300px,1fr))">
      <a class="calc-card card" href="/funding">
        <span class="ico-box">${icon('bank', 20)}</span>
        <h3>사업자 대출 · 정책자금 전략 라운지</h3>
        <p>정책자금·지역신보 이차보전·제1금융권 담보/신용·증권사 브릿지·인터넷은행 평균 금리 비교부터, 내 조건의 대출 가능 한도와 가장 싼 조달 순서(금리 사다리)를 즉시 진단합니다.</p>
        <span class="cc-cta">금리 비교 & 한도 진단 →</span>
      </a>
      <a class="calc-card card" href="/commercial-area">
        <span class="ico-box">${icon('mapPin', 20)}</span>
        <h3>우리 동네 상권 · 주변 경쟁가게 지도</h3>
        <p>들어가려는 골목·역세권 지도를 직접 찍어 반경 내 주변 점포 수와 주요 방문 연령대, 업종별 추천 자리를 확인합니다.</p>
        <span class="cc-cta">지도로 상권 살펴보기 →</span>
      </a>
    </div>
  </section>

  <section class="sec"><div class="sec-head"><h2>상황별로 즉시 검증하는 ${partCalcs.length}대 정밀 계산기</h2><a href="/calculators">전체 보기 →</a></div>
    <div class="calc-grid calc-grid-6">${partCalcs.map((c) => `<a class="calc-card card" href="/calculators/${c.slug}"><span class="ico-box">${icon(c.iconKey, 20)}</span><h3>${esc(c.short)}</h3><p>${esc(c.desc)}</p><span class="cc-cta">바로 계산 →</span></a>`).join('')}</div>
  </section>

  <section class="sec">${miniCalc({ type: 'delivery-compare', title: '같은 메뉴, 배달앱 요금제별로 얼마 남을까? (3초 비교)', values: { price: 20000, cost: 7000 }, cta: { href: '/calculators/delivery-margin?price=20000&cost=7000', label: '내 매장 업종·원가로 정밀 진단하기' } })}</section>

  ${categories.map((c) => `<section class="sec"><div class="sec-head"><h2 style="display:flex;align-items:center;gap:8px">${icon(c.iconKey, 20)} ${esc(c.name)}</h2><a href="/category/${c.slug}">카테고리 전체 →</a></div><p class="sec-desc">${esc(c.description)}</p><div class="a-grid">${(byCategory[c.slug] || []).slice(0, 3).map((a) => articleCard(a, c)).join('')}</div></section>`).join('')}

  <section class="sec prose why"><h2>진심을 담아 디테일을 완성하는 원칙</h2>
    <div class="why-grid">
      <div class="card">
        <h3>${icon('layers', 18)} 현장의 실무 경험 + 꼼꼼한 공식 검산</h3>
        <p>보온팩·용기 하나에 새는 포장원가, 여름·겨울 비수기 현금흐름 공백, 상가 환산보증금 초과 시 빠지는 5% 상한 특약까지. 실제 창업·운영 현장에서 겪는 시행착오를 정밀한 계산 공식으로 빠짐없이 검증했습니다.</p>
      </div>
      <div class="card">
        <h3>${icon('shield', 18)} 공식 데이터와 투명한 기준 각주</h3>
        <p>소상공인시장진흥공단, 공정거래위원회, 국세청, 고용노동부, 법제처, 은행연합회의 공식 기준을 따르며 모든 계산기 하단에 산식과 적용 고시 연도를 주석으로 투명하게 공개합니다.</p>
      </div>
      <div class="card">
        <h3>${icon('lock', 18)} 민감한 매출 정보 DB 비저장</h3>
        <p>사장님이 입력하시는 매출·원가·임대료·대출 잔액은 서버 데이터베이스에 원본 저장되지 않고 연산 즉시 휘발됩니다. 영업비밀 유출 걱정 없이 솔직한 숫자를 넣어 마음껏 비교해 보세요.</p>
      </div>
    </div>
  </section>
  ${faqHtml(faq)}
</div>`;
  const jsonld = [
    { '@context': 'https://schema.org', '@type': 'WebSite', name: '부자생각 (BoozaThink)', alternateName: ['부자생각', '부자생각 계산기', 'BoozaThink', '부자생각 사업자 손익·자금 연구소'], url: SITE.url, inLanguage: 'ko-KR', description: SITE.description },
    { '@context': 'https://schema.org', '@type': 'Organization', name: '부자생각 (BoozaThink)', alternateName: ['부자생각', '부자생각 계산기', 'BoozaThink', '부자생각 창업·손익 연구소'], url: SITE.url, logo: abs('/img/apple-touch-icon.png'), email: SITE.email, sameAs: ['https://www.youtube.com/@BoozaThink'] },
    { '@context': 'https://schema.org', '@type': 'ItemList', name: '부자생각 (BoozaThink) 실전 시뮬레이터', itemListElement: CALCULATORS.map((c, i) => ({ '@type': 'ListItem', position: i + 1, url: abs('/calculators/' + c.slug), name: c.name })) },
    faqLd(faq)
  ];
  return { body, jsonld };
}

function category(cat, ctx) {
  const list = ctx.byCategory[cat.slug] || [];
  const calcsInCat = CALCULATORS.filter((c) => c.category === cat.slug);
  const crumbs = [{ name: '홈', path: '/' }, { name: cat.name, path: '/category/' + cat.slug }];
  const body = `<div class="container">${breadcrumbHtml(crumbs)}
<header class="page-head"><span class="eyebrow">${icon(cat.iconKey || 'book', 16)} 카테고리 · 바이블 ${list.length}편 · 시뮬레이터 ${calcsInCat.length}종</span><h1>${esc(cat.name)}</h1><p class="lead">${esc(cat.intro)}</p></header>
<div class="cat-calc-stack">${calcsInCat.map((calc) => `<a class="cat-calc card" href="/calculators/${calc.slug}"><span class="ico-box">${icon(calc.iconKey, 20)}</span><div><strong>이 카테고리의 실전 시뮬레이터</strong><p>${esc(calc.name)}</p></div><span class="cc-cta">계산하기 →</span></a>`).join('')}</div>
<div class="a-grid">${list.map((a) => articleCard(a, cat)).join('')}</div>
<section class="prose"><h2>${esc(cat.short)} 바이블 읽는 순서</h2><ol>${list.map((a) => `<li><a href="/bible/${a.slug}">${esc(a.title)}</a> — ${esc(a.summary && a.summary[0] ? a.summary[0] : a.description)}</li>`).join('')}</ol>
<p>각 바이블은 공식 기관 고시와 플랫폼 공시를 기준으로 작성되었으며, 본문 중간의 3초 미니 계산기로 사장님 숫자를 바로 대입해 볼 수 있습니다.</p></section>
</div>`;
  const jsonld = [breadcrumbLd(crumbs), { '@context': 'https://schema.org', '@type': 'CollectionPage', name: cat.name, url: abs('/category/' + cat.slug), description: cat.description, inLanguage: 'ko-KR', hasPart: list.map((a) => ({ '@type': 'Article', headline: a.title, url: abs('/bible/' + a.slug) })) }];
  return { body, jsonld };
}

function article(a, ctx) {
  const cat = ctx.categoryBySlug[a.category];
  const calc = CALCULATORS.find((c) => a.miniCalc && a.miniCalc.cta && a.miniCalc.cta.href.startsWith('/calculators/' + c.slug)) || CALCULATORS.find((c) => c.slug === cat.calculator) || CALCULATORS[0];
  const crumbs = [{ name: '홈', path: '/' }, { name: cat.name, path: '/category/' + cat.slug }, { name: a.title, path: '/bible/' + a.slug }];
  const toc = a.sections.map((s, i) => `<li><a href="#s${i + 1}">${esc(s.heading)}</a></li>`).join('') + '<li><a href="#cases">실패·성공 사례</a></li><li><a href="#faq-h">자주 묻는 질문</a></li>';
  const sections = a.sections.map((s, i) => `<section id="s${i + 1}"><h2>${esc(s.heading)}</h2>${s.html}</section>${i === a.miniCalcAfter ? miniCalc(a.miniCalc) : ''}`).join('\n');
  const cases = `<section id="cases" class="cases"><h2>실제 사장님 사례로 보는 손익</h2>${a.cases.map((c) => `<div class="case case-${c.kind === 'fail' ? 'fail' : 'success'}"><span class="case-tag">${c.kind === 'fail' ? '실패 사례 분석' : '성공 전환 사례'}</span><h3>${esc(c.title.replace(/^(실패|성공)\s*사례\s*[:：]\s*/, ''))}</h3>${c.html}</div>`).join('')}</section>`;
  const related = (a.related || []).map((s) => ctx.bySlug[s]).filter(Boolean);
  const moreInCat = (ctx.byCategory[a.category] || []).filter((x) => x.slug !== a.slug && !related.includes(x));
  const rel = related.concat(moreInCat).slice(0, 4);
  const body = `<div class="container article-wrap">
${breadcrumbHtml(crumbs)}
<article class="article" itemscope itemtype="https://schema.org/Article">
  <header class="a-head">
    <a class="eyebrow" href="/category/${cat.slug}">${icon(cat.iconKey || 'book', 15)} ${esc(cat.name)}</a>
    <h1 itemprop="headline">${esc(a.title)}</h1>
    <p class="lead">${esc(a.lead)}</p>
    <p class="a-byline">BoozaThink 손익 연구소 · <time datetime="${a.publishedAt}" itemprop="datePublished">${fmtDate(a.publishedAt)}</time> 발행 · <time datetime="${a.updatedAt}" itemprop="dateModified">${fmtDate(a.updatedAt)}</time> 업데이트 · ${a.readingMinutes}분 읽기</p>
  </header>
  <div class="tldr card"><h2>핵심 요약</h2><ul>${a.summary.map((s) => `<li>${esc(s)}</li>`).join('')}</ul></div>
  <nav class="toc card" aria-label="목차"><h2>목차</h2><ol>${toc}</ol></nav>
  <div class="prose a-body" itemprop="articleBody">
    ${sections}
    ${cases}
  </div>
  <div class="cta-box card"><div><strong style="display:inline-flex;align-items:center;gap:6px">${icon(calc.iconKey, 17)} 내 숫자로 정밀하게 계산해 보세요</strong><p>${esc(calc.name)}</p></div><a class="btn btn-primary" href="${esc(a.miniCalc.cta.href)}">시뮬레이터 열기 →</a></div>
  <div class="share-strip" aria-label="가이드 핵심 요약 공유">
    <div class="share-strip-copy">
      <strong>동업자 · 주변 사장님께 이 핵심 기준을 공유해 보세요</strong>
      <span>클릭 한 번으로 핵심 요약과 시뮬레이터 연결 링크가 카톡·단톡방용으로 복사됩니다.</span>
    </div>
    <div class="share-strip-btns">
      <button type="button" class="btn btn-primary btn-sm" data-share-page="native" data-share-title="${esc(a.title)}" data-share-summary="${esc((a.summary && a.summary[0]) || a.description)}">${icon('share', 15)} 카톡 · 요약 공유</button>
      <button type="button" class="btn btn-sm" data-share-page="url">${icon('link', 15)} 링크 복사</button>
      <span class="toast" role="status" aria-live="polite" data-share-toast></span>
    </div>
  </div>
  ${monetizeSlot.renderArticleAdSlot()}
  ${faqHtml(a.faq)}
  <aside class="trust-box"><h2>자료 출처 및 기준일 안내</h2>
    <p><strong>데이터 검증 기준일:</strong> ${fmtDate(a.updatedAt)} · <strong>작성·검수:</strong> BoozaThink 손익 연구소 편집팀 (실무 경험 + 수식 검산 교차 확인)</p>
    <p><strong>공식 참고 기관:</strong> ${a.sources.map((s) => `<a href="${esc(s.url)}" rel="nofollow noopener" target="_blank">${esc(s.name)}</a>`).join(' · ')}</p>
    <p><strong>면책조항:</strong> 본 글의 수수료율·세율·보험요율·지원사업 조건은 작성 기준일의 최신 공시와 확정 고시를 바탕으로 정리한 일반 참고 자료이며, 개별 계약·공고 차수·세무 처리에 따라 달라질 수 있습니다. 세무·노무·법률·금융 자문을 대체하지 않습니다. 자세한 내용은 <a href="/terms-of-service">이용약관</a>과 <a href="/privacy-policy">개인정보처리방침</a>을 확인하세요.</p>
  </aside>
</article>
<section class="sec"><div class="sec-head"><h2>함께 읽으면 좋은 바이블</h2><a href="/category/${cat.slug}">${esc(cat.short)} 전체 →</a></div><div class="a-grid">${rel.map((x) => articleCard(x, ctx.categoryBySlug[x.category])).join('')}</div></section>
</div>`;
  const jsonld = [
    {
      '@context': 'https://schema.org', '@type': 'Article', headline: a.title, description: a.description, inLanguage: 'ko-KR',
      datePublished: a.publishedAt + 'T09:00:00+09:00', dateModified: a.updatedAt + 'T09:00:00+09:00', mainEntityOfPage: abs('/bible/' + a.slug),
      image: abs('/img/og-image.png'), articleSection: cat.name, keywords: (a.keywords || []).join(', '), wordCount: a.charCount,
      author: { '@type': 'Organization', name: 'BoozaThink 손익 연구소', url: abs('/about') },
      publisher: { '@type': 'Organization', name: 'BoozaThink', url: SITE.url, logo: { '@type': 'ImageObject', url: abs('/img/apple-touch-icon.png') } },
      isAccessibleForFree: true,
      speakable: { '@type': 'SpeakableSpecification', cssSelector: ['.a-head .lead', '.tldr'] },
      citation: a.sources.map((s) => s.url)
    },
    breadcrumbLd(crumbs),
    faqLd(a.faq)
  ];
  return { body, jsonld };
}

function bibleIndex(ctx) {
  const crumbs = [{ name: '홈', path: '/' }, { name: '실전 바이블', path: '/bible' }];
  const body = `<div class="container">${breadcrumbHtml(crumbs)}
<header class="page-head"><span class="eyebrow">${icon('book', 16)} BoozaThink 실전 바이블 ${ctx.articles.length}편</span><h1>사장님·셀러 실전 손익 바이블</h1><p class="lead">플랫폼 수수료 구조, 손익분기점, 정책자금·저금리 조달 순서, 인건비와 사업자 세금까지. 원 단위 계산 예시와 실제 현장 사례, 3초 미니 계산기가 들어 있는 심층 가이드를 카테고리별로 정리했습니다.</p><p class="footnote-meta">※ 최신 법령·고시 및 플랫폼 공시 기준 검증 (검증일 ${facts.VERIFIED_AT})</p></header>
${ctx.categories.map((c) => `<section class="sec"><div class="sec-head"><h2 style="display:flex;align-items:center;gap:8px">${icon(c.iconKey, 20)} ${esc(c.name)}</h2><a href="/category/${c.slug}">카테고리 →</a></div><div class="a-grid">${(ctx.byCategory[c.slug] || []).map((a) => articleCard(a, c)).join('')}</div></section>`).join('')}
</div>`;
  return { body, jsonld: [breadcrumbLd(crumbs)] };
}

function legalPage(slug, title, desc, inner, extraLd) {
  const crumbs = [{ name: '홈', path: '/' }, { name: title, path: '/' + slug }];
  const body = `<div class="container narrow">${breadcrumbHtml(crumbs)}<article class="prose legal"><h1>${esc(title)}</h1>${inner}</article></div>`;
  return { body, jsonld: [breadcrumbLd(crumbs)].concat(extraLd || []), title, desc };
}

function about(ctx) {
  return legalPage('about', 'BoozaThink 연구소 소개', '', `
<p class="lead">부자생각(BoozaThink)은 예비 창업가와 자영업 사장님, 이커머스 셀러가 막연한 기대 매출이 아니라 “실제로 통장에 남는 돈”과 “안전한 자금 계획”으로 의사결정할 수 있도록 진심을 담아 만든 손익·자금 연구소입니다.</p>
<h2>현장의 실무 경험과 꼼꼼한 숫자 검증의 결합</h2>
<p>창업과 사업 현장에는 겉으로 잘 보이지 않는 비용들이 곳곳에 숨어 있습니다. 메뉴 한 그릇에 따라붙는 보온용기 원가, 여름·겨울 계절 비수기의 현금흐름 공백, 환산보증금 기준을 넘겼을 때 사라지는 5% 임대료 인상 상한, 주 15시간을 넘는 순간 붙는 주휴수당과 4대보험, 그리고 대출 순서 하나 잘못 밟아 막혀버리는 저금리 보증 한도까지. 부자생각(BoozaThink)은 실제 현장의 경험에서 건져 올린 디테일을 정밀한 수식 검증으로 구현하여 ${CALCULATORS.length}종의 시뮬레이터, <a href="/funding">사업자 대출·정책자금 라운지</a>, <a href="/commercial-area">우리 동네 상권 · 지도 분석</a>, ${ctx.articles.length}편의 실전 바이블로 제공합니다.</p>
<h2>편집 및 수식 검증 4대 원칙</h2>
<ol>
  <li><strong>공식 출처 우선 및 기준 연도 각주 표기:</strong> 모든 요율과 한도는 정부 부처 고시·법령, 금융권 및 플랫폼 공식 공시를 1차 출처로 삼으며, 본문과 계산기 하단 주석에 적용 기준 연도와 검증일(${facts.VERIFIED_AT})을 투명하게 표기합니다.</li>
  <li><strong>120개 이상의 자동 수식 검산 통과 후 배포:</strong> 창업 12개월 계절 현금흐름, 부가세·종합소득세 누진세율, 주휴수당·4대보험, 프랜차이즈 3년 순현금, 권리금 양도 vs 안전폐업 손익분기까지 모든 계산 로직은 120개 이상의 자동화 검산 테스트를 100% 통과한 상태에서만 배포됩니다.</li>
  <li><strong>민감 입력값 무저장 휘발 원칙:</strong> 이용자가 입력하는 개별 매출·원가·보증금·대출액은 서버 데이터베이스에 원본 저장되지 않으며, A·B·C안 조건 비교 슬롯은 이용자 브라우저 로컬 저장소에만 보관됩니다.</li>
  <li><strong>편집 독립성 및 비(非)중개 원칙 준수:</strong> 불법 대출 브로커 알선이나 허위·과장 수익 보장 광고를 일절 배제하며, 광고 영역은 본문·계산 결과 영역과 명확히 구분합니다.</li>
</ol>
<h2>2027 공식 이용 정책 (웹 시뮬레이터 상시 무료 개방 &amp; Pro 트랙 분리)</h2>
<p>당초 2026년 12월 31일까지 한시 무료 개방으로 예고되었던 부자생각의 10대 웹 시뮬레이터 및 4대 숫자 조견표는, 최저시급 인상과 고금리 환경 속에서 예비창업자·자영업 사장님의 실패 없는 의사결정을 지원하기 위해 <strong>2027년 공식 운영정책에 따라 [웹 계산·비교·영수증 이미지 저장 전 기능 상시 무료 제공]</strong>으로 전환되었습니다. 유료 상품은 <strong>금융기관·소진공 정책자금 상담 및 동업 검토용 15페이지 정밀 사업계획 리포트 PDF</strong>와 <strong>창업교육기관·프랜차이즈·세무법인용 B2B 화이트라벨 위젯 라이선스</strong>(<a href="/partners">공식 제휴 안내</a>)에 한해 별도 Pro 트랙으로 분리 운영합니다.</p>
<h2>공식 공공데이터 참조 출처</h2>
<ul>${facts.SOURCES.map((s) => `<li><a href="${esc(s.url)}" rel="nofollow noopener" target="_blank">${esc(s.name)}</a></li>`).join('')}</ul>
<h2>운영 정보 및 한계 고지</h2>
<p>부자생각(BoozaThink)의 계산 결과와 콘텐츠는 일반적인 참고 정보이며 세무·노무·법률·금융 자문이나 대출 모집·중개가 아닙니다. 중요한 계약·신고·대출 실행 전에는 세무사, 공인노무사, 변호사, 협약 금융기관 등 전문가와 최종 확인하시기 바랍니다.</p>
<ul>
  <li>공식 웹사이트: <a href="${SITE.url}">${SITE.url}</a></li>
  <li>공식 유튜브 채널: <a href="https://www.youtube.com/@BoozaThink" rel="noopener" target="_blank">부자생각 (@BoozaThink)</a></li>
  <li>제휴 · 데이터 오류 제보: <a href="/contact">온라인 문의 창구</a> · <a href="mailto:${SITE.email}">${SITE.email}</a></li>
</ul>
<p>관련 문서: <a href="/privacy-policy">개인정보처리방침</a> · <a href="/terms-of-service">이용약관</a></p>`,
  [{ '@context': 'https://schema.org', '@type': 'AboutPage', name: 'BoozaThink 연구소 소개', url: abs('/about') }]);
}

function privacy() {
  return legalPage('privacy-policy', '개인정보처리방침', '', `
<p>부자생각(BoozaThink, 이하 “사이트”)은 「개인정보 보호법」 등 관련 법령을 준수하며 이용자의 개인정보를 보호합니다. 본 방침은 ${facts.VERIFIED_AT}부터 시행됩니다.</p>
<h2>1. 수집·처리하는 정보 및 이용 목적</h2>
<ul>
  <li><strong>시뮬레이터 입력값 비저장 원칙:</strong> 매출, 원가, 급여, 보증금, 대출액 등 이용자가 시뮬레이터에 입력하는 개별 수치는 계산 결과 반환 즉시 서버 메모리에서 휘발 처리되며 데이터베이스나 디스크에 원본 형태로 저장되지 않습니다. ‘A·B·C안 조건 비교함’ 저장 내역은 이용자 기기 브라우저 로컬 저장소(<code>localStorage</code>)에만 보관되며, ‘결과 링크 복사’ 기능을 사용하면 입력 파라미터가 URL에 포함되므로 공유 대상은 이용자가 직접 관리해야 합니다.</li>
  <li><strong>익명 시뮬레이션 벤치마크 통계:</strong> 업종별 평균 비교 기능 제공을 위해 계산기 종류, 업종 분류, 결과 비율(순마진율·손익분기 ROAS·세부담률 등)만 개인 식별 정보 없이 익명으로 집계합니다.</li>
  <li><strong>자체 익명 방문·체류 통계:</strong> 서비스 품질 및 콘텐츠 개선을 위해 방문 경로, 유입 출처 도메인, 화면 체류 시간, 스크롤 비율, 기기 유형(모바일/PC)을 일 단위 단방향 해시 기반으로 익명 집계합니다(원본 IP 주소는 통계 테이블에 저장하지 않습니다).</li>
  <li><strong>문의 · Pro 리포트 안내 신청 · 신규 계산기 제안 접수:</strong> 이용자가 <a href="/contact">제휴·오류 제보</a>, <a href="/partners">공식 제휴 문의</a>, <a href="/calculators/startup-master">창업 제출용 15p Pro 리포트 안내 대기 등록</a> 또는 <a href="/requests">필요한 계산기 신청</a> 양식을 직접 제출하는 경우 회신 및 발간·제작 안내를 위해 이용자가 자발적으로 기재한 이메일 주소와 요청·용도 메모를 수집하며(시뮬레이터에 입력한 개별 재무 쿼리값은 저장 시 자동 제거), 목적 달성 후 1년 이내 또는 수신 거부·삭제 요청 시 지체 없이 파기합니다.</li>
</ul>
<h2>2. 쿠키, 로컬 저장소 및 웹 분석 도구</h2>
<ul>
  <li>사이트는 이용자의 라이트/다크 화면 테마(<code>bt-theme</code>), 시뮬레이터 조건 비교 슬롯(<code>bt-wb-v2:*</code>), 중복 공감 방지 상태(<code>bt-voted-tools-v1</code>)를 이용자 기기에서 유지하기 위해 브라우저 로컬 저장소(<code>localStorage</code>)를 사용합니다.</li>
  <li>사이트는 방문 트래픽 및 이용성 분석을 위해 Google Analytics 4(IP 익명화 적용) 및 Microsoft Clarity 등 웹 분석 도구를 사용할 수 있습니다. 이용자는 브라우저 쿠키 차단 설정 또는 <a href="https://tools.google.com/dlpage/gaoptout" rel="nofollow noopener" target="_blank">Google 애널리틱스 차단 브라우저 부가기능</a>을 통해 수집을 거부할 수 있습니다.</li>
</ul>
<h2>3. Google AdSense 및 제3자 광고 쿠키 안내</h2>
<p>사이트는 무료 서비스 운영을 위해 Google AdSense 등 제3자 광고 서비스를 이용할 수 있습니다. Google을 포함한 제3자 광고 사업자는 쿠키(DoubleClick DART 쿠키 등)를 사용하여 이용자의 본 사이트 및 타 웹사이트 방문 기록에 기반한 맞춤형 광고를 제공할 수 있습니다.</p>
<ul>
  <li>이용자는 <a href="https://adssettings.google.com" rel="nofollow noopener" target="_blank">Google 광고 설정</a>에서 개인 맞춤 광고를 언제든지 해제할 수 있습니다.</li>
  <li>제3자 광고 사업자의 맞춤 광고 쿠키 사용은 <a href="https://www.aboutads.info/choices" rel="nofollow noopener" target="_blank">www.aboutads.info</a>에서 통합 관리할 수 있습니다.</li>
  <li>Google이 파트너 사이트의 데이터를 처리하는 방식은 <a href="https://policies.google.com/technologies/partner-sites" rel="nofollow noopener" target="_blank">Google 파트너 사이트 정책</a>에서 확인할 수 있습니다.</li>
</ul>
<h2>4. 개인정보의 제3자 제공 및 인프라 위탁</h2>
<p>사이트는 법령에 근거가 있는 경우를 제외하고 이용자의 개인정보를 제3자에게 판매하거나 제공하지 않습니다. 안정적인 웹 호스팅, 데이터베이스 보안 저장, CDN 전송을 위해 검증된 클라우드 인프라 사업자(Render, Supabase, Cloudflare)를 이용하며 모든 데이터베이스 테이블에는 행 단위 보안 정책(RLS)이 강제 적용됩니다.</p>
<h2>5. 이용자의 권리 및 문의처</h2>
<p>이용자는 언제든지 본인이 제출한 문의 내역의 열람·정정·삭제를 요청할 수 있습니다. 개인정보 보호 관련 문의는 아래 창구로 연락해 주시면 지체 없이 조치합니다.</p>
<ul><li>개인정보 보호책임 및 운영팀: <a href="mailto:${SITE.email}">${SITE.email}</a> · <a href="/contact">온라인 문의 양식</a></li></ul>
<p>관련 문서: <a href="/terms-of-service">이용약관</a> · <a href="/about">연구소 소개</a></p>`);
}

function terms() {
  return legalPage('terms-of-service', '이용약관', '', `
<p>본 약관은 BoozaThink(이하 “사이트”)가 제공하는 시뮬레이터, 자금·상권 인텔리전스, 콘텐츠 및 제반 서비스(이하 “서비스”)의 이용 조건과 책임 범위를 규정합니다. 시행일: ${facts.VERIFIED_AT}.</p>
<h2>제1조 (서비스의 목적)</h2>
<p>서비스는 창업 풀코스 12개월 손익 설계, 배달앱 순수익, 이커머스 손익분기 ROAS, 소상공인 정책자금 및 사업자 대출 금리 비교, 최저임금·주휴수당·무인화 회수기간, 개인사업자 부가세·종합소득세, 상가 환산보증금·입지 분석 등 사업자 의사결정을 돕는 시뮬레이션 도구와 실무 가이드를 제공합니다.</p>
<h2>제2조 (시뮬레이션 결과의 법적 성격 및 면책)</h2>
<ol>
  <li>서비스의 모든 계산값(순수익, 마진율, 손익분기 ROAS, 부가가치세, 종합소득세, 노란우산 절세액, 주휴수당, 4대보험료, 환산보증금 판독, 대출 가능 한도, 금융권 평균 금리, 상권 경쟁도 등)은 공개된 일반 요율과 표준 산식에 기초한 <strong>모의 추정치</strong>이며 실제 정산액·고지세액·법적 권리·대출 승인 결과를 보증하지 않습니다.</li>
  <li>서비스는 <strong>세무사·공인회계사·공인노무사·변호사·금융기관의 전문 자문이나 대출 모집·중개를 대체하지 않습니다.</strong> 개별 신용도, 담보 감정가, 지자체 예산 소진 여부에 따라 실제 결과는 달라질 수 있습니다.</li>
  <li>이용자가 서비스 정보만을 근거로 행한 가격 책정, 임대차 계약, 고용, 세무 신고, 대출 및 투자 결정의 결과에 대하여 사이트는 고의 또는 중대한 과실이 없는 한 법적 책임을 부담하지 않습니다.</li>
</ol>
<h2>제3조 (지식재산권 및 인용)</h2>
<p>사이트의 글, 표, 계산 로직, UI 디자인에 대한 저작권은 BoozaThink에 귀속됩니다. 출처(<code>https://boozathink.com</code>)를 명시한 비상업적 공유 및 AI 검색 엔진의 <code>/llms.txt</code> 기반 출처 인용을 허용하며, 출처 없는 대량 무단 복제·전재를 금지합니다.</p>
<h2>제4조 (이용 제한 및 서비스 변경)</h2>
<p>비정상적인 자동화 부하 유발, 무단 일괄 데이터 추출, 보안 취약점 탐색 등 정상적인 서비스 운영을 저해하는 행위는 기술적 조치를 통해 사전 예고 없이 차단될 수 있습니다. 사이트는 세법·노동법·임대차법령 및 플랫폼 수수료 정책 개정에 맞추어 계산 산식과 가이드 본문을 수시로 업데이트합니다.</p>
<h2>제5조 (광고 게재 및 외부 링크에 관한 원칙)</h2>
<ol>
  <li>사이트는 무료 시뮬레이터 및 실무 가이드의 지속적인 운영·유지를 위하여 Google AdSense 등 제3자 온라인 광고를 게재할 수 있으며, 광고 영역은 계산 결과 및 본문 정보 영역과 시각적으로 명확히 구분하여 배치합니다.</li>
  <li>사이트 내에 표시되는 제3자 광고 또는 외부 참조 사이트 링크를 통해 이용자와 외부 사업자 간에 이루어지는 거래·계약에 대하여 사이트는 중개 당사자가 아니며 그로 인한 손해에 책임을 지지 않습니다.</li>
</ol>
<h2>제6조 (데이터 오류 제보 및 정정 정책)</h2>
<p>공식 고시 개정이나 플랫폼 약관 변경 등으로 인해 사이트 내 수치나 계산식에 오차가 발견될 경우, 이용자는 언제든지 <a href="/contact">제휴·오류 제보 창구</a>를 통해 정정을 요청할 수 있습니다. 연구소 편집팀은 정기 데이터 검수 주기에 맞춰 정부 부처 고시 원문 및 공식 공시 대조를 거친 뒤 산식 검증 테스트와 함께 정정 내역을 순차 반영합니다.</p>
<h2>제7조 (준거법 및 관할)</h2>
<p>본 약관의 해석 및 서비스 이용과 관련한 분쟁에는 대한민국 법령이 적용됩니다. 서비스 이용 관련 공식 문의는 <a href="/contact">온라인 제보·문의 양식</a>을 통해 24시간 접수하실 수 있습니다.</p>`);
}

function contact() {
  return legalPage('contact', '제휴 및 오류 제보', '', `
<p class="lead">수수료율·세법·최저임금·정책자금 공고 변경 제보나 계산식 개선 의견, 콘텐츠·데이터 제휴 문의를 아래 공식 양식으로 남겨 주시면 부자생각(BoozaThink) 연구소 편집팀이 공시 원문 대조 후 신속히 반영합니다.</p>
<div class="card contact-card">
  <h2>온라인 공식 오류 제보 · 제휴 문의 접수 (24시간 실시간 접수)</h2>
  <form id="contact-form" class="contact-form" novalidate>
    <div class="field">
      <label for="c-cat">문의 유형</label>
      <select id="c-cat" name="category">
        <option value="error">수수료·세율·계산식 오류 제보</option>
        <option value="policy">신규 정책자금·금리 정보 업데이트 요청</option>
        <option value="partnership">금융·상권·교육·콘텐츠 제휴 문의</option>
        <option value="general">개인정보 열람·삭제 요청 및 기타 의견</option>
      </select>
    </div>
    <div class="field">
      <label for="c-email">회신받을 이메일 <span class="hint">필수</span></label>
      <div class="num"><input type="email" id="c-email" name="email" required placeholder="you@example.com" style="text-align:left"></div>
    </div>
    <div class="field">
      <label for="c-url">관련 페이지 URL <span class="hint">선택 (계산기 공유 링크 등)</span></label>
      <div class="num"><input type="url" id="c-url" name="page_url" placeholder="https://boozathink.com/calculators/..." style="text-align:left"></div>
    </div>
    <div class="field" style="display:none" aria-hidden="true">
      <label for="c-hp">Website</label>
      <input type="text" id="c-hp" name="website" tabindex="-1" autocomplete="off">
    </div>
    <div class="field">
      <label for="c-msg">상세 내용 <span class="hint">10자 이상</span></label>
      <textarea id="c-msg" name="message" rows="5" required placeholder="확인하신 내용이나 제안 사항, 근거 공고 링크 등을 적어 주세요." class="contact-ta"></textarea>
    </div>
    <button type="submit" class="btn btn-primary btn-lg" id="c-submit">문의·제보 접수하기</button>
    <p class="toast" id="c-status" role="status" aria-live="polite"></p>
  </form>
</div>
<h2>제보 검증 절차 및 운영 원칙 안내</h2>
<ol>
  <li><strong>1단계 · 실시간 접수 및 순차 검토:</strong> 위 온라인 접수 양식을 제출하시면 연구소 보안 데이터베이스에 즉시 등록되며, 정기 검수 및 업데이트 일정에 따라 기재하신 이메일로 검토 결과를 순차 회신드립니다.</li>
  <li><strong>2단계 · 공식 법령·공시 원문 교차 검증:</strong> 세율·보험요율·환산보증금·최저임금·배달 및 오픈마켓 수수료율 제보는 국세청, 고용노동부, 법제처, 중소벤처기업부 및 각 플랫폼 공식 약관 원문과 대조하여 사실관계를 확인합니다.</li>
  <li><strong>3단계 · 수식 자동 검산 후 즉시 반영:</strong> 개정 고시나 산식 개선 사항이 확인되면 120개 이상의 자동 검산 스위트 통과 후 사이트 전체 시뮬레이터와 관련 실전 바이블 본문에 동시 반영하며 기준일을 갱신합니다.</li>
</ol>
<h2>제휴 기준 및 개인정보 보호 안내</h2>
<ul>
  <li><strong>편집 독립성 엄수:</strong> 소상공인에게 불법 중개수수료를 요구하는 대출 브로커, 수익을 허위·과장 보장하는 창업 컨설팅, 기사형 유료 홍보글(뒷광고) 요청은 일절 수락하지 않습니다. 공식 B2B 제휴·스폰서십·시뮬레이터 위젯 도입 기준은 <a href="/partners">공식 제휴 · 스폰서십 미디어킷</a>에서 확인하실 수 있습니다.</li>
  <li><strong>신규 계산기 아이디어 제안:</strong> 새로운 업종 추가나 차기 계산기 제작 요청은 <a href="/requests">필요한 계산기 신청 · 투표</a> 페이지에서도 이메일 없이 바로 남기실 수 있습니다.</li>
  <li><strong>이메일 문의 및 권리 행사:</strong> 온라인 양식 외 전자우편(<a href="mailto:${SITE.email}">${SITE.email}</a>)으로도 문의하실 수 있으며, 접수된 정보는 회신 및 팩트 검증 목적으로만 이용된 뒤 <a href="/privacy-policy">개인정보처리방침</a>에 따라 파기됩니다.</li>
</ul>
<script>
(function(){
  var f=document.getElementById('contact-form');
  if(!f)return;
  var st=document.getElementById('c-status'), btn=document.getElementById('c-submit');
  f.addEventListener('submit',function(e){
    e.preventDefault();
    btn.disabled=true; st.textContent='전송 중...';
    fetch('/api/biz/contact',{
      method:'POST',
      headers:{'Content-Type':'application/json'},
      body:JSON.stringify({
        category:document.getElementById('c-cat').value,
        email:document.getElementById('c-email').value,
        page_url:document.getElementById('c-url').value,
        website:document.getElementById('c-hp').value,
        message:document.getElementById('c-msg').value
      })
    }).then(function(r){return r.json();}).then(function(d){
      btn.disabled=false;
      if(d&&d.ok){st.textContent='소중한 제보·문의가 정상 접수되었습니다. 검토 후 회신드리겠습니다.';f.reset();}
      else{st.textContent=(d&&d.error?d.error:'접수 중 오류가 발생했습니다.');}
    }).catch(function(){btn.disabled=false;st.textContent='네트워크 오류가 발생했습니다. 잠시 후 다시 시도해 주세요.';});
  });
})();
</script>`,
  [{ '@context': 'https://schema.org', '@type': 'ContactPage', name: '제휴 및 오류 제보', url: abs('/contact') }]);
}

function notFound() {
  return { body: `<div class="container narrow"><article class="prose"><h1>페이지를 찾을 수 없습니다</h1><p>주소가 바뀌었거나 삭제된 페이지입니다. 아래 시뮬레이터와 전문 라운지에서 필요한 정보를 찾아보세요.</p><ul>${CALCULATORS.map((c) => `<li><a href="/calculators/${c.slug}">${esc(c.short)}</a></li>`).join('')}<li><a href="/funding">사업자 대출 · 정책자금 전략 라운지</a></li><li><a href="/commercial-area">상권 · 입지 컨설팅 Lab</a></li><li><a href="/bible">실전 바이블 전체</a></li><li><a href="/">홈으로</a></li></ul></article></div>`, jsonld: [] };
}

module.exports = { home, category, article, bibleIndex, about, privacy, terms, contact, notFound, miniCalc, fmtDate };
