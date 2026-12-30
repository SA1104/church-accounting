'use strict';
/**
 * BoozaThink 단계별 수익화 마스터 설정 & 4대 고단가 트랙 정의 (monetization-plan.js)
 * - 기본값은 'safe_off' (애드센스 1차 심사 통과 전까지 외부 제휴 배너·빈 광고박스를 0개로 유지하는 청정 안전 모드).
 * - 승인 직후 /admin 에서 재배포 없이 1초 만에:
 *   1) 고단가 디스플레이 광고 슬롯(계산기 결과 하단 / 바이블 본문 하단) 활성화
 *   2) 'lead_test' (업체 영업 전 내 사이트에서 실제 사장님 견적·서식 수요가 몇 건 나오는지 사전 신청 수집)
 *   3) 'affiliate_link' (제휴 CPA 링크 또는 스마트스토어/크몽 자체 디지털 실무키트 판매 링크 직결)
 *   로 전환할 수 있다.
 */

const MONETIZE_TRACKS = [
  {
    id: 'table_order',
    calcSlugs: ['labor-automation'],
    badge: '인건비 절감 · 국비 기기',
    title: '스마트상점 국비지원(최대 500만원) 테이블오더 · 키오스크 도입 견적 비교',
    leadDesc: '주 15시간 인건비 절벽을 줄이기 위해 무인기기 도입을 검토 중이신가요? 정식 국비 공급기업 기준 예상 자부담과 약정 조건 안내를 남겨 드립니다.',
    ctaButtonLabel: '우리 매장 무인기기 예상 견적 · 보조금 안내받기',
    affiliateDefaultLabel: '검증된 테이블오더 · 키오스크 조건 비교하기 →',
    estUnitRevenue: '상담·설치 연결당 10만 ~ 35만 원 (B2B 제휴 기준)',
    partnerExamples: '테이블오더·키오스크 제조/유통사, VAN·POS 공식 대리점, 스마트상점 공급기업'
  },
  {
    id: 'demolition_exit',
    calcSlugs: ['store-exit-turnaround'],
    badge: '희망리턴 600만원 정산 요건',
    title: '희망리턴패키지 국비 정산 서류(전자세금계산서·전후 사진) 완비 철거 비교견적',
    leadDesc: '무자료 현금 철거 시 지원금 600만 원이 전액 부결됩니다. 착공 전 비교견적서 발급과 정식 세금계산서 정산이 가능한 검증 업체 안내를 신청하세요.',
    ctaButtonLabel: '희망리턴 정산 가능 철거 비교견적 대기 신청',
    affiliateDefaultLabel: '정산 서류 완비 철거 비교견적 확인하기 →',
    estUnitRevenue: '유효 현장견적·시공 연결당 8만 ~ 25만 원',
    partnerExamples: '정식 실내건축·철거 비교견적 플랫폼, 원상복구 전문 법인, 폐업 집기 매입사'
  },
  {
    id: 'tax_refund',
    calcSlugs: ['vat-income-tax'],
    badge: '세무 기장 · 세금 환급',
    title: '개인사업자 지난 5년 더 낸 종합소득세 환급(경정청구) 점검 & 세무기장 비교',
    leadDesc: '연매출 1억 400만 원 전환 구간이거나 노란우산·고용증대 세액공제를 놓치셨다면 경정청구 환급 점검 및 업종 전문 세무사 기장 견적을 비교해 보세요.',
    ctaButtonLabel: '세무기장 · 세금 환급 점검 안내 신청',
    affiliateDefaultLabel: '더 낸 사업자 세금 환급액 조회하기 →',
    estUnitRevenue: '환급 조회·세무기장 매칭당 3만 ~ 15만 원 (핀테크 CPA / 세무법인 제휴)',
    partnerExamples: '경정청구 세무 핀테크 공식 CPA, 자영업 전문 세무법인·회계사무소'
  },
  {
    id: 'startup_infra',
    calcSlugs: ['startup-master', 'franchise-vs-independent', 'store-rent-breakeven'],
    badge: '신규 오픈 필수 인프라 & 계약 방어',
    title: '신규 매장 오픈 필수 3종(인터넷·CCTV·POS 단말기) 설치 지원금 & 계약 특약 키트',
    leadDesc: '따로 가입하면 놓치는 사업장 인터넷·보안·카드단말기 동시 설치 혜택과 상가 임대차 방어 특약 체크리스트 안내를 받아보세요.',
    ctaButtonLabel: '오픈 인프라 혜택 · 실전 계약 키트 안내 신청',
    affiliateDefaultLabel: '매장 오픈 패키지 혜택 & 실전 키트 보기 →',
    estUnitRevenue: '오픈 패키지 설치당 15만 ~ 40만 원 / 자체 실무키트 판매 시 건당 9,900 ~ 29,000원',
    partnerExamples: '기업용 통신·보안 공식 가입센터, POS·단말기 법인, 자체 제작 임대차·노무 엑셀/PDF 키트'
  }
];

