'use strict';
/**
 * BoozaThink 사업자 정책 · 금리 수시 모니터링 스캐너 (monitor_policy_radar.js)
 * 실행: node backend/scripts/monitor_policy_radar.js
 * 역할:
 *  1) 대한민국 정책브리핑(korea.kr) 경제·소상공인 RSS, 한국은행(BOK) 기준금리 페이지, 중소벤처기업부·금융위·고용부 키워드 피드를 점검한다.
 *  2) 현재 BoozaThink 마스터 기준값(facts.js / rates.js / policy-changes.js)과 대조해
 *     신규 사업자 관련 정책·금리 헤드라인 및 변화 시그널을 추출한다.
 *  3) 최신 스캔 스냅샷을 backend/data/policy-monitor-latest.json 에 기록하여 /admin 상황판에서 즉시 열람할 수 있게 한다.
 */
const fs = require('fs');
const path = require('path');
const https = require('https');

const facts = require('../data/facts');
const rates = require('../lib/rates');
const { RADAR_VERIFIED_AT, POLICY_CHANGES } = require('../data/policy-changes');

const OUT_JSON = path.join(__dirname, '..', 'data', 'policy-monitor-latest.json');

const BIZ_KEYWORDS = [
  '소상공인', '자영업', '정책자금', '대환대출', '전환보증', '신용보증', '특례보증',
  '기준금리', '최저임금', '최저시급', '주휴수당', '노란우산', '간이과세', '부가가치세',
  '카드수수료', '우대수수료', '배달비', '택배비', '상생요금제', '스마트상점', '희망리턴',
  '온누리', '폐업', '분할상환', '이차보전', '소진공', '중소벤처기업부'
];

const OFFICIAL_FEEDS = [
  {
    name: '정부 정책브리핑(korea.kr) 소상공인·자영업 공시',
    url: 'https://news.google.com/rss/search?q=site:korea.kr+(%EC%86%8C%EC%83%81%EA%B3%B5%EC%9D%B8+OR+%EC%A0%95%EC%B1%85%EC%9E%90%EA%B8%88+OR+%EC%B5%9C%EC%A0%80%EC%9E%84%EA%B8%88+OR+%EB%85%B8%EB%9E%80%EC%9A%B0%EC%82%B0)&hl=ko&gl=KR&ceid=KR:ko'
  },
  {
    name: '사업자 대출금리·보증·수수료 정책 속보',
    url: 'https://news.google.com/rss/search?q=(%EC%86%8C%EC%83%81%EA%B3%B5%EC%9D%B8+%EB%8C%80%ED%99%98%EB%8C%80%EC%B6%9C+OR+%EC%A7%80%EC%97%AD%EC%8B%A0%EB%B3%B4+%ED%8A%B9%EB%A1%80%EB%B3%B4%EC%A6%9D+OR+%ED%95%9C%EA%B5%AD%EC%9D%80%ED%96%89+%EA%B8%B0%EC%A4%80%EA%B8%88%EB%A6%AC+OR+%EC%B9%B4%EB%93%9C+%EC%9A%B0%EB%8C%80%EC%88%98%EC%88%98%EB%A3%8C)+when:14d&hl=ko&gl=KR&ceid=KR:ko'
  },
  {
    name: '한국은행 기준금리 공식 고시표',
    url: 'https://www.bok.or.kr/portal/singl/baseRate/list.do?dataSeCd=01&menuNo=200643',
    type: 'html'
  }
];

function fetchText(url, timeoutMs = 8000, redirectsLeft = 3) {
  return new Promise((resolve) => {
    const req = https.get(url, {
      headers: {
        'User-Agent': 'BoozaThinkPolicyMonitor/1.0 (+https://boozathink.com/policy-radar)',
        'Accept': 'application/rss+xml, application/xml, text/xml, text/html;q=0.9, */*;q=0.8'
      },
      timeout: timeoutMs
    }, (res) => {
      if ([301, 302, 303, 307, 308].includes(res.statusCode) && res.headers.location && redirectsLeft > 0) {
        const nextUrl = res.headers.location.startsWith('http')
          ? res.headers.location
          : new URL(res.headers.location, url).toString();
        res.resume();
        return resolve(fetchText(nextUrl, timeoutMs, redirectsLeft - 1));
      }
      if (res.statusCode !== 200) {
        res.resume();
        return resolve({ ok: false, status: res.statusCode, body: '' });
      }
      const chunks = [];
      res.on('data', (c) => chunks.push(c));
      res.on('end', () => resolve({ ok: true, status: 200, body: Buffer.concat(chunks).toString('utf8') }));
    });
    req.on('timeout', () => { req.destroy(); resolve({ ok: false, status: 0, body: '' }); });
    req.on('error', () => resolve({ ok: false, status: 0, body: '' }));
  });
}

