'use strict';
const db = require('../lib/db');
const { esc, normalizeAdSenseClient, DEFAULT_ADSENSE_CLIENT } = require('./layout');
const { icon } = require('./icons');
const { parseMonetizeConfig, findTrackForCalculator } = require('../data/monetization-plan');

function currentConfig() {
  return parseMonetizeConfig(db.getSiteConfig('monetize_cfg'));
}

function renderAdUnit(slotId, contextLabel) {
  if (!slotId) return '';
  const ads = normalizeAdSenseClient(process.env.ADSENSE_CLIENT || db.getSiteConfig('adsense_client') || DEFAULT_ADSENSE_CLIENT);
  if (!ads) return '';
  return `
<aside class="ad-slot-wrap" aria-label="${esc(contextLabel || '광고 영역')}">
  <span class="ad-slot-label">광고 · Sponsored</span>
  <ins class="adsbygoogle"
       style="display:block"
       data-ad-client="${esc(ads.caPub)}"
       data-ad-slot="${esc(slotId)}"
       data-ad-format="auto"
       data-full-width-responsive="true"></ins>
  <script>(adsbygoogle = window.adsbygoogle || []).push({});</script>
</aside>`;
}

function renderCalcMonetizeBlock(calcSlug) {
  const cfg = currentConfig();
  const adHtml = renderAdUnit(cfg.adSlotCalc, '시뮬레이터 하단 스폰서 광고');
  if (cfg.mode === 'safe_off') return adHtml;

  const track = findTrackForCalculator(calcSlug);
  if (!track) return adHtml;
  const tCfg = (cfg.tracks && cfg.tracks[track.id]) || { enabled: true, url: '', btnLabel: '' };
  if (!tCfg.enabled) return adHtml;

  if (cfg.mode === 'affiliate_link' && tCfg.url) {
    const label = tCfg.btnLabel || track.affiliateDefaultLabel;
    return `
<div class="card monetize-card" data-monetize-track="${esc(track.id)}">
  <div class="monetize-top">
    <span class="pill">${esc(track.badge)}</span>
    <span class="monetize-tag">제휴 · 파트너 연결</span>
  </div>
  <h3 class="monetize-h">${esc(track.title)}</h3>
  <p class="monetize-p">${esc(track.leadDesc)}</p>
  <div class="monetize-foot">
    <a class="btn btn-primary" href="${esc(tCfg.url)}" target="_blank" rel="sponsored noopener" data-monetize-click="${esc(track.id)}">${esc(label)}</a>
    <small class="monetize-disc">※ 위 링크를 통해 제휴 서비스를 이용하실 경우 부자생각 연구소 운영을 위한 소정의 제휴 수수료를 제공받을 수 있습니다.</small>
  </div>
</div>${adHtml}`;
  }

  // lead_test 모드 (또는 affiliate_link 모드인데 아직 외부 URL 미입력 시 자체 수요검증 리드 폼으로 동작)
  return `
<div class="card monetize-card" data-monetize-track="${esc(track.id)}">
  <div class="monetize-top">
    <span class="pill">${esc(track.badge)}</span>
    <span class="monetize-tag">${icon('shield', 13)} 부자생각 실행 안내</span>
  </div>
  <h3 class="monetize-h">${esc(track.title)}</h3>
  <p class="monetize-p">${esc(track.leadDesc)}</p>
  <form class="monetize-lead-form" data-monetize-form="${esc(track.id)}" data-monetize-title="${esc(track.title)}" novalidate>
    <div class="monetize-form-row">
      <input type="text" name="memo" required placeholder="지역 · 업종 · 필요 조건 (예: 서울 마포 20평 식당 / 테이블오더 10대)" class="admin-input">
      <input type="email" name="email" required placeholder="안내받을 이메일 주소" class="admin-input">
      <input type="text" name="website" style="display:none" tabindex="-1" autocomplete="off">
      <button type="submit" class="btn btn-primary">${esc(track.ctaButtonLabel)}</button>
    </div>
    <span class="toast" data-monetize-toast role="status" aria-live="polite"></span>
  </form>
</div>${adHtml}`;
}

function renderCalcAdSlotOnly() {
  const cfg = currentConfig();
  return renderAdUnit(cfg.adSlotCalc, '시뮬레이터 하단 스폰서 광고');
}

function renderArticleAdSlot() {
  const cfg = currentConfig();
  return renderAdUnit(cfg.adSlotArticle, '바이블 본문 하단 스폰서 광고');
}

module.exports = {
  currentConfig,
  renderCalcMonetizeBlock,
  renderCalcAdSlotOnly,
  renderArticleAdSlot
};