function parseMonetizeConfig(rawStr) {
  let obj = {};
  if (rawStr && typeof rawStr === 'string') {
    try { obj = JSON.parse(rawStr) || {}; } catch (_) { obj = {}; }
  } else if (rawStr && typeof rawStr === 'object') {
    obj = rawStr;
  }
  const mode = ['safe_off', 'lead_test', 'affiliate_link'].includes(obj.mode) ? obj.mode : 'safe_off';
  const cleanSlot = (v) => {
    const m = String(v || '').trim().match(/\d{8,16}/);
    return m ? m[0] : '';
  };
  const cleanUrl = (v) => {
    const s = String(v || '').trim();
    return /^https?:\/\/[^\s"'<>]+$/i.test(s) ? s.slice(0, 400) : '';
  };
  const tracks = {};
  MONETIZE_TRACKS.forEach((t) => {
    const src = (obj.tracks && obj.tracks[t.id]) || {};
    tracks[t.id] = {
      enabled: src.enabled !== false,
      url: cleanUrl(src.url),
      btnLabel: String(src.btnLabel || '').trim().slice(0, 60)
    };
  });
  return {
    mode,
    adSlotCalc: cleanSlot(obj.adSlotCalc),
    adSlotArticle: cleanSlot(obj.adSlotArticle),
    tracks
  };
}

function findTrackForCalculator(calcSlug) {
  return MONETIZE_TRACKS.find((t) => t.calcSlugs.includes(calcSlug)) || null;
}

const OUTREACH_EMAIL_TEMPLATE = `제목: [제휴 제안] 자영업·예비창업자 정밀 손익 플랫폼 ‘부자생각(BoozaThink)’ 공식 실행 파트너 제안

안녕하세요, 사업자 창업·손익·정책자금 시뮬레이션 연구소 부자생각(https://boozathink.com / 공식 유튜브 @BoozaThink) 운영팀입니다.

부자생각은 단순 정보성 블로그가 아니라 예비창업자와 매장 운영 사장님이 실제 본인 매장의 매출·원가·인건비·보증대출·철거비를 입력해 의사결정을 내리는 10대 정밀 시뮬레이터와 30편의 실전 바이블을 운영하고 있습니다.

현재 계산을 마친 진성 사업자분들이 결과 화면 직후 바로 실행 단계(비교견적 / 전문 상담 / 기기 도입)로 이어질 수 있도록 카테고리별 단 1곳의 ‘공식 검증 파트너’ 슬롯을 운영하고자 제안드립니다.

[제휴 가능 방식]
1) 해당 시뮬레이터 결과 하단 단독 실행 카드 연결 (성과형 리드 CPA 또는 월 고정 스폰서십)
2) 부자생각 공식 유튜브(@BoozaThink) 실전 브리핑 영상 및 고정댓글 동시 노출

공식 미디어킷 및 제휴 안내: https://boozathink.com/partners
검토 후 회신 주시면 최근 시뮬레이터 실행 통계와 함께 구체적인 협업 조건을 논의드리겠습니다. 감사합니다.`;

module.exports = {
  MONETIZE_TRACKS,
  parseMonetizeConfig,
  findTrackForCalculator,
  OUTREACH_EMAIL_TEMPLATE
};