function decodeEntities(str) {
  return String(str || '')
    .replace(/<!\[CDATA\[([\s\S]*?)\]\]>/g, '$1')
    .replace(/&amp;/g, '&')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&#39;/g, "'")
    .replace(/&#(\d+);/g, (_, n) => String.fromCharCode(Number(n)))
    .replace(/\s+/g, ' ')
    .trim();
}

function parseRssItems(xml, sourceName) {
  const items = [];
  const itemRegex = /<item\b[^>]*>([\s\S]*?)<\/item>/gi;
  let m;
  while ((m = itemRegex.exec(xml)) !== null) {
    const block = m[1];
    const titleM = /<title[^>]*>([\s\S]*?)<\/title>/i.exec(block);
    const linkM = /<link[^>]*>([\s\S]*?)<\/link>/i.exec(block);
    const dateM = /<(?:pubDate|dc:date)[^>]*>([\s\S]*?)<\/(?:pubDate|dc:date)>/i.exec(block);
    const title = decodeEntities(titleM ? titleM[1] : '');
    const link = decodeEntities(linkM ? linkM[1] : '');
    const pubDate = decodeEntities(dateM ? dateM[1] : '').slice(0, 25);
    if (!title || !link) continue;
    const matchedKeywords = BIZ_KEYWORDS.filter((kw) => title.includes(kw));
    if (matchedKeywords.length > 0) {
      items.push({ source: sourceName, title, link, pubDate, matchedKeywords });
    }
  }
  return items;
}

function extractBokRateFromHtml(html) {
  if (!html) return null;
  // Look for patterns like <td>3.25</td> or 3.25% in the first table row of BOK baseRate list
  const tableMatch = /<tbody[\s\S]*?<\/tbody>/i.exec(html);
  const target = tableMatch ? tableMatch[0] : html;
  const rateMatch = /(?:>|\s)([1-9]\.\d{2})\s*(?:%|<\/td>)/i.exec(target);
  if (!rateMatch) return null;
  const val = Number(rateMatch[1]);
  return Number.isFinite(val) && val >= 0.5 && val <= 10 ? val : null;
}

function nowKstString() {
  const kst = new Date(Date.now() + 9 * 3600 * 1000);
  return kst.toISOString().replace('T', ' ').slice(0, 19) + ' KST';
}

async function main() {
  console.log('=== BoozaThink 사업자 정책 · 금리 수시 모니터링 스캔 시작 ===');
  const mkt = rates.getMarketRatesSummary();
  const checkedAtKst = nowKstString();

  const results = await Promise.all(OFFICIAL_FEEDS.map(async (f) => {
    const res = await fetchText(f.url);
    return { feed: f, res };
  }));

  const liveHeadlines = [];
  const seenTitles = new Set();
  let detectedBokRate = null;
  const feedStatuses = [];

  for (const { feed, res } of results) {
    feedStatuses.push({ name: feed.name, ok: res.ok, status: res.status });
    if (!res.ok) continue;
    if (feed.type === 'html') {
      detectedBokRate = extractBokRateFromHtml(res.body);
    } else {
      const parsed = parseRssItems(res.body, feed.name);
      for (const it of parsed) {
        if (seenTitles.has(it.title)) continue;
        seenTitles.add(it.title);
        liveHeadlines.push(it);
      }
    }
  }

  const rateDrift = detectedBokRate !== null && Math.abs(detectedBokRate - mkt.bokBaseRate) >= 0.01
    ? { previousInApp: mkt.bokBaseRate, detectedLive: detectedBokRate, actionRequired: true }
    : { previousInApp: mkt.bokBaseRate, detectedLive: detectedBokRate, actionRequired: false };

  const snapshot = {
    checkedAtKst,
    radarVerifiedAt: RADAR_VERIFIED_AT,
    masterVerifiedAt: facts.VERIFIED_AT,
    currentBaseline: {
      bokBaseRate: mkt.bokBaseRate,
      refinanceFixedRate: mkt.refinanceFixed,
      minWage2026: facts.WAGE.minHourly2026,
      minWage2027: facts.WAGE.minHourly2027,
      employerIns2026Pct: facts.INSURANCE_BY_YEAR[2026].total,
      employerIns2027Pct: facts.INSURANCE_BY_YEAR[2027].total,
      yellowUmbrellaMaxCapKRW: facts.YELLOW_UMBRELLA_CAPS[0].cap,
      deliverySubsidyCapKRW: facts.POLICY.deliverySubsidyCapKRW,
      closedGuaranteeMaxYears: facts.POLICY.closedGuaranteeMaxYears,
      trackedRadarCount: POLICY_CHANGES.length
    },
    feedStatuses,
    bokRateCheck: rateDrift,
    liveHeadlines: liveHeadlines.slice(0, 15),
    topYoutubeIdeas: POLICY_CHANGES.slice(0, 4).map((p) => ({
      id: p.id,
      badge: p.statusBadge,
      hookTitle: p.youtubeBrief.hookTitle,
      reversalStat: p.youtubeBrief.reversalStat,
      url: `https://boozathink.com/policy-radar#${p.id}`
    }))
  };

  fs.writeFileSync(OUT_JSON, JSON.stringify(snapshot, null, 2) + '\n', 'utf8');

  console.log(`- 점검 시각: ${checkedAtKst}`);
  console.log(`- 사이트 반영 기준일: ${facts.VERIFIED_AT} (정책 레이더 ${POLICY_CHANGES.length}건 활성)`);
  console.log(`- 한국은행 기준금리: 앱 기준 ${mkt.bokBaseRate}% / 실시간 웹 감지 ${detectedBokRate !== null ? detectedBokRate + '%' : '수동/공시 폴백 유지'} ${rateDrift.actionRequired ? '[⚠️ 금리 변동 감지 — 업데이트 필요!]' : '[정상 일치]'}`);
  console.log(`- 공식 피드 사업자 관련 최신 보도·정책 건수: ${liveHeadlines.length}건`);
  liveHeadlines.slice(0, 5).forEach((h, i) => {
    console.log(`  [${i + 1}] (${h.matchedKeywords.join(',')}) ${h.title}`);
  });
  console.log(`- 스냅샷 저장 완료: ${OUT_JSON}`);
}

main().catch((err) => {
  console.error('[monitor_policy_radar] error:', err && err.message);
  process.exit(1);
});
