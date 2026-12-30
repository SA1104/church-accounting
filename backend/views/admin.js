'use strict';
const fs = require('fs');
const path = require('path');
const { esc, CALCULATORS } = require('./layout');
const { icon } = require('./icons');
const { PERSONAS } = require('../data/start-timeline');
const { STARTUP_PROFILES } = require('../data/startup-profiles');
const { SEED_TOOL_IDEAS } = require('../data/tool-requests-seed');
const { POLICY_CHANGES, RADAR_VERIFIED_AT } = require('../data/policy-changes');
const { MONETIZE_TRACKS, parseMonetizeConfig, OUTREACH_EMAIL_TEMPLATE } = require('../data/monetization-plan');
const rates = require('../lib/rates');
const E = require('../lib/calc-engine.js');

function readMonitorSnapshot() {
  try {
    const p = path.join(__dirname, '..', 'data', 'policy-monitor-latest.json');
    if (!fs.existsSync(p)) return null;
    return JSON.parse(fs.readFileSync(p, 'utf8'));
  } catch (_) {
    return null;
  }
}

const SEED_VOTE_MAP = Object.fromEntries(SEED_TOOL_IDEAS.map((s) => [s.slug, s.baseVotes || 0]));

const SOURCE_LABELS = {
  google: 'Google 검색',
  naver: 'Naver 검색 · 블로그 · 카페',
  threads_insta: 'Threads · Instagram',
  x_twitter: 'X (Twitter)',
  kakao: '카카오톡 · 다음',
  ai_search: 'AI 검색 (ChatGPT·Perplexity)',
  youtube: 'YouTube · Shorts',
  other: '기타 외부 링크',
  direct: '직접 접속 · 공유링크'
};

const CAP_BAND_LABELS = {
  lt3000: '3,000만 원 미만 (소자본)',
  '3000_7000': '3,000만 ~ 7,000만 원',
  '7000_15000': '7,000만 ~ 1.5억 원',
  gte15000: '1.5억 원 이상'
};

const PROFILE_NAME_MAP = Object.fromEntries(STARTUP_PROFILES.map((p) => [p.id, p.name]));

const INQUIRY_CATEGORY_LABELS = {
  'pro-report': '★ Pro 15p 리포트 대기신청',
  'monetize-lead': '사장님 견적·안내 리드',
  partnership: 'B2B 제휴·위젯 문의',
  'funding-consult': '자금·대출 상담',
  'commercial-unlock': '상권 리포트 신청',
  'tool-request': '차기 계산기 제안',
  error: '수식·데이터 오류 제보',
  policy: '정책 업데이트 제보',
  general: '일반 문의'
};

function fmtDuration(sec) {
  const s = Math.max(0, Math.round(Number(sec) || 0));
  if (s < 60) return s + '초';
  const m = Math.floor(s / 60);
  const rem = s % 60;
  return `${m}분 ${String(rem).padStart(2, '0')}초`;
}

function resolvePageTitle(pathStr, ctx) {
  if (pathStr === '/') return '홈 (메인 랜딩)';
  if (pathStr === '/calculators') return '전체 시뮬레이터 허브';
  if (pathStr === '/policy-radar') return '[정책레이더] 정책 · 금리 변화 과거vs현재 비교';
  if (pathStr === '/checkup') return '[30초검진] 숨은 지원금 · 세금공제 · 노무 통합진단';
  if (pathStr === '/tables') return '[조견표허브] 사업자 실수령 · 세금 · 수수료 빠른 조견표';
  if (pathStr.startsWith('/tables/')) return '[조견표] ' + pathStr.slice('/tables/'.length);
  if (pathStr === '/facts') return '[AI팩트북] 대한민국 사업자 공식 수치·계산 공식 팩트북';
  if (pathStr === '/funding') return '[자금라운지] 사업자 대출 · 정책자금 라운지';
  if (pathStr === '/commercial-area') return '[상권지도] 우리 동네 상권 · 지도 분석';
  if (pathStr === '/calendar') return '[생존캘린더] 사업자 12개월 세무·자금 달력';
  if (pathStr === '/start-guide') return '[창업순서표] 개인사업자 D-60~1년 할 일 순서표';
  if (pathStr === '/requests') return '[고객제안] 필요한 계산기 신청 · 투표소';
  if (pathStr === '/partners') return '[B2B미디어킷] 공식 제휴 · 스폰서십 안내';
  if (pathStr === '/datasets') return '[기준자료] 업종별 비용 · 세율 공개 기준표';
  if (pathStr === '/bible') return '실전 바이블 전체 목록';
  if (pathStr.startsWith('/start-guide/persona/')) {
    const pid = pathStr.slice('/start-guide/persona/'.length);
    const pObj = PERSONAS.find((x) => x.id === pid);
    return pObj ? `[상황선택] ${pObj.adminLabel}` : pathStr;
  }
  if (pathStr.startsWith('/calculators/')) {
    const slug = pathStr.slice('/calculators/'.length);
    const c = CALCULATORS.find((x) => x.slug === slug);
    return c ? `[계산기] ${c.short}` : pathStr;
  }
  if (pathStr.startsWith('/bible/')) {
    const slug = pathStr.slice('/bible/'.length);
    const a = ctx.bySlug[slug];
    return a ? `[바이블] ${a.title}` : pathStr;
  }
  if (pathStr.startsWith('/category/')) {
    const slug = pathStr.slice('/category/'.length);
    const cat = ctx.categoryBySlug[slug];
    return cat ? `[카테고리] ${cat.name}` : pathStr;
  }
  return pathStr;
}

