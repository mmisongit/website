/*
 * BuyPath HAR diagnostic engine (browser-only, no network, no dependencies).
 *
 * globalThis.analyzeBuyPath(harObject) -> {
 *   cart:     { state, detail },
 *   checkout: { state, detail },
 *   pixels:   { state, detail },
 *   count:    number            // HAR entries that could be read
 * }
 * state is "pass" | "fail" | "unknown". Missing evidence is "unknown", never "fail".
 * Details are fixed English phrases plus sanitized event names: no URLs, query
 * strings, bodies, headers, cookies or other user data ever leave this function.
 */
(function (root) {
  "use strict";

  var MAX_ENTRIES = 50000;
  var MAX_URL = 8192;
  var MAX_BODY_SCAN = 65536;
  var MAX_EVENTS_SHOWN = 4;

  function str(v) { return typeof v === "string" ? v : ""; }
  function obj(v) { return v !== null && typeof v === "object" ? v : null; }
  function arr(v) { return Array.isArray(v) ? v : []; }

  function status(entry) {
    var res = obj(entry.response);
    var s = res ? res.status : 0;
    return typeof s === "number" && isFinite(s) ? s : 0;
  }
  function ok(s) { return s >= 200 && s < 400; }
  function bad(s) { return s >= 400 && s < 600; }

  // Strict URL parsing: http(s) only; userinfo tricks resolve to the real host.
  function parseUrl(raw) {
    raw = str(raw);
    if (!raw || raw.length > MAX_URL || typeof URL !== "function") return null;
    try {
      var u = new URL(raw);
      if (u.protocol !== "https:" && u.protocol !== "http:") return null;
      var host = u.hostname.toLowerCase().replace(/\.$/, "");
      if (!host) return null;
      return { host: host, path: u.pathname, params: u.searchParams };
    } catch (e) { return null; }
  }

  // Exact host or a true subdomain of it: "facebook.com.evil.io" and
  // "evilfacebook.com" do not match "facebook.com".
  function hostIs(host, domain) {
    return host === domain || host.slice(-(domain.length + 1)) === "." + domain;
  }

  function header(list, name) {
    list = arr(list);
    for (var i = 0; i < list.length; i++) {
      var h = obj(list[i]);
      if (h && str(h.name).toLowerCase() === name) return str(h.value);
    }
    return "";
  }

  function isDocument(entry) {
    var rt = str(entry._resourceType).toLowerCase();
    if (rt) return rt === "document";
    var res = obj(entry.response) || {};
    var mime = str(obj(res.content) ? res.content.mimeType : "") || header(res.headers, "content-type");
    return /^text\/html/i.test(mime);
  }

  function shopifySignal(entry, u) {
    if (hostIs(u.host, "myshopify.com")) return true;
    var res = obj(entry.response);
    if (!res) return false;
    var h = res.headers;
    return !!(header(h, "x-shopid") || header(h, "x-sorting-hat-shopid") ||
      header(h, "x-shopify-stage") || /shopify/i.test(header(h, "powered-by")));
  }

  function bodyText(entry) {
    var req = obj(entry.request);
    var pd = req && obj(req.postData);
    var t = pd ? str(pd.text) : "";
    return t.length > MAX_BODY_SCAN ? t.slice(0, MAX_BODY_SCAN) : t;
  }
  function responseText(entry) {
    var res = obj(entry.response);
    var c = res && obj(res.content);
    var t = c ? str(c.text) : "";
    if (!t || (c && str(c.encoding) === "base64")) return "";
    return t.length > MAX_BODY_SCAN ? t.slice(0, MAX_BODY_SCAN) : t;
  }

  // Only short identifier-like event names survive; anything else is dropped.
  function cleanEvent(name) {
    name = str(name).trim();
    return /^[A-Za-z][A-Za-z0-9_ ]{0,39}$/.test(name) ? name : "";
  }

  var LOCALE = "(?:/[a-z]{2}(?:-[a-z0-9]{2,4})?)?";
  var CART_ADD = new RegExp("^" + LOCALE + "/cart/add(?:\\.js|\\.json)?/?$", "i");
  var CART_GQL = /^\/api\/(?:unstable|\d{4}-\d{2})\/graphql(?:\.json)?$/i;
  var CHECKOUT = new RegExp("^(?:" + LOCALE + "/checkouts/|/\\d+/checkouts/)", "i");
  var CHECKOUT_REDIRECT = new RegExp("^" + LOCALE + "/checkout/?$", "i");

  function pixelEvents(u, entry) {
    var host = u.host, path = u.path, out = [], m, re;
    if ((host === "facebook.com" || host === "www.facebook.com") && /^\/tr\/?$/.test(path)) {
      out.push(cleanEvent(u.params.get("ev")) || "event");
      if (!u.params.get("ev")) {
        m = /(?:^|&)ev=([^&]{1,64})/.exec(bodyText(entry));
        if (m) { try { out[0] = cleanEvent(decodeURIComponent(m[1])) || "event"; } catch (e) {} }
      }
      return { vendor: "Meta", events: out };
    }
    if ((hostIs(host, "google-analytics.com") || host === "analytics.google.com") &&
        /^\/(?:[a-z]\/)?g\/collect$/.test(path)) {
      if (u.params.get("en")) out.push(cleanEvent(u.params.get("en")) || "event");
      re = /(?:^|[&\r\n])en=([^&\r\n]{1,64})/g;
      var body = bodyText(entry), guard = 0;
      while ((m = re.exec(body)) && guard++ < 50) {
        try { out.push(cleanEvent(decodeURIComponent(m[1].replace(/\+/g, " "))) || "event"); } catch (e) {}
      }
      if (!out.length) out.push("event");
      return { vendor: "GA4", events: out };
    }
    if ((hostIs(host, "analytics.tiktok.com") || hostIs(host, "analytics-ipv6.tiktok.com")) &&
        /^\/api\/v2\/pixel(?:\/[a-z_]+)?\/?$/i.test(path)) {
      m = /"event"\s*:\s*"([^"]{1,64})"/.exec(bodyText(entry));
      out.push((m && cleanEvent(m[1])) || "event");
      return { vendor: "TikTok", events: out };
    }
    return null;
  }

  function result(state, detail) { return { state: state, detail: detail }; }

  function unknownAll(detail, count) {
    return {
      cart: result("unknown", detail),
      checkout: result("unknown", detail),
      pixels: result("unknown", detail),
      count: count
    };
  }

  function analyze(har) {
    if (typeof har === "string") {
      try { har = JSON.parse(har); } catch (e) { return unknownAll("File is not valid HAR JSON.", 0); }
    }
    var log = obj(har) && obj(har.log);
    var entries = log && Array.isArray(log.entries) ? log.entries : null;
    if (!entries) return unknownAll("No HAR entries found.", 0);

    var rows = [], shopHosts = Object.create(null), primaryHost = "";
    var n = Math.min(entries.length, MAX_ENTRIES);
    for (var i = 0; i < n; i++) {
      try {
        var e = obj(entries[i]);
        var req = e && obj(e.request);
        if (!req) continue;
        var u = parseUrl(req.url);
        if (!u) continue;
        var row = { e: e, u: u, method: str(req.method).toUpperCase(), status: status(e), doc: isDocument(e) };
        rows.push(row);
        if (shopifySignal(e, u)) { shopHosts[u.host] = true; }
        if (!primaryHost && row.doc && row.method === "GET") primaryHost = u.host;
      } catch (err) { /* skip unreadable entry */ }
    }
    if (!rows.length) return unknownAll("No readable requests in HAR.", 0);
    if (primaryHost) shopHosts[primaryHost] = true;
    function isShop(host) { return shopHosts[host] === true; }

    var cartOk = 0, cartBad = 0, cartOther = 0, lastBad = 0;
    var coOk = 0, coBad = 0, coSeen = 0, coQueue = 0, lastCoBad = 0;
    var px = { Meta: { ok: 0, bad: 0, other: 0, ev: [] },
               GA4: { ok: 0, bad: 0, other: 0, ev: [] },
               TikTok: { ok: 0, bad: 0, other: 0, ev: [] } };

    for (var r = 0; r < rows.length; r++) {
      try {
        var x = rows[r], s = x.status;

        if (x.method === "POST" && isShop(x.u.host)) {
          var isCart = CART_ADD.test(x.u.path);
          var gqlFail = false;
          if (!isCart && CART_GQL.test(x.u.path) && /\b(cartLinesAdd|cartCreate)\b/.test(bodyText(x.e))) {
            isCart = true;
            if (ok(s)) {
              var payload;
              try { payload = JSON.parse(responseText(x.e)); }
              catch (_) { cartOther++; continue; }
              var data = payload && payload.data;
              var change = data && (data.cartLinesAdd || data.cartCreate);
              gqlFail = !!(payload && arr(payload.errors).length) ||
                !!(change && arr(change.userErrors).length);
              if (!change && !gqlFail) { cartOther++; continue; }
            }
          }
          if (isCart) {
            if (ok(s) && !gqlFail) cartOk++;
            else if (bad(s) || (ok(s) && gqlFail)) { cartBad++; lastBad = gqlFail && ok(s) ? 0 : s; }
            else cartOther++;
          }
        }

        if (x.doc && x.method === "GET" &&
            (isShop(x.u.host) || hostIs(x.u.host, "myshopify.com") || x.u.host === "checkout.shopify.com")) {
          if (/^\/throttle\/queue\/?$/i.test(x.u.path)) coQueue++;
          else if (CHECKOUT.test(x.u.path)) {
            coSeen++;
            if (s >= 200 && s < 300) coOk++;
            else if (bad(s)) { coBad++; lastCoBad = s; }
          } else if (CHECKOUT_REDIRECT.test(x.u.path)) {
            coSeen++;
            if (bad(s)) { coBad++; lastCoBad = s; }
          }
        }

        var p = pixelEvents(x.u, x.e);
        if (p) {
          var v = px[p.vendor];
          if (ok(s)) {
            v.ok++;
            for (var k = 0; k < p.events.length; k++) {
              if (p.events[k] !== "event" && v.ev.indexOf(p.events[k]) < 0) v.ev.push(p.events[k]);
            }
          } else if (bad(s)) v.bad++;
          else v.other++;
        }
      } catch (err) { /* skip unreadable entry */ }
    }

    var cart;
    if (cartOk) cart = result("pass", cartBad
      ? "Add to cart succeeded (" + cartOk + "x); " + cartBad + " attempt(s) rejected."
      : "Add to cart request succeeded (" + cartOk + "x).");
    else if (cartBad) cart = result("fail", lastBad
      ? "Add to cart rejected (HTTP " + lastBad + ")."
      : "Add to cart returned cart errors.");
    else if (cartOther) cart = result("unknown", "Add to cart request had no response.");
    else cart = result("unknown", "No add-to-cart request in this recording.");

    var checkout;
    if (coOk) checkout = result("pass", "Checkout page loaded. Payment not checked.");
    else if (coBad) checkout = result("fail", "Checkout page failed (HTTP " + lastCoBad + ").");
    else if (coQueue) checkout = result("unknown", "Checkout queue page seen; checkout not reached.");
    else if (coSeen) checkout = result("unknown", "Checkout redirect seen; page load not recorded.");
    else checkout = result("unknown", "No checkout page in this recording.");

    var okParts = [], badParts = [], seen = 0, anyOk = 0, anyBad = 0;
    ["Meta", "GA4", "TikTok"].forEach(function (name) {
      var v = px[name];
      if (v.ok + v.bad + v.other) seen++;
      if (v.ok) {
        anyOk++;
        var shown = v.ev.slice(0, MAX_EVENTS_SHOWN);
        var more = v.ev.length - shown.length;
        okParts.push(name + (shown.length ? ": " + shown.join(", ") + (more > 0 ? " +" + more : "") : " events sent"));
      } else if (v.bad) { anyBad++; badParts.push(name + " rejected"); }
    });
    var pixels;
    if (anyOk) pixels = result("pass", okParts.concat(badParts).join(" · ") + ".");
    else if (anyBad) pixels = result("fail", badParts.join(" · ") + ".");
    else if (seen) pixels = result("unknown", "Pixel requests had no response (possibly blocked).");
    else pixels = result("unknown", "No Meta, GA4 or TikTok events in this recording.");

    return { cart: cart, checkout: checkout, pixels: pixels, count: rows.length };
  }

  function analyzeBuyPath(har) {
    try { return analyze(har); }
    catch (e) { return unknownAll("HAR could not be analyzed.", 0); }
  }

  root.analyzeBuyPath = analyzeBuyPath;
})(typeof globalThis !== "undefined" ? globalThis : this);
