/*
 * BuyPath website counters (https://mmcapitals.com/buypath/privacy/).
 * Sends fixed category values to daily totals: event, page name, source category, result, link position.
 * No cookies, no localStorage/sessionStorage, no identifier, no fingerprint, no URL, no referrer value.
 * Nothing is sent with Do Not Track or Global Privacy Control. Every error is swallowed.
 * ?bp_test=1 marks the events of this page load and is added to internal BuyPath links on click.
 */
(function () {
  'use strict';

  var ENDPOINT = 'https://buypath-preflight.fly.dev/e';
  var SITE = 'mmcapitals.com';

  // Must match the service enums (buypath-preflight src/events.js).
  var PAGES = ['home', 'add-to-cart-not-working', 'checkout-not-working', 'shopify-no-sales',
    'mobile-add-to-cart-not-working', 'cart-not-updating', 'products-not-showing', 'products-showing-sold-out',
    'shipping-not-available', 'buy-it-now-not-working', 'discount-code-not-working', 'partners', 'compare'];
  var PLACEMENTS = ['nav', 'how', 'preflight-pass', 'preflight-unverified', 'preflight-problem',
    'completed', 'step1', 'step2', 'step3', 'example', 'recording', 'guide', 'footer'];
  var RESULTS = {
    guided_test: ['started', 'problem_step1', 'problem_step2', 'problem_step3', 'completed'],
    har_analyzed: ['own', 'sample', 'parse_error'],
    check_completed: ['tech_error']
  };

  // Source categories. Hosts match exactly or as a subdomain; checked in this order.
  var HOSTS = [
    ['community', ['community.shopify.com']],
    ['shopify', ['shopify.com']],
    ['email', ['mail.google.com', 'outlook.live.com', 'outlook.office.com', 'outlook.office365.com', 'mail.yahoo.com']],
    ['ai', ['chatgpt.com', 'chat.openai.com', 'openai.com', 'perplexity.ai', 'claude.ai', 'gemini.google.com',
      'copilot.microsoft.com', 'copilot.cloud.microsoft']],
    ['social', ['reddit.com', 'x.com', 't.co', 'twitter.com', 'linkedin.com', 'lnkd.in', 'facebook.com', 'fb.com',
      'youtube.com', 'youtu.be']],
    ['search', ['bing.com', 'duckduckgo.com', 'yahoo.com', 'ecosia.org', 'baidu.com', 'yandex.com', 'yandex.ru',
      'search.brave.com', 'startpage.com', 'qwant.com']]
  ];
  var GOOGLE = /(^|\.)google\.[a-z]{2,3}(\.[a-z]{2})?$/;
  // utm_source words. Paid mediums win over the source.
  var SOURCES = [
    ['community', ['community.shopify.com', 'shopify-community', 'shopify_community']],
    ['shopify', ['shopify', 'shopify.com', 'apps.shopify.com', 'shopify-app-store']],
    ['ai', ['chatgpt', 'chatgpt.com', 'openai', 'perplexity', 'perplexity.ai', 'claude', 'claude.ai', 'gemini', 'copilot']],
    ['social', ['reddit', 'x', 'twitter', 'linkedin', 'facebook', 'fb', 'youtube']],
    ['search', ['google', 'bing', 'duckduckgo', 'yahoo', 'ecosia', 'baidu', 'yandex', 'brave', 'startpage', 'qwant']],
    ['email', ['email', 'newsletter', 'mail']]
  ];
  var PAID = ['cpc', 'ppc', 'paid', 'paidsearch', 'paid_search', 'paid-search', 'paidsocial', 'paid_social',
    'paid-social', 'display', 'cpm', 'ads', 'ad'];

  function has(list, value) { return list.indexOf(value) !== -1; }

  function hostIn(host, list) {
    for (var i = 0; i < list.length; i++) {
      var d = list[i];
      if (host === d || host.slice(-(d.length + 1)) === '.' + d) return true;
    }
    return false;
  }

  function fromHost(host, ownHost) {
    host = String(host || '').toLowerCase().replace(/\.$/, '');
    if (!host) return 'direct';
    if (host === ownHost || host === SITE || host === 'www.' + SITE) return 'internal';
    for (var i = 0; i < HOSTS.length; i++) if (hostIn(host, HOSTS[i][1])) return HOSTS[i][0];
    if (GOOGLE.test(host)) return 'search';
    return 'other';
  }

  // Channel from the query (utm_medium/utm_source only) or else the referrer's host. Never sent raw.
  function classify(search, referrer, ownHost) {
    var params;
    try { params = new URLSearchParams(search || ''); } catch (e) { params = null; }
    var medium = params ? String(params.get('utm_medium') || '').toLowerCase().trim() : '';
    var source = params ? String(params.get('utm_source') || '').toLowerCase().trim() : '';
    if (medium || source) {
      if (has(PAID, medium)) return 'ads';
      if (medium === 'email' || medium === 'newsletter') return 'email';
      for (var i = 0; i < SOURCES.length; i++) if (has(SOURCES[i][1], source)) return SOURCES[i][0];
      if (medium === 'social') return 'social';
      if (medium === 'organic') return 'search';
      return 'other';
    }
    var host = '';
    if (referrer) {
      try { host = new URL(referrer).hostname; } catch (e) { return 'other'; }
    }
    return fromHost(host, String(ownHost || '').toLowerCase());
  }

  function pageFromPath(pathname) {
    var m = /^\/buypath\/(?:([a-z0-9-]+)\/)?(?:index\.html)?$/.exec(String(pathname || ''));
    if (!m) return '';
    var page = m[1] || 'home';
    return has(PAGES, page) ? page : '';
  }

  // Link position: data-bp-placement, else utm_content, else utm_medium=guide → "guide".
  function placementFor(href, data) {
    if (data && has(PLACEMENTS, data)) return data;
    var url;
    try { url = new URL(href); } catch (e) { return ''; }
    if (url.hostname !== 'apps.shopify.com') return '';
    var content = url.searchParams.get('utm_content') || '';
    if (has(PLACEMENTS, content)) return content;
    if (url.searchParams.get('utm_medium') === 'guide') return 'guide';
    return '';
  }

  // ?bp_test=1 carried to an internal BuyPath link, without storage. '' when nothing changes.
  function withTest(href, origin) {
    try {
      var u = new URL(href);
      if (u.origin !== origin || !/^\/buypath\//.test(u.pathname) || u.searchParams.get('bp_test') === '1') return '';
      u.searchParams.set('bp_test', '1');
      return u.href;
    } catch (e) { return ''; }
  }

  function optedOut(nav, win) {
    try {
      return Boolean((nav && (nav.doNotTrack === '1' || nav.globalPrivacyControl === true)) ||
        (win && win.doNotTrack === '1'));
    } catch (e) { return true; }
  }

  var internal = { classify: classify, pageFromPath: pageFromPath, placementFor: placementFor, withTest: withTest, optedOut: optedOut,
    PAGES: PAGES, PLACEMENTS: PLACEMENTS, RESULTS: RESULTS };

  var ctx = null;
  try {
    var loc = window.location;
    var off = optedOut(window.navigator, window);
    var test = false;
    try { test = new URLSearchParams(loc.search).get('bp_test') === '1'; } catch (e) { test = false; }
    var page = pageFromPath(loc.pathname);
    var channel = classify(loc.search, document.referrer, loc.hostname);
    ctx = { off: off, origin: loc.origin, live: loc.protocol === 'https:' && loc.hostname === SITE, page: page, channel: channel, test: test };
  } catch (e) { ctx = null; }

  function send(body) {
    try {
      if (!ctx || ctx.off || !ctx.live || !ctx.page) return;
      var p = fetch(ENDPOINT, {
        method: 'POST', keepalive: true, credentials: 'omit', cache: 'no-store', referrerPolicy: 'no-referrer',
        headers: { 'content-type': 'text/plain' }, body: JSON.stringify(body)
      });
      if (p && typeof p.catch === 'function') p.catch(function () {});
    } catch (e) { /* ignore */ }
  }

  function base(event) {
    var body = { event: event, page: ctx.page, channel: ctx.channel };
    if (ctx.test) body.test = true;
    return body;
  }

  // Public: track('guided_test', 'started'), track('har_analyzed', 'own'), track('check_completed', 'tech_error').
  function track(event, result) {
    try {
      if (!ctx || !RESULTS[event] || !has(RESULTS[event], result)) return;
      var body = base(event);
      body.result = result;
      send(body);
    } catch (e) { /* ignore */ }
  }

  // Public: extra fields for the /check body. Empty when opted out.
  function checkFields() {
    try {
      if (!ctx || ctx.off || !ctx.page) return {};
      var f = { page: ctx.page, channel: ctx.channel };
      if (ctx.test) f.test = true;
      return f;
    } catch (e) { return {}; }
  }

  function onClick(event) {
    try {
      if (event.type === 'auxclick' && event.button !== 1) return;
      var a = event.target && event.target.closest ? event.target.closest('a[href]') : null;
      if (!a) return;
      if (ctx.test) {
        var next = withTest(a.href, ctx.origin);
        if (next) a.setAttribute('href', next);
      }
      var placement = placementFor(a.href, a.getAttribute('data-bp-placement'));
      if (!placement) return;
      var body = base('install_clicked');
      body.placement = placement;
      send(body);
    } catch (e) { /* ignore: navigation is never delayed or blocked */ }
  }

  try {
    window.BuyPathEvents = { track: track, checkFields: checkFields, _internal: internal };
    if (ctx && !ctx.off) {
      document.addEventListener('click', onClick, true);
      document.addEventListener('auxclick', onClick, true);
      send(base('page_view'));
    }
  } catch (e) { /* ignore */ }
})();
