/* BoozaThink Global UI — Theme, Navigation, Slider Track Fill, Instant Search Modal, Page Summary Share */
(function () {
  'use strict';

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  function syncRangeFill(el) {
    if (!el || el.type !== 'range') return;
    var min = parseFloat(el.min) || 0;
    var max = parseFloat(el.max) || 100;
    var val = parseFloat(el.value);
    if (!Number.isFinite(val)) val = min;
    var pct = max > min ? Math.max(0, Math.min(100, ((val - min) / (max - min)) * 100)) : 0;
    el.style.setProperty('--p', pct.toFixed(1) + '%');
  }

  window.BTSyncRangeFill = syncRangeFill;

  function initRanges(root) {
    (root || document).querySelectorAll('input[type="range"]').forEach(syncRangeFill);
  }

  document.addEventListener('input', function (e) {
    if (e.target && e.target.type === 'range') syncRangeFill(e.target);
  });

  // Theme toggle
  var themeBtn = document.getElementById('theme-toggle');
  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      var cur = document.documentElement.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
      var next = cur === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', next);
      try { localStorage.setItem('bt-theme', next); } catch (e) {}
    });
  }

  // Mobile menu toggle
  var menuBtn = document.getElementById('menu-toggle');
  var nav = document.getElementById('gnb-nav');
  if (menuBtn && nav) {
    menuBtn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
      menuBtn.textContent = open ? '✕' : '☰';
    });
  }

  // Calculator dropdown toggle
  document.querySelectorAll('.has-dd').forEach(function (li) {
    var btn = li.querySelector('.dd-btn');
    if (!btn) return;
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = li.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });

  document.addEventListener('click', function (e) {
    document.querySelectorAll('.has-dd.open').forEach(function (li) {
      if (!li.contains(e.target)) {
        li.classList.remove('open');
        var b = li.querySelector('.dd-btn');
        if (b) b.setAttribute('aria-expanded', 'false');
      }
    });
  });

  // ── Instant Site-Wide Search Modal (/ or Ctrl+K) ──
  var searchModal = document.getElementById('bt-search-modal');
  var searchBtn = document.getElementById('search-toggle');
  var searchClose = document.getElementById('bt-search-close');
  var searchInp = document.getElementById('bt-search-input');
  var searchRes = document.getElementById('bt-search-results');
  var searchTags = document.getElementById('bt-search-tags');
  var searchIdx = null;
  var searchLoading = false;

  function loadSearchIndex(cb) {
    if (searchIdx) { cb(searchIdx); return; }
    if (searchLoading) return;
    searchLoading = true;
    fetch('/api/search-index').then(function (r) { return r.json(); }).then(function (d) {
      searchLoading = false;
      searchIdx = (d && Array.isArray(d.items)) ? d.items : [];
      cb(searchIdx);
    }).catch(function () {
      searchLoading = false;
      searchIdx = [];
      cb(searchIdx);
    });
  }

  function renderSearchResults(q) {
    if (!searchRes) return;
    loadSearchIndex(function (items) {
      var raw = String(q || '').trim().toLowerCase();
      var tokens = raw ? raw.split(/\s+/).filter(Boolean) : [];
      var scored = [];
      items.forEach(function (it) {
        if (!tokens.length) {
          if (it.kind === '정밀 시뮬레이터' || it.kind === '핵심 서비스') scored.push({ it: it, sc: it.kind === '정밀 시뮬레이터' ? 20 : 10 });
          return;
        }
        var titleL = (it.title || '').toLowerCase();
        var subL = (it.sub || '').toLowerCase();
        var kwL = (it.kw || '').toLowerCase();
        var badgeL = (it.badge || '').toLowerCase();
        var sc = 0;
        var allMatch = true;
        tokens.forEach(function (tk) {
          var hit = 0;
          if (titleL.indexOf(tk) >= 0) hit += 15;
          if (badgeL.indexOf(tk) >= 0) hit += 8;
          if (subL.indexOf(tk) >= 0) hit += 6;
          if (kwL.indexOf(tk) >= 0) hit += 4;
          if (!hit) allMatch = false;
          sc += hit;
        });
        if (allMatch && sc > 0) {
          if (it.kind === '정밀 시뮬레이터') sc += 5;
          scored.push({ it: it, sc: sc });
        }
      });
      scored.sort(function (a, b) { return b.sc - a.sc; });
      var top = scored.slice(0, 12);
      if (!top.length) {
        searchRes.innerHTML = '<div class="bt-sr-empty">일치하는 결과가 없습니다. <strong>폐업, 권리금, 프랜차이즈, 주휴수당, 노란우산, 부가세, 배달</strong> 같은 단어로 검색하거나 <a href="/requests">원하는 계산기를 직접 신청</a>해 보세요.</div>';
        return;
      }
      searchRes.innerHTML = top.map(function (row) {
        var it = row.it;
        var isCalc = it.kind === '정밀 시뮬레이터';
        return '<a class="bt-sr-item' + (isCalc ? ' is-calc' : '') + '" href="' + esc(it.href) + '">' +
          '<div class="bt-sr-top"><span class="pill">' + esc(it.badge) + '</span><span class="bt-sr-kind">' + esc(it.kind) + '</span></div>' +
          '<strong>' + esc(it.title) + '</strong>' +
          '<p>' + esc(it.sub) + '</p>' +
        '</a>';
      }).join('');
    });
  }

  function openSearch(prefill) {
    if (!searchModal) return;
    searchModal.hidden = false;
    document.body.style.overflow = 'hidden';
    if (searchInp) {
      if (typeof prefill === 'string') searchInp.value = prefill;
      renderSearchResults(searchInp.value);
      setTimeout(function () { searchInp.focus(); }, 20);
    }
    if (window.BTTrack) window.BTTrack('site_search');
  }

  function closeSearch() {
    if (!searchModal || searchModal.hidden) return;
    searchModal.hidden = true;
    document.body.style.overflow = '';
  }

  window.BTOpenSearch = openSearch;

  if (searchBtn) searchBtn.addEventListener('click', function () { openSearch(); });
  if (searchClose) searchClose.addEventListener('click', closeSearch);
  if (searchModal) {
    searchModal.addEventListener('click', function (e) {
      if (e.target === searchModal) closeSearch();
    });
  }
  if (searchInp) {
    searchInp.addEventListener('input', function () { renderSearchResults(searchInp.value); });
    searchInp.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' && searchRes) {
        var first = searchRes.querySelector('a.bt-sr-item');
        if (first) window.location.href = first.getAttribute('href');
      }
    });
  }
  if (searchTags) {
    searchTags.addEventListener('click', function (e) {
      var chip = e.target.closest('[data-q]');
      if (!chip || !searchInp) return;
      searchInp.value = chip.getAttribute('data-q');
      renderSearchResults(searchInp.value);
      searchInp.focus();
    });
  }

  document.querySelectorAll('[data-open-search]').forEach(function (el) {
    el.addEventListener('click', function () {
      openSearch(el.getAttribute('data-open-search') || '');
    });
  });

  // ── Page-Level KakaoTalk / Group-Chat Summary Share (Articles & Policy Radar) ──
  document.addEventListener('click', function (e) {
    var btn = e.target.closest('[data-share-page]');
    if (!btn) return;
    var mode = btn.getAttribute('data-share-page');
    var title = btn.getAttribute('data-share-title') || document.title;
    var summary = btn.getAttribute('data-share-summary') || '';
    var url = window.location.href;
    var text = '[부자생각 핵심 브리핑]\n• ' + title + (summary ? '\n• 핵심: ' + summary : '') + '\n▶ 자세히 보기 & 내 매장 계산: ' + url;
    var toast = btn.parentElement && btn.parentElement.querySelector('[data-share-toast]');
    function notify(msg) {
      if (!toast) return;
      toast.textContent = msg;
      setTimeout(function () { toast.textContent = ''; }, 3200);
    }
    if (window.BTTrack) window.BTTrack('share_summary');
    if (mode === 'native' && navigator.share && /Mobi|Android|iPhone|iPad/i.test(navigator.userAgent || '')) {
      navigator.share({ title: title, text: text, url: url }).catch(function () {});
      return;
    }
    function fallbackCopy(str, doneMsg) {
      var ta = document.createElement('textarea');
      ta.value = str;
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand('copy'); notify(doneMsg || '복사되었습니다!'); } catch (_) {}
      document.body.removeChild(ta);
    }
    var payload = mode === 'url' ? url : text;
    var okMsg = mode === 'url' ? '페이지 링크가 복사되었습니다!' : '카톡·단톡방에 붙여넣을 핵심 요약과 링크가 복사되었습니다!';
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(payload).then(function () {
        notify(okMsg);
      }).catch(function () {
        fallbackCopy(payload, okMsg);
      });
    } else {
      fallbackCopy(payload, okMsg);
    }
  });

  function cleanLeadPageUrl() {
    try {
      var u = new URL(window.location.href);
      var prof = u.searchParams.get('profile');
      var safeProf = (prof && /^[a-zA-Z0-9_-]{1,40}$/.test(prof)) ? '?profile=' + prof : '';
      return u.origin + u.pathname + safeProf;
    } catch (_) {
      return window.location.pathname || '/';
    }
  }

  function isValidEmail(s) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(String(s || '').trim());
  }

  document.addEventListener('click', function (e) {
    var ckBtn = e.target.closest('[data-checkup-share]');
    if (ckBtn) {
      var txt = ckBtn.getAttribute('data-checkup-share') || '';
      var ckToast = ckBtn.parentElement && ckBtn.parentElement.querySelector('[data-checkup-toast]');
      function notifyCk(m) {
        if (!ckToast) return;
        ckToast.textContent = m;
        setTimeout(function () { ckToast.textContent = ''; }, 3000);
      }
      if (window.BTTrack) window.BTTrack('share_summary');
      if (navigator.share && /Mobi|Android|iPhone|iPad/i.test(navigator.userAgent || '')) {
        navigator.share({ title: '부자생각 30초 매장 진단표', text: txt }).catch(function () {});
        return;
      }
      function fallbackCkCopy() {
        var ta = document.createElement('textarea');
        ta.value = txt;
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        try { document.execCommand('copy'); notifyCk('✔ 카톡·단톡방 공유용 진단 요약이 복사되었습니다!'); } catch (_) {}
        document.body.removeChild(ta);
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(txt).then(function () {
          notifyCk('✔ 카톡·단톡방 공유용 진단 요약이 복사되었습니다!');
        }).catch(fallbackCkCopy);
      } else {
        fallbackCkCopy();
      }
      return;
    }

    var mClick = e.target.closest('[data-monetize-click]');
    if (mClick && window.BTTrack) {
      window.BTTrack('monetize_click');
    }
  });

  document.addEventListener('submit', function (e) {
    var mf = e.target.closest('[data-monetize-form]');
    if (!mf) return;
    e.preventDefault();
    var trackId = mf.getAttribute('data-monetize-form') || '';
    var trackTitle = mf.getAttribute('data-monetize-title') || '';
    var memoEl = mf.querySelector('input[name="memo"]');
    var emailEl = mf.querySelector('input[name="email"]');
    var hpEl = mf.querySelector('input[name="website"]');
    var btn = mf.querySelector('button[type="submit"]');
    var toast = mf.querySelector('[data-monetize-toast]');
    var memo = (memoEl && memoEl.value || '').trim();
    var email = (emailEl && emailEl.value || '').trim();
    if (memo.length < 4) {
      if (toast) toast.textContent = '지역·업종·필요 조건을 간단히 적어 주세요.';
      return;
    }
    if (!isValidEmail(email)) {
      if (toast) toast.textContent = '올바른 이메일 주소를 입력해 주세요.';
      return;
    }
    if (btn) btn.disabled = true;
    if (toast) toast.textContent = '신청 접수 중...';
    fetch('/api/biz/contact', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        category: 'monetize-lead',
        email: email,
        page_url: cleanLeadPageUrl(),
        website: hpEl ? hpEl.value : '',
        message: '[' + trackId + ' · ' + trackTitle + '] ' + memo
      })
    }).then(function (r) { return r.json(); }).then(function (d) {
      if (btn) btn.disabled = false;
      if (d && d.ok) {
        if (window.BTTrack) window.BTTrack('monetize_lead');
        if (toast) toast.textContent = '정상 접수되었습니다! 검증된 조건·안내 자료가 준비되는 즉시 이메일로 전달해 드립니다.';
        mf.reset();
      } else {
        if (toast) toast.textContent = (d && d.error) ? d.error : '이메일 주소를 정확히 입력해 주세요.';
      }
    }).catch(function () {
      if (btn) btn.disabled = false;
      if (toast) toast.textContent = '일시적인 통신 오류가 발생했습니다. 잠시 후 다시 시도해 주세요.';
    });
  });

  document.addEventListener('submit', function (e) {
    var pf = e.target.closest('[data-pro-report-form]');
    if (!pf) return;
    e.preventDefault();
    var memoEl = pf.querySelector('input[name="memo"]');
    var emailEl = pf.querySelector('input[name="email"]');
    var consentEl = pf.querySelector('input[name="consent"]');
    var hpEl = pf.querySelector('input[name="website"]');
    var btn = pf.querySelector('button[type="submit"]');
    var toast = pf.querySelector('[data-pro-report-toast]');
    var memo = (memoEl && memoEl.value || '').trim();
    var email = (emailEl && emailEl.value || '').trim();
    if (memo.length < 3) {
      if (toast) toast.textContent = '리포트 제출 용도나 희망 업종을 간단히 적어 주세요.';
      return;
    }
    if (!isValidEmail(email)) {
      if (toast) toast.textContent = '안내를 받으실 이메일 주소를 정확히 입력해 주세요.';
      return;
    }
    if (consentEl && !consentEl.checked) {
      if (toast) toast.textContent = '이메일 안내 발송을 위한 개인정보 수집 동의에 체크해 주세요.';
      return;
    }
    var profBanner = document.querySelector('[data-sel-prof-name]');
    var profTxt = profBanner ? String(profBanner.textContent || '').replace(/^선택된 업종:\s*/, '').trim() : '창업통합';
    if (btn) btn.disabled = true;
    if (toast) toast.textContent = '대기 명단 등록 중...';
    fetch('/api/biz/contact', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        category: 'pro-report',
        email: email,
        page_url: cleanLeadPageUrl(),
        website: hpEl ? hpEl.value : '',
        message: '[Pro 15p 사업계획 PDF 대기신청 · ' + profTxt + '] ' + memo
      })
    }).then(function (r) { return r.json(); }).then(function (d) {
      if (btn) btn.disabled = false;
      if (d && d.ok) {
        if (window.BTTrack) window.BTTrack('pro_report_waitlist');
        if (toast) toast.textContent = '대기 명단에 정상 등록되었습니다! 15p 제출용 리포트 PDF 안내 시 이메일로 우선 연락드리겠습니다.';
        pf.reset();
      } else {
        if (toast) toast.textContent = (d && d.error) ? d.error : '이메일 주소를 정확히 입력해 주세요.';
      }
    }).catch(function () {
      if (btn) btn.disabled = false;
      if (toast) toast.textContent = '일시적인 통신 오류가 발생했습니다. 잠시 후 다시 시도해 주세요.';
    });
  });

  document.addEventListener('keydown', function (e) {
    var tag = (e.target && e.target.tagName) || '';
    var inInput = tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || (e.target && e.target.isContentEditable);
    if (((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') || (!inInput && e.key === '/')) {
      e.preventDefault();
      openSearch();
      return;
    }
    if (e.key === 'Escape') {
      closeSearch();
      document.querySelectorAll('.has-dd.open').forEach(function (li) {
        li.classList.remove('open');
        var b = li.querySelector('.dd-btn');
        if (b) b.setAttribute('aria-expanded', 'false');
      });
      if (nav && nav.classList.contains('open')) {
        nav.classList.remove('open');
        if (menuBtn) { menuBtn.setAttribute('aria-expanded', 'false'); menuBtn.textContent = '☰'; }
      }
    }
  });

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', function () { initRanges(document); });
  } else {
    initRanges(document);
  }
})();
