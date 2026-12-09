'use strict';
/**
 * BoozaThink IndexNow Instant AI & Search Indexing Pusher (ping_indexnow.js)
 * - Bing(ChatGPT Search / Microsoft Copilot / DuckDuckGo 핵심 인덱스) 및 IndexNow 연동 검색엔진에
 *   boozathink.com의 전체 정규 URL(시뮬레이터 9종, /facts, /policy-radar, 바이블 27편, llms-full.txt 등)을 즉시 전송한다.
 */
const content = require('../data');
const seo = require('../views/seo');
const layout = require('../views/layout');

const INDEXNOW_KEY = 'b002a7b1f8c94e31a6d2027b002a741c';

async function main() {
  const urlList = seo.allPaths(content)
    .filter((u) => !u.path.endsWith('.txt'))
    .map((u) => layout.abs(u.path));
  urlList.push(layout.abs('/llms.txt'), layout.abs('/llms-full.txt'));

  console.log(`[IndexNow] Submitting ${urlList.length} canonical URLs for boozathink.com...`);
  const res = await fetch('https://api.indexnow.org/IndexNow', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json; charset=utf-8' },
    body: JSON.stringify({
      host: 'boozathink.com',
      key: INDEXNOW_KEY,
      keyLocation: `https://boozathink.com/${INDEXNOW_KEY}.txt`,
      urlList
    })
  });
  const txt = await res.text().catch(() => '');
  console.log(`[IndexNow] HTTP ${res.status} ${res.statusText}`, txt ? `| ${txt}` : '(Accepted)');
  if (res.status !== 200 && res.status !== 202) {
    process.exit(1);
  }
}

main().catch((err) => {
  console.error('[IndexNow Error]', err);
  process.exit(1);
});
