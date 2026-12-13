/*
 * BuyPath store check (preflight) client.
 * Sends a normalized public store URL (https, host, path) to the preflight API.
 * No credentials, query strings, fragments, cookies or referrer are sent; nothing is stored in the browser.
 * Optional counter fields (page name, source category, test flag) come from events.js and are
 * left out with Do Not Track or Global Privacy Control.
 * Server responses are rendered with textContent only.
 */
(function () {
  'use strict';

  var ENDPOINT = 'https://buypath-preflight.fly.dev/check';
  var TIMEOUT_MS = 30000;
  var APP = 'https://apps.shopify.com/buypath?utm_source=mmcapitals&utm_medium=website&utm_campaign=buypath&utm_content=';
  var STATES = { pass: 'Pass', fail: 'Problem', unknown: 'Not verified' };
  var STEPS = [
    ['product', 'Product page'],
    ['cart', 'Cart'],
    ['checkout', 'Checkout route']
  ];

  // Fixed client-side copy per error code: server text is never shown verbatim.
  var ERRORS = {
    INVALID_URL: 'Enter the full address of a public store, like https://your-store.com.',
    UNSUPPORTED_PATH: 'Use your store homepage or a product page URL (/products/…).',
    DNS_FAILED: 'We couldn’t find this domain. Check the spelling.',
    NOT_SHOPIFY: 'This domain isn’t served by Shopify’s storefront servers. Enter your store’s primary domain or use the guided test.',
    NOT_SHOPIFY_STORE: 'We couldn’t confirm a Shopify storefront at this address.',
    REDIRECT_OTHER_HOST: 'This address redirects to another domain. Enter the store’s primary domain.',
    STORE_PASSWORD_PROTECTED: 'This store is password protected, so it can’t be checked publicly. Use the guided test below while you’re logged in.',
    RATE_LIMITED: 'You’ve reached the check limit for your network (5 per 10 minutes, 20 per day). Try again later or use the guided test below.',
    SHOP_RATE_LIMITED: 'This store was checked recently. Try again in a few minutes.',
    CAPACITY_REACHED: 'The free checker has reached its limit. Use the guided test below or try again later.',
    BUSY: 'The checker is busy. Try again in a moment.',
    ORIGIN_NOT_ALLOWED: 'The store check only runs on mmcapitals.com.',
    TIMEOUT: 'The check took too long. Try again in a minute or use the guided test below.',
    NETWORK: 'We couldn’t reach the checker. Check your connection and try again.',
    INTERNAL: 'Something went wrong on our side. Try again later or use the guided test below.'
  };

  // Static UTM tags, one per outcome. No store or user data in links.
  var OUTCOMES = {
    fail: {
      title: 'One or more checks need a closer look',
      lead: 'Confirm the finding with an in-stock product in a private window. This check can’t tell whether a shopper could complete an order.',
      cta: 'Set up weekly email alerts for free ↗',
      utm: 'preflight-problem'
    },
    unknown: {
      title: 'Some steps couldn’t be verified',
      lead: 'This quick test couldn’t verify every step. Try the guided test or run a browser check with BuyPath.',
      cta: 'Test add to cart in a real browser, free ↗',
      utm: 'preflight-unverified'
    },
    pass: {
      title: 'All three routes responded',
      lead: 'The product page, empty cart and checkout route responded. To test the actual buttons, run a browser check with BuyPath.',
      cta: 'Monitor it weekly for free ↗',
      utm: 'preflight-pass'
    }
  };

  var NEXT = {
    product: {
      fail: ['Open the product in a private window. Check stock, the Online Store sales channel and recent theme edits.', 'add-to-cart-not-working/', 'Add to Cart troubleshooting'],
      unknown: ['Click Add to Cart yourself in the guided test below. Script-driven buttons and bot protection can’t be checked publicly.', '#test', 'Start the guided test']
    },
    cart: {
      fail: ['Try a theme preview without recent cart drawer, upsell or bundle changes. Compare it with the live cart.', 'add-to-cart-not-working/', 'Cart troubleshooting'],
      unknown: ['Add an item in a private window and open the cart page to confirm it.', '#test', 'Start the guided test']
    },
    checkout: {
      fail: ['Open checkout in a clean browser and review checkout, market and shipping settings.', 'checkout-not-working/', 'Checkout troubleshooting'],
      unknown: ['Open checkout with an item in the cart and stop before payment.', '#test', 'Start the guided test']
    }
  };

  var form = document.getElementById('pf-form');
  if (!form || typeof fetch !== 'function' || typeof URL !== 'function') return;
  var input = document.getElementById('pf-url');
  var auth = document.getElementById('pf-auth');
  var submit = document.getElementById('pf-submit');
  var errorBox = document.getElementById('pf-error');
  var status = document.getElementById('pf-status');
  var result = document.getElementById('pf-result');
  var busy = false;
  var generation = 0;

  function el(tag, cls, text) {
    var node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text) node.textContent = text;
    return node;
  }

  function showError(message, field) {
    errorBox.textContent = message;
    errorBox.hidden = false;
    input.setAttribute('aria-invalid', field === input ? 'true' : 'false');
    if (field) field.focus();
  }

  function clearError() {
    errorBox.textContent = '';
    errorBox.hidden = true;
    input.removeAttribute('aria-invalid');
  }

  var LOCALE = '(?:/[a-z]{2}(?:-[a-z]{2,4})?)?';
  var HANDLE = '[a-z0-9][a-z0-9_-]{0,199}';
  var HOME_RE = new RegExp('^(' + LOCALE + ')/?$', 'i');
  var PRODUCT_RE = new RegExp('^(' + LOCALE + ')(?:/collections/[a-z0-9_-]{1,200})?/products/(' + HANDLE + ')/?$', 'i');
  var HOST_RE = /^(?=.{4,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z](?:[a-z0-9-]{0,61}[a-z0-9])?$/;

  // Returns {url, trimmed} or {error}. Only https://host/path is ever sent.
  function normalize(raw) {
    var text = String(raw || '').trim();
    if (!text) return { error: 'Enter your store URL.' };
    if (!/^[a-z][a-z0-9+.-]*:\/\//i.test(text)) text = 'https://' + text;
    var url;
    try { url = new URL(text); } catch (e) { return { error: ERRORS.INVALID_URL }; }
    if (url.protocol !== 'https:' && url.protocol !== 'http:') return { error: ERRORS.INVALID_URL };
    if (url.username || url.password) return { error: 'Remove the username and password from the address. The check never needs credentials.' };
    if (url.port && url.port !== '443') return { error: ERRORS.INVALID_URL };
    var host = url.hostname.toLowerCase().replace(/\.$/, '');
    if (!HOST_RE.test(host) || /^[0-9.]+$/.test(host)) return { error: ERRORS.INVALID_URL };
    var path;
    var m = HOME_RE.exec(url.pathname);
    if (m) path = m[1].toLowerCase() + '/';
    else if ((m = PRODUCT_RE.exec(url.pathname))) path = m[1].toLowerCase() + '/products/' + m[2].toLowerCase();
    else return { error: ERRORS.UNSUPPORTED_PATH };
    return { url: 'https://' + host + path, trimmed: Boolean(url.search || url.hash) };
  }

  function valid(data) {
    if (!data || typeof data !== 'object') return false;
    return STEPS.every(function (s) {
      var item = data[s[0]];
      return item && Object.prototype.hasOwnProperty.call(STATES, item.state) && typeof item.detail === 'string';
    });
  }

  function overall(data) {
    var states = STEPS.map(function (s) { return data[s[0]].state; });
    if (states.indexOf('fail') !== -1) return 'fail';
    if (states.indexOf('unknown') !== -1) return 'unknown';
    return 'pass';
  }

  function link(href, text, cls) {
    var a = el('a', cls, text);
    a.href = href;
    return a;
  }

  function finish(heading) {
    result.hidden = false;
    heading.setAttribute('tabindex', '-1');
    heading.focus();
  }

  function again() {
    var b = el('button', 'link', 'Check another URL');
    b.type = 'button';
    b.addEventListener('click', function () {
      result.hidden = true;
      result.textContent = '';
      status.textContent = '';
      input.focus();
      input.select();
    });
    return b;
  }

  function renderReport(data, checked, trimmed) {
    var key = overall(data);
    var outcome = OUTCOMES[key];
    result.textContent = '';
    result.className = 'pf-result pf-' + key;

    var heading = el('h3', null, outcome.title);
    result.appendChild(heading);
    var meta = el('p', 'note', 'Checked ' + checked + (trimmed ? ' (query and # part removed)' : ''));
    result.appendChild(meta);
    result.appendChild(el('p', null, outcome.lead));

    var list = el('ul', 'pf-steps');
    STEPS.forEach(function (s) {
      var item = data[s[0]];
      var li = el('li', 'pf-' + item.state);
      var head = el('span', 'pf-head');
      head.appendChild(el('strong', null, s[1]));
      head.appendChild(el('span', 'badge', STATES[item.state]));
      li.appendChild(head);
      li.appendChild(el('span', 'pf-detail', item.detail.slice(0, 300)));
      list.appendChild(li);
    });
    result.appendChild(list);

    var todo = [];
    STEPS.forEach(function (s) {
      var tip = NEXT[s[0]][data[s[0]].state];
      if (tip && !(tip[1] === '#test' && todo.some(function (t) { return t[1] === '#test'; }))) todo.push(tip);
    });
    if (key === 'pass') todo.push(['Add an item and open checkout yourself once, then repeat after each theme or app update. Payments are not tested here.', '#test', 'Start the guided test']);
    if (todo.length) {
      result.appendChild(el('h4', null, 'Next steps'));
      var ol = el('ol', 'pf-next');
      todo.forEach(function (t) {
        var li = el('li', null, t[0] + ' ');
        li.appendChild(link(t[1], t[2] + ' →'));
        ol.appendChild(li);
      });
      result.appendChild(ol);
    }

    var cta = el('div', 'pf-cta');
    cta.appendChild(link(APP + outcome.utm, outcome.cta, 'button'));
    cta.appendChild(again());
    result.appendChild(cta);
    result.appendChild(el('p', 'note', 'Free plan · Real browser · Adds to cart and opens checkout on mobile and desktop · Stops before payment'));

    status.textContent = outcome.title + '. ' + STEPS.map(function (s) { return s[1] + ': ' + STATES[data[s[0]].state]; }).join(', ') + '.';
    finish(heading);
  }

  function count(event, result) {
    try { if (window.BuyPathEvents) window.BuyPathEvents.track(event, result); } catch (e) { /* ignore */ }
  }

  function checkFields(body) {
    try {
      var f = window.BuyPathEvents ? window.BuyPathEvents.checkFields() : {};
      for (var k in f) if (Object.prototype.hasOwnProperty.call(f, k)) body[k] = f[k];
    } catch (e) { /* ignore */ }
    return body;
  }

  function renderFailure(code) {
    if (code === 'TIMEOUT' || code === 'NETWORK') count('check_completed', 'tech_error');
    var message = ERRORS[code] || ERRORS.INTERNAL;
    if (code === 'INVALID_URL' || code === 'UNSUPPORTED_PATH' || code === 'DNS_FAILED' || code === 'REDIRECT_OTHER_HOST' || code === 'NOT_SHOPIFY' || code === 'NOT_SHOPIFY_STORE') {
      result.hidden = true;
      result.textContent = '';
      status.textContent = '';
      showError(message, input);
      return;
    }
    result.textContent = '';
    result.className = 'pf-result pf-error';
    var heading = el('h3', null, 'The check didn’t run');
    result.appendChild(heading);
    result.appendChild(el('p', null, message));
    var actions = el('div', 'pf-cta');
    actions.appendChild(link('#test', 'Use the guided test →', 'button secondary'));
    actions.appendChild(again());
    result.appendChild(actions);
    status.textContent = 'The check didn’t run. ' + message;
    finish(heading);
  }

  function setBusy(on, checked) {
    busy = on;
    submit.disabled = on;
    input.readOnly = on;
    auth.disabled = on;
    form.setAttribute('aria-busy', on ? 'true' : 'false');
    submit.textContent = on ? 'Checking…' : 'Check my store';
    submit.classList.toggle('loading', on);
    if (on) status.textContent = 'Checking ' + checked + '. This takes up to 30 seconds.';
  }

  form.addEventListener('submit', function (event) {
    event.preventDefault();
    if (busy) return;
    clearError();
    var target = normalize(input.value);
    if (target.error) { showError(target.error, input); return; }
    if (!auth.checked) { showError('Confirm that you own this store or are authorized to test it.', auth); return; }
    input.value = target.url;

    result.hidden = true;
    result.textContent = '';
    setBusy(true, target.url);

    var token = ++generation;
    var controller = typeof AbortController === 'function' ? new AbortController() : null;
    var timedOut = false;
    var timer = setTimeout(function () {
      timedOut = true;
      if (controller) controller.abort();
      else { generation++; renderFailure('TIMEOUT'); setBusy(false); }
    }, TIMEOUT_MS);

    fetch(ENDPOINT, {
      method: 'POST',
      mode: 'cors',
      credentials: 'omit',
      cache: 'no-store',
      referrerPolicy: 'no-referrer',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(checkFields({ url: target.url })),
      signal: controller ? controller.signal : undefined
    }).then(function (res) {
      return res.json().then(
        function (body) { return { ok: res.ok, body: body }; },
        function () { return { ok: false, body: null }; }
      );
    }).then(function (r) {
      if (token !== generation) return;
      if (r.ok && valid(r.body)) renderReport(r.body, target.url, target.trimmed);
      else {
        var code = r.body && r.body.error && typeof r.body.error.code === 'string' ? r.body.error.code : 'INTERNAL';
        renderFailure(code);
      }
    }, function (err) {
      if (token !== generation) return;
      renderFailure(timedOut || (err && err.name === 'AbortError') ? 'TIMEOUT' : 'NETWORK');
    }).then(function () {
      clearTimeout(timer);
      if (token === generation) setBusy(false);
    });
  });

  input.addEventListener('input', function () { if (!errorBox.hidden) clearError(); });
  auth.addEventListener('change', function () { if (!errorBox.hidden && auth.checked) clearError(); });
})();