function deviceEnrolledView() {
  return `
<div class="container narrow">
  <div class="card" style="margin:36px 0;border:2px solid #059669;padding:28px">
    <span class="pill" style="background:#d1fae5;color:#065f46;font-weight:800">사장님 기기 등록 완료</span>
    <h1 style="margin:12px 0 8px;font-size:24px">이 기기(스마트폰·브라우저)는 이제 통계에서 자동 제외됩니다!</h1>
    <p style="color:var(--text-2);line-height:1.6;margin:0 0 18px">
      브라우저 안에 <strong>1년 유지 전용 인식표</strong>가 저장되었습니다.<br>
      이제 집 와이파이든 밖에서 LTE/5G로 접속하든, 이 브라우저로 사이트를 둘러보거나 시뮬레이터를 돌려도 <strong>방문수(PV·UV)와 실행 횟수에 절대 카운트되지 않습니다.</strong>
    </p>
    <p style="font-size:13.5px;color:var(--text-3);margin:0 0 20px">
      ※ 팁: 카카오톡 안에서 링크를 열었을 때와 기본 인터넷 앱(사파리·크롬·삼성인터넷)은 저장소가 따로 움직이므로, <strong>자주 쓰시는 휴대폰 기본 브라우저에서도 이 링크를 한 번 열어주시면</strong> 양쪽 모두 완벽하게 제외됩니다.
    </p>
    <div style="display:flex;gap:10px;flex-wrap:wrap">
      <a class="btn btn-primary" href="/">홈으로 이동하기 →</a>
      <a class="btn" href="/admin">관리자 상황판 열기</a>
    </div>
  </div>
</div>
<script>try{localStorage.setItem('bt-ignore-analytics','1');}catch(e){}</script>`;
}

function loginView(errMsg) {
  return `
<div class="container narrow">
  <div class="card admin-login">
    <span class="pill">${icon('lock', 14)} 관리자 전용 (검색엔진 비노출)</span>
    <h1>BoozaThink 고객 · 데이터 인텔리전스 상황판</h1>
    <p class="lead">방문수·체류시간은 물론, 어떤 업종·자본금·대출 수요를 가진 고객이 들어오는지, 어떤 차기 계산기를 가장 원하는지 한눈에 파악합니다.</p>
    ${errMsg ? `<div class="callout warn">${esc(errMsg)}</div>` : ''}
    <form method="POST" action="/admin/login" class="admin-form">
      <div class="field">
        <label for="admin-pw">관리자 패스코드</label>
        <input type="password" id="admin-pw" name="passcode" required autocomplete="current-password" placeholder="관리자 패스코드를 입력하세요" class="admin-input">
      </div>
      <button type="submit" class="btn btn-primary btn-lg">상황판 열기 →</button>
    </form>
  </div>
</div>`;
}

