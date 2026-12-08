'use strict';
const { esc, breadcrumbHtml, breadcrumbLd, faqHtml, faqLd, abs, SITE, CALCULATORS } = require('./layout');
const { icon } = require('./icons');
const { MONETIZE_TRACKS } = require('../data/monetization-plan');

function partnersView(ctx) {
  const crumbs = [{ name: '홈', path: '/' }, { name: '공식 제휴 · 스폰서십 안내', path: '/partners' }];
  const articleCount = (ctx && ctx.articles && ctx.articles.length) || 27;

  const faq = [
    {
      q: '어떤 업종의 기업이 부자생각(BoozaThink)과 제휴할 수 있나요?',
      a: '세무법인·회계사무소, 정식 인가 핀테크(경정청구·사업자 자금관리), 테이블오더·키오스크·POS 공급기업, 사업자 등록된 실내건축·원상복구 철거 전문 기업, 이커머스 3PL 풀필먼트·포장재 기업, 공공 창업교육기관 등 소상공인과 셀러의 실질 비용을 줄여주는 검증된 정상 사업자만 입점 및 협업이 가능합니다.'
    },
    {
      q: '대출 중개나 고수익 보장 창업 컨설팅 광고도 게재할 수 있나요?',
      a: '불가능합니다. 부자생각은 편집 독립성과 이용자 보호 원칙에 따라 무등록 대출 모집·알선 브로커, 법정 수수료 위반 업체, 확정 수익을 허위·과장 보장하는 프랜차이즈·분양 대행사, 표시광고법을 위반하는 위장 홍보글 요청을 예외 없이 거절합니다.'
    },
    {
      q: '성과형(CPA·견적 리드) 제휴와 월 정액 스폰서십 중 무엇이 가능한가요?',
      a: '양쪽 모두 협의 가능합니다. 각 시뮬레이터 계산 결과 하단에서 실제 도입 의사가 확인된 사업자의 견적·상담 신청 건수 기반 협업(CPA) 또는 특정 계산기·유튜브 브리핑 상단의 카테고리 단독 공식 파트너 표기(월 정액 스폰서십) 방식으로 운영됩니다.'
    },
    {
      q: '부자생각의 시뮬레이터 계산 엔진을 저희 기관·기업 웹사이트에 임베드할 수도 있나요?',
      a: '가능합니다. 소상공인 교육기관, 금융사 사업자 라운지, 프랜차이즈 투명 수익 공개 페이지, 상업용 부동산 플랫폼 등에서 부자생각 시뮬레이터 위젯 도입(B2B 화이트라벨 라이선스)을 원하시는 경우 아래 양식에서 위젯·데이터 제휴를 선택해 문의해 주세요.'
    }
  ];

  const body = `
<div class="container">
  ${breadcrumbHtml(crumbs)}
  <header class="page-head">
    <span class="eyebrow">${icon('layers', 16)} BoozaThink B2B Media Kit &amp; Official Partnership</span>
    <h1>공식 제휴 · 스폰서십 · 시뮬레이터 위젯 안내</h1>
    <p class="lead">부자생각(BoozaThink)은 막연한 호기심 방문자가 아니라, <strong>임대차 계약·인테리어·무인기기 도입·세무 신고·배달/셀러 마진 설계·안전 폐업</strong>을 앞두고 실제 본인 매장의 숫자를 넣어 의사결정을 내리는 대한민국 예비창업자·사장님·이커머스 셀러가 모이는 실전 손익 연구소입니다.</p>
  </header>

  <section class="pr-summary-grid tnum" aria-label="부자생각 플랫폼 핵심 자산">
    <div class="card pr-sum-card">
      <span class="pr-sum-kicker">실전 의사결정 시뮬레이터</span>
      <strong>${CALCULATORS.length}종 정밀 엔진</strong>
      <small>창업 풀코스 · 가맹비교 · 무인화 · 세무 · 안전퇴로</small>
    </div>
    <div class="card pr-sum-card pr-sum-good">
      <span class="pr-sum-kicker">심층 E-E-A-T 손익 바이블</span>
      <strong>${articleCount}편 원문 가이드</strong>
      <small>법령·고시·수수료 원 단위 교차 검산 완료</small>
    </div>
    <div class="card pr-sum-card">
      <span class="pr-sum-kicker">멀티채널 브리핑 연동</span>
      <strong>웹 × 공식 유튜브</strong>
      <small>@BoozaThink 본편·쇼츠 → 시뮬레이터 직결 유입</small>
    </div>
    <div class="card pr-sum-card">
      <span class="pr-sum-kicker">타깃 순도 (Intent)</span>
      <strong>100% 국내 사업자</strong>
      <small>도입·계약·절세 실행 직전 고관여 의사결정층</small>
    </div>
  </section>

  <section class="sec">
    <div class="sec-head">
      <h2>시뮬레이터 결과 직결형 4대 핵심 파트너십 트랙</h2>
    </div>
    <p class="sec-desc">방문자의 계산 흐름을 방해하는 무분별한 팝업 배너 대신, 사장님이 숫자로 필요성을 확인한 바로 다음 단계에서 <strong>카테고리별 검증된 파트너</strong>를 투명한 광고·제휴 표기와 함께 연결합니다.</p>
    <div class="a-grid" style="grid-template-columns:repeat(auto-fit,minmax(265px,1fr))">
      ${MONETIZE_TRACKS.map((t) => `
      <div class="card" style="display:flex;flex-direction:column;gap:8px">
        <span class="pill" style="align-self:flex-start">${esc(t.badge)}</span>
        <h3 style="margin:2px 0;font-size:17px;line-height:1.4">${esc(t.title)}</h3>
        <p style="margin:0;font-size:13.8px;color:var(--text-2);flex:1">${esc(t.leadDesc)}</p>
        <div style="padding:10px 12px;border-radius:10px;background:var(--bg-soft);font-size:12.5px;color:var(--text-2)">
          <strong>주요 협업 대상:</strong> ${esc(t.partnerExamples)}
        </div>
      </div>`).join('')}
    </div>
  </section>

  <section class="sec prose">
    <h2>협업 방식 및 청정 광고·제휴 윤리 원칙</h2>
    <table>
      <thead><tr><th>협업 모델</th><th>노출 및 연동 방식</th><th>적합 파트너</th></tr></thead>
      <tbody>
        <tr><td><strong>1. 계산 결과 하단 실행 연결 (CPA / 리드)</strong></td><td>특정 계산기 결과 영수증 하단에 비교견적·환급조회·도입상담 공식 링크 또는 신청창 연동</td><td>테이블오더·POS, 정식 철거법인, 경정청구 핀테크, 통신·보안 패키지</td></tr>
        <tr><td><strong>2. 카테고리 공식 검수 · 단독 스폰서십</strong></td><td>세무·노무·물류 등 해당 시뮬레이터 및 유튜브 본편 브리핑에 공식 파트너 브랜드 단독 표기 (월 정액)</td><td>자영업 전문 세무법인, 배달 포장용기 제조·도매, 3PL 풀필먼트</td></tr>
        <tr><td><strong>3. B2B 시뮬레이터 위젯 · 데이터 라이선스</strong></td><td>파트너사 웹사이트·앱 내부에 부자생각 손익·창업비 계산 엔진을 화이트라벨 위젯으로 임베드 공급</td><td>창업교육기관, 금융사 소호 라운지, 상가 부동산·프랜차이즈 플랫폼</td></tr>
      </tbody>
    </table>
    <p><strong>입점 불가 기준(엄격 적용):</strong> 무등록 대부·대출 알선 브로커, 법정 중개보수 초과 요구 업체, 매출·수익을 허위 보장하는 창업 컨설팅, 전자세금계산서 미발행 무자료 시공업체, 공정거래위원회 표시·광고 지침을 위반하는 위장 후기성 광고는 입점할 수 없습니다.</p>
  </section>

  <section class="sec" id="partner-apply">
    <div class="card contact-card">
      <span class="pill">${icon('check', 13)} 공식 제휴 · 스폰서십 · 위젯 도입 제안</span>
      <h2 style="margin:10px 0 6px;font-size:22px">파트너십 제안서 · 입점 문의 남기기</h2>
      <p style="margin:0 0 16px;color:var(--text-2);font-size:14.5px">회사명(또는 기관명), 희망하시는 연결 시뮬레이터, 제안 방식(CPA 제휴 / 월 스폰서십 / 위젯 도입)을 남겨 주시면 운영팀이 검토 후 기재하신 이메일로 회신드립니다.</p>
      <form id="partner-form" class="contact-form" novalidate>
        <div class="kpi-grid" style="background:none">
          <div class="field" style="background:none;padding:0;border:0">
            <label for="pf-company">회사 · 기관명 및 담당자 성함 <span class="hint">(필수)</span></label>
            <input type="text" id="pf-company" required placeholder="예: OO세무법인 김OO 팀장" class="admin-input">
          </div>
          <div class="field" style="background:none;padding:0;border:0">
            <label for="pf-email">회신받을 공식 이메일 <span class="hint">(필수)</span></label>
            <input type="email" id="pf-email" required placeholder="partner@company.co.kr" class="admin-input">
          </div>
        </div>
        <div class="field" style="border:0">
          <label for="pf-track">희망 협업 분야</label>
          <select id="pf-track">
            <option value="계산기 하단 실행 파트너 (테이블오더·철거·세무·오픈인프라 CPA)">1. 계산기 결과 하단 실행 파트너 (비교견적 · CPA 제휴)</option>
            <option value="카테고리 단독 공식 스폰서십 (웹 + 유튜브 @BoozaThink)">2. 카테고리 단독 공식 스폰서십 (웹 시뮬레이터 + 유튜브 브리핑)</option>
            <option value="B2B 시뮬레이터 위젯 임베드 · 교육/데이터 제휴">3. B2B 시뮬레이터 위젯 임베드 · 창업교육/데이터 제휴</option>
            <option value="기타 공식 제휴 제안">4. 기타 공식 제휴 제안</option>
          </select>
        </div>
        <div class="field" style="border:0">
          <label for="pf-msg">제안 상세 내용 및 홈페이지 주소 <span class="hint">(10자 이상)</span></label>
          <textarea id="pf-msg" rows="5" required placeholder="제공 중인 서비스 소개, 공식 웹사이트 URL, 희망하시는 협업 조건(건당 CPA 단가 또는 월 스폰서십 예산 등)을 자유롭게 기재해 주세요." class="contact-ta"></textarea>
        </div>
        <input type="text" id="pf-hp" style="display:none" tabindex="-1" autocomplete="off">
        <button type="submit" class="btn btn-primary btn-lg" id="pf-submit">공식 제휴 제안 접수하기 →</button>
        <p class="toast" id="pf-status" role="status" aria-live="polite"></p>
      </form>
    </div>
  </section>

  ${faqHtml(faq, '제휴 · 스폰서십 자주 묻는 질문')}
</div>
<script>
(function(){
  var f = document.getElementById('partner-form');
  if (!f) return;
  var btn = document.getElementById('pf-submit'), st = document.getElementById('pf-status');
  f.addEventListener('submit', function(e){
    e.preventDefault();
    var comp = document.getElementById('pf-company').value.trim();
    var trk = document.getElementById('pf-track').value;
    var msg = document.getElementById('pf-msg').value.trim();
    if (!comp) { st.textContent = '회사·기관명과 담당자 성함을 입력해 주세요.'; return; }
    btn.disabled = true;
    st.textContent = '접수 중...';
    fetch('/api/biz/contact', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        category: 'partnership',
        email: document.getElementById('pf-email').value.trim(),
        page_url: window.location.href,
        website: document.getElementById('pf-hp').value,
        message: '[회사/담당자] ' + comp + '\\n[희망트랙] ' + trk + '\\n[상세제안] ' + msg
      })
    }).then(function(r){ return r.json(); }).then(function(d){
      btn.disabled = false;
      if (d && d.ok) {
        st.textContent = '제휴 제안이 정상 접수되었습니다. 운영팀 검토 후 기재하신 이메일로 회신드리겠습니다.';
        f.reset();
      } else {
        st.textContent = (d && d.error) ? d.error : '이메일 형식과 상세 내용(10자 이상)을 확인해 주세요.';
      }
    }).catch(function(){
      btn.disabled = false;
      st.textContent = '일시적인 통신 오류가 발생했습니다. 잠시 후 다시 시도해 주세요.';
    });
  });
})();
</script>`;

  const jsonld = [
    breadcrumbLd(crumbs),
    {
      '@context': 'https://schema.org',
      '@type': 'WebPage',
      name: 'BoozaThink 공식 제휴 · 스폰서십 · 시뮬레이터 위젯 안내',
      url: abs('/partners'),
      inLanguage: 'ko-KR',
      description: '대한민국 예비창업자·자영업자·이커머스 셀러 의사결정 플랫폼 부자생각(BoozaThink)의 공식 B2B 제휴 및 스폰서십 미디어킷입니다.',
      isPartOf: { '@type': 'WebSite', name: SITE.name, url: SITE.url }
    },
    faqLd(faq)
  ];
  return { body, jsonld };
}

module.exports = { partnersView };