function dashboardView(data, ctx, envStatus) {
  const { days, kpis, daily, topPages, sources, devices, calculators, inquiries, inquiryCounts, customerInsights, storage } = data;
  const ci = customerInsights || { topProfiles: [], regions: [], capitalBands: [], loanSummary: { total_meta: 0, need_loan: 0, has_existing_loan: 0, has_card_loan: 0 }, utmCampaigns: [], topToolVotes: [], customToolIdeas: [] };
  const ls = ci.loanSummary || { total_meta: 0, need_loan: 0, has_existing_loan: 0, has_card_loan: 0 };
  const maxDailyPv = Math.max(1, ...daily.map((d) => d.pv));
  const totalSrc = Math.max(1, sources.reduce((a, s) => a + s.cnt, 0));
  const totalDev = Math.max(1, devices.reduce((a, d) => a + d.cnt, 0));

  const envItems = [
    ['자체 내장 데이터 엔진 (Supabase)', storage === 'supabase-pg', storage === 'supabase-pg' ? '실시간 적재 중 (전 테이블 RLS ON)' : '로컬 메모리 모드'],
    ['Google Analytics 4 (GA_MEASUREMENT_ID)', envStatus.ga4, envStatus.ga4 ? envStatus.ga4Id : '미설정 (환경변수 추가 시 자동 활성)'],
    ['Google Search Console (소유권 인증)', envStatus.gsc, envStatus.gscHtmlVerified && !envStatus.gscToken ? 'HTML 파일 인증 완료 (googlec2b1f8b925e5121c.html)' : (envStatus.gsc ? '소유권 메타태그 활성' : '미설정')],
    ['네이버 서치어드바이저 (NAVER_SITE_VERIFICATION)', envStatus.naver, envStatus.naver ? '소유권 메타태그 활성' : '미설정'],
    ['Microsoft Clarity 히트맵 (CLARITY_PROJECT_ID)', envStatus.clarity, envStatus.clarity ? '세션 리플레이 활성' : '미설정'],
    ['Google AdSense (ADSENSE_CLIENT)', envStatus.adsense, envStatus.adsense ? '스크립트 + /ads.txt 활성' : '심사 신청 시 ca-pub-... 입력']
  ];

  const needLoanPct = ls.total_meta > 0 ? Math.round((ls.need_loan / ls.total_meta) * 100) : 0;
  const hasExLoanPct = ls.total_meta > 0 ? Math.round((ls.has_existing_loan / ls.total_meta) * 100) : 0;
  const monSnap = readMonitorSnapshot();
  const mkt = rates.getMarketRatesSummary();
  const mCfg = envStatus.monetizeCfg || parseMonetizeConfig('');
  const ic = inquiryCounts || {};
  const proReportCount = ic['pro-report'] != null ? ic['pro-report'] : (inquiries || []).filter((q) => q.category === 'pro-report').length;
  const monetizeLeadCount = ic['monetize-lead'] != null ? ic['monetize-lead'] : (inquiries || []).filter((q) => q.category === 'monetize-lead').length;
  const partnerProposalCount = ic.partnership != null ? ic.partnership : (inquiries || []).filter((q) => q.category === 'partnership').length;

  return `
<div class="container admin-wrap">
  <header class="admin-head">
    <div>
      <span class="pill">${icon('chart', 14)} BoozaThink Intelligence · ${storage === 'supabase-pg' ? 'Live Supabase' : 'Local Memory'}</span>
      <h1>방문 트래픽 · 고객 프로파일 · 희망 계산기 상황판</h1>
    </div>
    <div class="admin-controls">
      <div class="seg">
        <a class="seg-link${days === 1 ? ' active' : ''}" href="/admin?days=1">오늘(24h)</a>
        <a class="seg-link${days === 7 ? ' active' : ''}" href="/admin?days=7">최근 7일</a>
        <a class="seg-link${days === 30 ? ' active' : ''}" href="/admin?days=30">최근 30일</a>
      </div>
      <form method="POST" action="/admin/logout"><button type="submit" class="btn btn-ghost">로그아웃</button></form>
    </div>
  </header>

  ${envStatus.notice === 'traffic_reset' ? '<div class="callout" style="margin-bottom:16px;border-color:#059669;background:rgba(16,185,129,0.08)"><strong>초기화 완료:</strong> 이전 테스트 방문·계산기 실행 기록을 모두 0으로 비웠습니다. 이제부터는 사장님 기기를 제외한 <strong>100% 순수 외부 손님</strong>만 집계됩니다.</div>' : ''}
  ${envStatus.notice === 'adsense_saved' ? `<div class="callout" style="margin-bottom:16px;border-color:#2563eb;background:rgba(37,99,235,0.08)"><strong>애드센스 즉시 적용 완료 (${esc(envStatus.adsenseId)}):</strong> 모든 페이지 <code>&lt;head&gt;</code> 소유권 메타태그·스크립트와 <a href="/ads.txt" target="_blank">/ads.txt</a>가 활성화되었습니다! 이제 Google AdSense 화면에서 <strong>[검토 요청]</strong> 버튼만 누르시면 됩니다.</div>` : ''}
  ${envStatus.notice === 'adsense_invalid' ? '<div class="callout warn" style="margin-bottom:16px"><strong>형식 확인 필요:</strong> 게시자 ID는 <code>ca-pub-1234567890123456</code> 또는 <code>pub-1234567890123456</code> 형식으로 입력해 주세요.</div>' : ''}
  ${envStatus.notice === 'monetize_saved' ? '<div class="callout" style="margin-bottom:16px;border-color:#059669;background:rgba(16,185,129,0.08)"><strong>수익화 스위치 저장 완료:</strong> 재배포 없이 전 시뮬레이터와 바이블 페이지에 새 수익화 설정이 즉시 반영되었습니다.</div>' : ''}
  ${envStatus.notice === 'indexnow_ok' ? '<div class="callout" style="margin-bottom:16px;border-color:#2563eb;background:rgba(37,99,235,0.08)"><strong>AI · 검색엔진 실시간 색인(IndexNow) 전송 완료:</strong> Bing(ChatGPT Search · Copilot 검색 인덱스) 및 IndexNow 허브에 전체 페이지와 /facts · /llms-full.txt 최신본을 즉시 푸시했습니다!</div>' : ''}
  ${envStatus.notice === 'indexnow_err' ? '<div class="callout warn" style="margin-bottom:16px"><strong>색인 전송 재시도 필요:</strong> 잠시 후 다시 버튼을 눌러 주세요.</div>' : ''}

  <section class="card admin-sec" id="monetize-tower" style="border:2.5px solid #d97706;margin-bottom:18px">
    <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:14px;flex-wrap:wrap">
      <div style="flex:1;min-width:260px">
        <span class="pill" style="background:#fef3c7;color:#92400e;font-weight:800">
          ${mCfg.mode === 'safe_off' ? '현재: 1단계 · 애드센스 심사 안전 모드 (외부 배너 0개)' : (mCfg.mode === 'lead_test' ? '현재: 2~3단계 · 자체 수요검증 리드 수집 활성 중' : '현재: 4단계 · 외부 CPA 제휴 / 실무키트 직결 활성 중')}
        </span>
        <h2 class="card-h" style="margin:8px 0 4px;font-size:19px">부자생각 수익화 컨트롤타워 (단계별 순서표 &amp; 원클릭 스위치)</h2>
        <p style="margin:0;font-size:13.5px;color:var(--text-2);line-height:1.55">
          처음부터 업체를 찾거나 유료 상품을 만들 필요가 없습니다. 아래 <strong>1단계 → 2단계 → 3단계 → 4단계 순서대로 스위치만 켜면</strong> 코드 수정이나 재배포 없이 사이트 전체 수익 장치가 작동합니다.
        </p>
      </div>
      <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
        <span class="pill tnum" style="background:#dcfce7;color:#166534;font-weight:800">★ Pro 15p 리포트 대기 ${proReportCount}건</span>
        <span class="pill tnum">사장님 견적·안내 리드 ${monetizeLeadCount}건 · B2B 입점문의 ${partnerProposalCount}건</span>
        <a class="btn btn-sm" href="/partners" target="_blank">공식 제휴 미디어킷(/partners) 보기 ↗</a>
      </div>
    </div>

    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;margin:14px 0">
      <div style="padding:12px 14px;border-radius:11px;background:var(--bg-soft);border:1px solid var(--line);font-size:13px">
        <strong style="display:block;color:#059669;margin-bottom:4px">1단계 (지금 ~ 애드센스 승인 전)</strong>
        아래 스위치를 <strong>[심사 안전 모드]</strong>로 두고 주 2~3회 유튜브·쇼츠만 올립니다. (외부 제휴 링크가 없어야 애드센스 1차 심사가 가장 빨리 통과됩니다.)
      </div>
      <div style="padding:12px 14px;border-radius:11px;background:var(--bg-soft);border:1px solid var(--line);font-size:13px">
        <strong style="display:block;color:#2563eb;margin-bottom:4px">2단계 (애드센스 승인 메일 받은 날)</strong>
        애드센스에서 디스플레이 광고 단위 2개를 만들어 아래 <strong>[슬롯 번호]</strong> 칸에 붙여넣으면 10대 계산기 영수증 하단과 실전 바이블에 고단가 금융·세무 광고가 즉시 송출됩니다.
      </div>
      <div style="padding:12px 14px;border-radius:11px;background:var(--bg-soft);border:1px solid var(--line);font-size:13px">
        <strong style="display:block;color:#d97706;margin-bottom:4px">3단계 (업체 계약 전 수요부터 확인)</strong>
        스위치를 <strong>[수요검증 리드 수집]</strong>으로 바꾸면 계산기 하단에 사전 안내 신청창이 열려, 한 달에 테이블오더·철거·세무 신청이 몇 건 들어오는지 숫자부터 모입니다.
      </div>
      <div style="padding:12px 14px;border-radius:11px;background:var(--bg-soft);border:1px solid var(--line);font-size:13px">
        <strong style="display:block;color:#7c3aed;margin-bottom:4px">4단계 (CPA 링크 · 실무키트 · B2B 계약)</strong>
        모인 리드 건수를 근거로 아래 <strong>[업체 제안 메일 복사]</strong>로 세무법인·기기 업체와 단가 계약을 맺거나 CPA/스마트스토어 링크를 칸에 넣으면 즉시 수익 링크로 전환됩니다.
      </div>
    </div>

    <form method="POST" action="/admin/save-monetize" style="display:grid;gap:12px;margin-top:10px;padding-top:12px;border-top:1px dashed var(--line)">
      <div>
        <label style="display:block;font-size:13px;font-weight:800;margin-bottom:6px">A. 계산기 하단 실행 카드 작동 모드 선택</label>
        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:8px">
          <label style="display:flex;gap:8px;align-items:flex-start;padding:10px 12px;border-radius:10px;border:1.5px solid ${mCfg.mode === 'safe_off' ? '#059669' : 'var(--line)'};background:var(--bg);cursor:pointer;font-size:13px">
            <input type="radio" name="monetize_mode" value="safe_off"${mCfg.mode === 'safe_off' ? ' checked' : ''} style="margin-top:3px">
            <span><strong>1단계 · 심사 안전 모드 (OFF)</strong><br><small style="color:var(--text-2)">애드센스 승인 전 권장 · 계산기 하단 제휴 카드 숨김</small></span>
          </label>
          <label style="display:flex;gap:8px;align-items:flex-start;padding:10px 12px;border-radius:10px;border:1.5px solid ${mCfg.mode === 'lead_test' ? '#d97706' : 'var(--line)'};background:var(--bg);cursor:pointer;font-size:13px">
            <input type="radio" name="monetize_mode" value="lead_test"${mCfg.mode === 'lead_test' ? ' checked' : ''} style="margin-top:3px">
            <span><strong>3단계 · 자체 수요검증 리드 수집 (ON)</strong><br><small style="color:var(--text-2)">업체 없이 내 사이트에서 먼저 고객 견적·안내 신청 수집</small></span>
          </label>
          <label style="display:flex;gap:8px;align-items:flex-start;padding:10px 12px;border-radius:10px;border:1.5px solid ${mCfg.mode === 'affiliate_link' ? '#2563eb' : 'var(--line)'};background:var(--bg);cursor:pointer;font-size:13px">
            <input type="radio" name="monetize_mode" value="affiliate_link"${mCfg.mode === 'affiliate_link' ? ' checked' : ''} style="margin-top:3px">
            <span><strong>4단계 · 외부 CPA / 판매 링크 직결 (ON)</strong><br><small style="color:var(--text-2)">입력한 제휴 URL·스마트스토어 서식 링크로 즉시 이동</small></span>
          </label>
        </div>
      </div>

      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px">
        <div>
          <label style="display:block;font-size:12.5px;font-weight:800;margin-bottom:4px">B-1. [2단계 승인 후] 계산기 영수증 하단 애드센스 슬롯 번호 (선택)</label>
          <input type="text" name="ad_slot_calc" value="${esc(mCfg.adSlotCalc || '')}" placeholder="승인 전에는 비워두세요 (예: 1234567890)" class="admin-input" style="font-size:13px">
        </div>
        <div>
          <label style="display:block;font-size:12.5px;font-weight:800;margin-bottom:4px">B-2. [2단계 승인 후] 바이블 본문 하단 애드센스 슬롯 번호 (선택)</label>
          <input type="text" name="ad_slot_article" value="${esc(mCfg.adSlotArticle || '')}" placeholder="승인 전에는 비워두세요 (예: 9876543210)" class="admin-input" style="font-size:13px">
        </div>
      </div>

      <details style="padding:10px 12px;border-radius:10px;background:var(--bg-soft);border:1px solid var(--line);font-size:13px">
        <summary style="cursor:pointer;font-weight:800;color:var(--text)">C. 4대 고단가 계산기별 세부 ON/OFF 및 제휴·판매 링크 입력 (클릭하여 펼치기)</summary>
        <div style="display:grid;gap:10px;margin-top:10px">
          ${MONETIZE_TRACKS.map((t) => {
            const tc = (mCfg.tracks && mCfg.tracks[t.id]) || { enabled: true, url: '', btnLabel: '' };
            return `
          <div style="padding:10px 12px;border-radius:9px;background:var(--bg-elev);border:1px solid var(--line)">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:6px">
              <label style="display:inline-flex;align-items:center;gap:6px;font-weight:800;cursor:pointer">
                <input type="checkbox" name="trk_on_${esc(t.id)}" value="1"${tc.enabled ? ' checked' : ''}>
                <span>[${esc(t.badge)}] ${esc(t.title)}</span>
              </label>
              <small style="color:var(--good);font-weight:700">${esc(t.estUnitRevenue)}</small>
            </div>
            <div style="display:grid;grid-template-columns:2fr 1fr;gap:8px">
              <input type="url" name="trk_url_${esc(t.id)}" value="${esc(tc.url || '')}" placeholder="4단계 전환 시 연결할 제휴 CPA URL 또는 스마트스토어 링크 (비워두면 자체 이메일 신청 폼 작동)" class="admin-input" style="font-size:12.5px">
              <input type="text" name="trk_lbl_${esc(t.id)}" value="${esc(tc.btnLabel || '')}" placeholder="버튼 문구 (기본: ${esc(t.affiliateDefaultLabel)})" class="admin-input" style="font-size:12.5px">
            </div>
          </div>`;
          }).join('')}
        </div>
      </details>

      <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
        <button type="submit" class="btn btn-primary btn-sm">수익화 모드 · 슬롯 설정 즉시 저장</button>
        <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap">
          <button type="button" class="btn btn-sm" data-yt-copy="${esc(OUTREACH_EMAIL_TEMPLATE)}">B2B 파트너 역제안 이메일 문구 복사</button>
          <span class="yt-copy-toast" style="font-size:12px;color:var(--good);font-weight:700"></span>
        </div>
      </div>
    </form>
  </section>

  <section class="card admin-sec" style="border:2px solid #2563eb;margin-bottom:18px">
    <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:14px;flex-wrap:wrap">
      <div style="flex:1;min-width:260px">
        <span class="pill" style="background:${envStatus.adsense ? '#dbeafe;color:#1e40af' : '#f1f5f9;color:#475569'};font-weight:800">
          ${envStatus.adsense ? `✓ Google AdSense 활성 (${esc(envStatus.adsenseId)})` : '서치콘솔 & 애드센스 원클릭 연동'}
        </span>
        <h2 class="card-h" style="margin:8px 0 4px;font-size:18px">Google Search Console · 네이버 · AdSense 원클릭 등록 (재배포 불필요)</h2>
        <p style="margin:0;font-size:13.5px;color:var(--text-2);line-height:1.55">
          메타태그 전체(<code>&lt;meta ...&gt;</code>) 또는 코드값만 그대로 붙여넣고 저장하면 <strong>0.1초 만에 전 페이지 <code>&lt;head&gt;</code>와 <a href="/ads.txt" target="_blank">/ads.txt</a>에 즉시 반영</strong>됩니다.
        </p>
      </div>
      <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
        <form method="POST" action="/admin/ping-indexnow" style="margin:0">
          <button type="submit" class="btn btn-primary btn-sm">AI · 검색엔진(ChatGPT·Bing) 전체 URL 실시간 색인 푸시</button>
        </form>
        <a class="btn btn-sm" href="/facts" target="_blank">AI 인용 팩트북(/facts) ↗</a>
        <a class="btn btn-sm" href="/llms-full.txt" target="_blank">AI 코퍼스(/llms-full.txt) ↗</a>
      </div>
    </div>
    <form method="POST" action="/admin/save-adsense" style="display:grid;gap:10px;margin-top:12px">
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:8px">
        <div>
          <label style="display:block;font-size:12px;font-weight:800;margin-bottom:4px;color:${envStatus.gsc ? '#059669' : 'var(--text-2)'}">1) Google Search Console ${envStatus.gscHtmlVerified && !envStatus.gscToken ? '✓ (HTML 파일 인증 완료)' : (envStatus.gsc ? '✓' : '')}</label>
          <input type="text" name="gsc_token" value="${esc(envStatus.gscToken || '')}" placeholder="${envStatus.gscHtmlVerified ? '✓ 이미 HTML 파일로 인증 완료됨 (비워두셔도 됩니다)' : 'HTML 태그(<meta name=google-site-verification...>) 붙여넣기'}" style="width:100%;padding:8px 12px;border-radius:9px;border:1.5px solid var(--border);background:var(--bg);color:var(--text);font-size:13px">
        </div>
        <div>
          <label style="display:block;font-size:12px;font-weight:800;margin-bottom:4px;color:var(--text-2)">2) Google AdSense 코드 스니펫 또는 게시자 ID ${envStatus.adsense ? '✓' : ''}</label>
          <input type="text" name="adsense_client" value="${esc(envStatus.adsenseId || '')}" placeholder="애드센스 <script...> 전체 또는 ca-pub-123456... 그대로 붙여넣기" style="width:100%;padding:8px 12px;border-radius:9px;border:1.5px solid var(--border);background:var(--bg);color:var(--text);font-size:13px">
        </div>
        <div>
          <label style="display:block;font-size:12px;font-weight:800;margin-bottom:4px;color:var(--text-2)">3) 네이버 서치어드바이저 메타태그 (선택) ${envStatus.naver ? '✓' : ''}</label>
          <input type="text" name="naver_token" value="${esc(envStatus.naverToken || '')}" placeholder="HTML 태그(<meta name=naver-site-verification...>) 붙여넣기" style="width:100%;padding:8px 12px;border-radius:9px;border:1.5px solid var(--border);background:var(--bg);color:var(--text);font-size:13px">
        </div>
      </div>
      <div>
        <button type="submit" class="btn btn-primary btn-sm">소유권 태그 · 애드센스 코드 · ads.txt 한 번에 즉시 적용</button>
      </div>
    </form>
  </section>

  <section class="card admin-sec" style="border:2px solid #059669;margin-bottom:18px">
    <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:14px;flex-wrap:wrap">
      <div style="flex:1;min-width:260px">
        <span class="pill" style="background:${envStatus.ownerExcluded ? '#d1fae5;color:#065f46' : '#fee2e2;color:#991b1b'};font-weight:800">
          ${envStatus.ownerExcluded ? '✓ 현재 이 기기(브라우저) 통계 자동 제외 중' : '현재 이 기기 통계 포함 중'}
        </span>
        <h2 class="card-h" style="margin:8px 0 4px;font-size:18px">사장님 본인 PC · 스마트폰 방문 카운트 제외 관리</h2>
        <p style="margin:0;font-size:13.5px;color:var(--text-2);line-height:1.55">
          휴대폰은 LTE/5G로 IP가 계속 바뀌지만, 아래 <strong>[스마트폰 제외 등록 링크]</strong>를 카톡 ‘나에게 보내기’로 보낸 뒤 휴대폰 브라우저(사파리·크롬·삼성인터넷)에서 <strong>딱 한 번만 눌러 열면</strong> 휴대폰에 1년짜리 인식표가 저장되어 외부 손님으로 잘못 잡히지 않습니다.
        </p>
      </div>
      <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
        <form method="POST" action="/admin/toggle-owner-exclude" style="margin:0">
          <input type="hidden" name="enable" value="${envStatus.ownerExcluded ? '0' : '1'}">
          <button type="submit" class="btn btn-sm">${envStatus.ownerExcluded ? '이 기기 제외 일시해제' : '이 기기 제외 켜기'}</button>
        </form>
        <form method="POST" action="/admin/reset-traffic" style="margin:0" onsubmit="return confirm('지금까지 테스트하며 쌓인 방문수(PV/UV)와 계산기 실행 로그를 모두 0으로 비우고, 지금부터 순수 외부 방문자만 새로 집계할까요? (문의·계산기 제안은 그대로 보존됩니다)');">
          <button type="submit" class="btn btn-sm" style="color:var(--danger);border-color:rgba(220,38,38,0.35)">기존 테스트 방문·실행 0으로 비우기</button>
        </form>
      </div>
    </div>
    <div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:12px;align-items:center">
      <input type="text" id="owner-phone-link" readonly value="${esc(envStatus.phoneEnrollUrl || '')}" style="flex:1 1 280px;padding:8px 12px;border-radius:9px;border:1.5px solid var(--border);background:var(--bg);color:var(--text-2);font-size:13px">
      <button type="button" class="btn btn-primary btn-sm" id="copy-phone-enroll">스마트폰 제외 등록 링크 복사</button>
      <span id="copy-phone-msg" style="font-size:12.5px;color:#059669;font-weight:700"></span>
    </div>
  </section>
  <script>
  (function(){
    try {
      if (${envStatus.ownerExcluded ? 'true' : 'false'}) localStorage.setItem('bt-ignore-analytics', '1');
      else localStorage.removeItem('bt-ignore-analytics');
    } catch(e){}
    var btn = document.getElementById('copy-phone-enroll');
    var inp = document.getElementById('owner-phone-link');
    var msg = document.getElementById('copy-phone-msg');
    if (btn && inp) {
      btn.addEventListener('click', function(){
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(inp.value).then(function(){ msg.textContent = '복사 완료! 카톡 나에게 보내기로 휴대폰에서 1회 열어주세요.'; });
        } else {
          inp.select(); document.execCommand('copy'); msg.textContent = '복사 완료!';
        }
      });
    }
  })();
  </script>

  <section class="admin-kpis tnum">
    <div class="card"><span class="ak-label">페이지 조회수 (PV)</span><strong class="ak-val">${kpis.pv.toLocaleString('ko-KR')}</strong><small>봇·크롤러 제외 실방문</small></div>
    <div class="card"><span class="ak-label">순 방문 세션 (UV)</span><strong class="ak-val">${kpis.uv.toLocaleString('ko-KR')}</strong><small>일 단위 익명 해시 기준</small></div>
    <div class="card"><span class="ak-label">평균 체류시간</span><strong class="ak-val">${fmtDuration(kpis.avg_dwell)}</strong><small>활성 탭 머문 시간 실측</small></div>
    <div class="card"><span class="ak-label">평균 스크롤 깊이</span><strong class="ak-val">${kpis.avg_scroll}%</strong><small>본문 완독률 지표</small></div>
    <div class="card"><span class="ak-label">시뮬레이터 실행</span><strong class="ak-val">${kpis.calc_runs.toLocaleString('ko-KR')}회</strong><small>익명 세그먼트 누적</small></div>
    <div class="card"><span class="ak-label">저장 · 공유 액션</span><strong class="ak-val">${kpis.shares.toLocaleString('ko-KR')}회</strong><small>링크복사 ${kpis.copy_clicks} · 이미지저장 ${kpis.receipt_downloads}</small></div>
  </section>

  <section class="card admin-sec" style="border:2px solid var(--brand)">
    <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:12px">
      <div>
        <span class="pill">고유 고객 데이터 인텔리전스 (개인정보 비저장 익명 구간 집계)</span>
        <h2 class="card-h" style="margin:6px 0 0;font-size:19px">어떤 고객이 우리 서비스를 쓰고 있는가? (업종 · 지역 · 자본금 · 대출수요 분석)</h2>
      </div>
      <span class="bench-src tnum">분석 표본 ${ls.total_meta.toLocaleString('ko-KR')}건</span>
    </div>

    <div class="kpi-grid tnum" style="grid-template-columns:repeat(4,1fr);margin-bottom:16px">
      <div class="hl"><span>신규 창업·운전자금 대출 필요층</span><strong>${ls.need_loan.toLocaleString('ko-KR')}건 (${needLoanPct}%)</strong></div>
      <div><span>기존 대출 보유 사업자·예비창업자</span><strong>${ls.has_existing_loan.toLocaleString('ko-KR')}건 (${hasExLoanPct}%)</strong></div>
      <div><span>카드론·2금융 보유 (대환 시급층)</span><strong>${ls.has_card_loan.toLocaleString('ko-KR')}건</strong></div>
      <div><span>직접 접수된 상담·리포트·제안 (누적)</span><strong>${kpis.inquiries.toLocaleString('ko-KR')}건</strong></div>
    </div>

    <div class="admin-two">
      <div>
        <h3 class="sub-h" style="margin-top:0">고객 관심 창업 업종 TOP 10</h3>
        ${ci.topProfiles.length === 0 ? '<p class="note">아직 집계된 세부 업종 실행 기록이 없습니다. 창업 풀코스 실행 시 실시간 누적됩니다.</p>' : `<ul class="stat-bars tnum">${ci.topProfiles.map((p) => {
          const maxP = Math.max(1, ci.topProfiles[0].cnt);
          return `<li><div class="sb-row"><span>${esc(PROFILE_NAME_MAP[p.profile] || p.profile)}</span><strong>${p.cnt.toLocaleString('ko-KR')}회</strong></div><div class="sb-track"><div class="sb-fill" style="width:${Math.max(4, Math.round(p.cnt / maxP * 100))}%"></div></div></li>`;
        }).join('')}</ul>`}
      </div>
      <div>
        <h3 class="sub-h" style="margin-top:0">창업 희망 지역 & 보유 자기자본 구간</h3>
        ${ci.regions.length === 0 ? '<p class="note">집계 대기 중</p>' : `<ul class="stat-bars tnum" style="margin-bottom:14px">${ci.regions.map((r) => {
          const rName = (E.STARTUP_REGIONS && E.STARTUP_REGIONS[r.region] && E.STARTUP_REGIONS[r.region].name.split('(')[0].trim()) || r.region;
          return `<li><div class="sb-row"><span>${esc(rName)}</span><strong>${r.cnt.toLocaleString('ko-KR')}건</strong></div></li>`;
        }).join('')}</ul>`}
        ${ci.capitalBands.length === 0 ? '' : `<ul class="stat-bars tnum">${ci.capitalBands.map((cb) => `<li><div class="sb-row"><span>자기자본: ${esc(CAP_BAND_LABELS[cb.band] || cb.band)}</span><strong>${cb.cnt.toLocaleString('ko-KR')}건</strong></div></li>`).join('')}</ul>`}
      </div>
    </div>
  </section>

  ${daily.length ? `
  <section class="card admin-sec">
    <h2 class="card-h">일별 조회수(PV) · 순방문(UV) 추이 (KST)</h2>
    <div class="daily-bars tnum">
      ${daily.map((d) => {
        const hPct = Math.max(4, Math.round((d.pv / maxDailyPv) * 100));
        return `<div class="d-col"><span class="d-num">${d.pv}</span><div class="d-bar-wrap"><div class="d-bar" style="height:${hPct}%"></div></div><span class="d-day">${esc(d.day)}</span><small>UV ${d.uv}</small></div>`;
      }).join('')}
    </div>
  </section>` : ''}

  <div class="admin-two">
    <section class="card admin-sec">
      <h2 class="card-h">인기 페이지 TOP 20 (조회수 · 체류시간 · 스크롤)</h2>
      ${topPages.length === 0 ? '<p class="note">아직 집계된 방문 데이터가 없습니다.</p>' : `
      <div class="table-scroll">
        <table class="mini-table admin-table tnum">
          <thead><tr><th>순위 · 페이지</th><th>조회수</th><th>방문자</th><th>평균 체류</th><th>스크롤</th></tr></thead>
          <tbody>
            ${topPages.map((p, idx) => `<tr>
              <th><a href="${esc(p.path)}" target="_blank">${idx + 1}. ${esc(resolvePageTitle(p.path, ctx))}</a><small class="path-sub">${esc(p.path)}</small></th>
              <td>${p.pv.toLocaleString('ko-KR')}</td>
              <td>${p.uv.toLocaleString('ko-KR')}</td>
              <td>${fmtDuration(p.avg_dwell)}</td>
              <td>${p.avg_scroll}%</td>
            </tr>`).join('')}
          </tbody>
        </table>
      </div>`}
    </section>

    <div class="admin-side">
      <section class="card admin-sec">
        <h2 class="card-h">유입 채널 & UTM 홍보 캠페인 성과</h2>
        ${sources.length === 0 ? '<p class="note">집계 대기 중</p>' : `<ul class="stat-bars tnum">${sources.map((s) => {
          const p = Math.round((s.cnt / totalSrc) * 100);
          return `<li><div class="sb-row"><span>${esc(SOURCE_LABELS[s.ref_source] || s.ref_source)}</span><strong>${s.cnt.toLocaleString('ko-KR')}건 (${p}%)</strong></div><div class="sb-track"><div class="sb-fill" style="width:${Math.max(3, p)}%"></div></div></li>`;
        }).join('')}</ul>`}
        ${ci.utmCampaigns.length ? `<h3 class="sub-h">UTM 캠페인별 유입</h3><ul class="stat-bars tnum">${ci.utmCampaigns.map((u) => `<li><div class="sb-row"><span>${esc(u.utm_source)} / ${esc(u.utm_campaign)}</span><strong>${u.cnt}건</strong></div></li>`).join('')}</ul>` : ''}
        <h3 class="sub-h">기기 비율</h3>
        <ul class="stat-bars tnum">${devices.map((d) => {
          const p = Math.round((d.cnt / totalDev) * 100);
          return `<li><div class="sb-row"><span>${d.device === 'mobile' ? '모바일' : '데스크톱(PC)'}</span><strong>${d.cnt.toLocaleString('ko-KR')} (${p}%)</strong></div></li>`;
        }).join('')}</ul>
      </section>

      <section class="card admin-sec">
        <h2 class="card-h">시뮬레이터별 실행 인기 순위</h2>
        ${calculators.length === 0 ? '<p class="note">최근 기간 계산기 실행 내역 없음</p>' : `<ul class="stat-bars tnum">${calculators.map((c) => {
          const meta = CALCULATORS.find((x) => x.slug === c.calculator);
          const lbl = c.calculator === 'loan-diagnose' ? '사업자 대출 한도·금리 진단' : (meta ? meta.short : c.calculator);
          return `<li><div class="sb-row"><span>${esc(lbl)}</span><strong>${c.runs.toLocaleString('ko-KR')}회</strong></div></li>`;
        }).join('')}</ul>`}
      </section>
    </div>
  </div>

  <div class="admin-two">
    <section class="card admin-sec">
      <h2 class="card-h">차기 계산기 고객 공감 투표 순위 (/requests · 실제 클릭 분리 표시)</h2>
      <ul class="stat-bars tnum">
        ${ci.topToolVotes.map((t, i) => {
          const baseV = SEED_VOTE_MAP[t.slug] || 0;
          const totalV = Number(t.votes) || 0;
          const realV = Math.max(0, totalV - baseV);
          return `<li><div class="sb-row"><span><strong>${i + 1}위.</strong> ${esc(t.title)}</span><strong>실제 +${realV.toLocaleString('ko-KR')}표 <small style="color:var(--text-3);font-weight:500">(노출합산 ${totalV.toLocaleString('ko-KR')}표)</small></strong></div></li>`;
        }).join('')}
      </ul>
      ${ci.customToolIdeas.length ? `<h3 class="sub-h">고객 직접 신청 계산기 아이디어 (${ci.customToolIdeas.length}건)</h3><ul class="inq-list">${ci.customToolIdeas.map((idea) => `<li><div class="inq-meta"><span class="pill">${esc(idea.category_label)}</span><strong>${esc(idea.title)}</strong></div><p class="inq-msg">${esc(idea.desc_text)}</p></li>`).join('')}</ul>` : ''}
    </section>

    <section class="card admin-sec">
      <h2 class="card-h">최근 Pro 리포트 대기 · 자금상담 · 제휴 · 제보 접수함 (최근 ${inquiries.length}건 / 누적 ${kpis.inquiries}건)</h2>
      ${inquiries.length === 0 ? '<p class="note">/calculators/startup-master(Pro 리포트 대기) · /partners · /funding · /requests · /contact 폼으로 접수된 내역이 여기에 실시간 적재됩니다.</p>' : `<ul class="inq-list">${inquiries.map((q) => {
        const isPro = q.category === 'pro-report';
        const pillStyle = isPro ? ' style="background:#dcfce7;color:#166534;font-weight:800"' : '';
        return `<li>
        <div class="inq-meta"><span class="pill"${pillStyle}>${esc(INQUIRY_CATEGORY_LABELS[q.category] || q.category)}</span><strong>${esc(q.email)}</strong><small>${esc(String(q.created_at).slice(0, 16).replace('T', ' '))}</small></div>
        ${q.page_url ? `<p class="inq-url">경로: ${esc(q.page_url)}</p>` : ''}
        <p class="inq-msg">${esc(q.message)}</p>
      </li>`;
      }).join('')}</ul>`}
    </section>
  </div>

  <section class="card admin-sec" style="border:2px solid #7c3aed">
    <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:12px;flex-wrap:wrap;margin-bottom:10px">
      <div>
        <span class="pill" style="background:#ede9fe;color:#5b21b6;font-weight:800">${icon('trendUp', 13)} 정책·금리 모니터링 × 유튜브·쇼츠 소재 스튜디오</span>
        <h2 class="card-h" style="margin:7px 0 4px;font-size:19px">최신 정책 · 대출금리 변화 기반 유튜브 본편 &amp; 쇼츠 제작 브리핑 (${POLICY_CHANGES.length}종)</h2>
        <p style="margin:0;font-size:13.5px;color:var(--text-2);line-height:1.55">
          기준금리(<strong>연 ${mkt.bokBaseRate.toFixed(2)}%</strong>) · 보증특례 · 지원금 · 세법 · 최저임금 변화 데이터를 바탕으로 뽑아낸 <strong>즉시 촬영 가능한 쇼츠·본편 기획안</strong>입니다. 마음에 드는 카드의 <strong>[제작 요청문 복사]</strong>를 눌러 채팅창에 붙여넣으시면 일관된 톤의 본편+쇼츠 패키지를 바로 생성합니다.
        </p>
      </div>
      <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
        <span class="pill tnum">검증일 ${esc(RADAR_VERIFIED_AT)}${monSnap && monSnap.checkedAtKst ? ' · 최근 스캔 ' + esc(monSnap.checkedAtKst.slice(0, 16)) : ''}</span>
        <a class="btn btn-sm" href="/policy-radar" target="_blank">공개 비교 페이지(/policy-radar) 열기 ↗</a>
      </div>
    </div>

    ${monSnap && Array.isArray(monSnap.liveHeadlines) && monSnap.liveHeadlines.length ? `
    <details style="margin:10px 0 12px;padding:10px 13px;border-radius:10px;background:var(--bg-soft);border:1px solid var(--line);font-size:13px">
      <summary style="cursor:pointer;font-weight:800;color:var(--brand-ink)">최근 공식 부처·정책브리핑 자동 수집 헤드라인 (${monSnap.liveHeadlines.length}건 확인됨 — 클릭하여 펼치기)</summary>
      <ul style="margin:8px 0 0;padding-left:18px;display:grid;gap:4px;color:var(--text-2)">
        ${monSnap.liveHeadlines.slice(0, 8).map((h) => `<li><strong>[${esc(h.source)}]</strong> <a href="${esc(h.link)}" target="_blank" rel="noopener">${esc(h.title)}</a> <small style="color:var(--text-3)">(${esc(h.pubDate || '')})</small></li>`).join('')}
      </ul>
    </details>` : ''}

    <div class="yt-brief-grid">
      ${POLICY_CHANGES.map((pc, idx) => {
        const yb = pc.youtubeBrief;
        const promptCopy = `[유튜브 본편+쇼츠 제작 요청] 소재 #${idx + 1}: ${pc.title}\n- 추천 훅 제목: ${yb.hookTitle}\n- 핵심 Before→After 숫자: ${yb.reversalStat}\n- 연결 페이지: https://boozathink.com/policy-radar#${pc.id}`;
        return `
      <div class="yt-brief-card">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;flex-wrap:wrap">
          <span class="pill" style="font-size:11.5px">${esc(pc.statusBadge)} · ${esc(yb.format)}</span>
          <a href="${esc(pc.simHref)}" target="_blank" style="font-size:12px;font-weight:700">연결 시뮬레이터 ↗</a>
        </div>
        <h3>${idx + 1}. ${esc(yb.hookTitle)}</h3>
        <div style="font-size:12.8px;padding:8px 10px;border-radius:9px;background:var(--bg-soft);border:1px solid var(--line);line-height:1.5">
          <div><strong style="color:var(--brand-ink)">썸네일 카피:</strong> ${esc(yb.thumbCopy)}</div>
          <div style="margin-top:3px"><strong style="color:var(--good)">반전 숫자:</strong> ${esc(yb.reversalStat)}</div>
        </div>
        <details style="font-size:12.8px">
          <summary style="cursor:pointer;font-weight:750;color:var(--text-2)">쇼츠·본편 3장면 대본 뼈대 보기</summary>
          <ol class="yt-scenes" style="margin-top:6px">
            ${yb.scenes.map((sc) => `<li>${esc(sc)}</li>`).join('')}
          </ol>
        </details>
        <div style="display:flex;gap:8px;align-items:center;margin-top:auto;padding-top:6px">
          <button type="button" class="btn btn-xs" data-yt-copy="${esc(promptCopy)}">제작 요청문 복사</button>
          <span class="yt-copy-toast" style="font-size:12px;color:var(--good);font-weight:700"></span>
        </div>
      </div>`;
      }).join('')}
    </div>
  </section>
  <script>
  (function(){
    document.querySelectorAll('[data-yt-copy]').forEach(function(btn){
      btn.addEventListener('click', function(){
        var txt = btn.getAttribute('data-yt-copy') || '';
        var toast = btn.parentElement.querySelector('.yt-copy-toast');
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(txt).then(function(){
            if (toast) { toast.textContent = '복사됨! 채팅창에 붙여넣어 요청하세요.'; setTimeout(function(){ toast.textContent = ''; }, 3000); }
          });
        }
      });
    });
  })();
  </script>

  <section class="card admin-sec">
    <h2 class="card-h">[내부 분석 전용] 6대 고객군(페르소나)별 니즈 · 트래픽 모니터링</h2>
    <div class="table-scroll">
      <table class="mini-table admin-table">
        <thead><tr><th>내부 페르소나 분류</th><th style="text-align:left">핵심 모니터링 질문</th><th>연계 트래픽 지수</th><th style="text-align:left">핵심 연결 도구</th></tr></thead>
        <tbody>
          ${PERSONAS.map((ps) => {
            const matchPaths = ps.mustDoNow.map((m) => m.href.split('#')[0].split('?')[0]);
            const score = topPages.filter((tp) => matchPaths.includes(tp.path)).reduce((a, b) => a + b.pv, 0);
            return `<tr>
              <th><strong>${esc(ps.adminLabel || ps.badge)}</strong><span class="path-sub">고객 노출명: ${esc(ps.tabLabel)}</span></th>
              <td style="text-align:left;font-weight:500;font-size:13px">${esc(ps.monitoredQuestions[0])}</td>
              <td class="tnum">${score.toLocaleString('ko-KR')} PV</td>
              <td style="text-align:left;font-size:12.5px"><a href="${esc(ps.mustDoNow[0].href)}" target="_blank">${esc(ps.mustDoNow[0].label)}</a></td>
            </tr>`;
          }).join('')}
        </tbody>
      </table>
    </div>
  </section>

  <section class="card admin-sec">
    <h2 class="card-h">외부 분석·수익화 도구 연동 현황</h2>
    <ul class="env-list">
      ${envItems.map(([name, ok, detail]) => `<li><span class="env-dot ${ok ? 'on' : 'off'}">${ok ? '활성' : '대기'}</span><div><strong>${esc(name)}</strong><small>${esc(detail)}</small></div></li>`).join('')}
    </ul>
  </section>
</div>`;
}

module.exports = { loginView, dashboardView, deviceEnrolledView };
