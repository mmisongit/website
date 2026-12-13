// Tests for buypath/events.js: node --test buypath/events.test.cjs
// Enum checks read the checker service's src/events.js. Set BUYPATH_PREFLIGHT_DIR to the
// buypath-preflight checkout; without it, ../../buypath-preflight next to this repo is tried.
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const { pathToFileURL } = require("node:url");

const SRC = fs.readFileSync(path.join(__dirname, "events.js"), "utf8");
const SERVICE = path.join(process.env.BUYPATH_PREFLIGHT_DIR || path.resolve(__dirname, "../../buypath-preflight"), "src/events.js");
const ENDPOINT = "https://buypath-preflight.fly.dev/e";

// Runs events.js once, like a page load, in a fresh fake browser.
function load({ href = "https://mmcapitals.com/buypath/", referrer = "", nav = {}, win = {}, fetchImpl } = {}) {
  const u = new URL(href);
  const calls = [];
  const listeners = {};
  const ctx = {
    URL, URLSearchParams,
    location: { href: u.href, protocol: u.protocol, hostname: u.hostname, pathname: u.pathname, search: u.search },
    navigator: nav,
    document: { referrer, addEventListener: (type, fn) => { (listeners[type] = listeners[type] || []).push(fn); } },
    fetch: fetchImpl || ((url, opts) => { calls.push({ url, opts }); return Promise.resolve({ status: 204 }); }),
    ...win,
  };
  ctx.window = ctx;
  vm.createContext(ctx);
  vm.runInContext(SRC, ctx);
  const bodies = () => calls.map((c) => JSON.parse(c.opts.body));
  const click = (href, { type = "click", button = 0, data = null } = {}) => {
    let prevented = false;
    const a = { href, getAttribute: (n) => (n === "data-bp-placement" ? data : null) };
    const ev = { type, button, target: { closest: () => a }, preventDefault: () => { prevented = true; }, stopPropagation: () => { prevented = true; } };
    for (const fn of listeners[type] || []) fn(ev);
    return prevented;
  };
  return { ctx, calls, bodies, listeners, click, api: ctx.BuyPathEvents };
}

const { classify, pageFromPath, placementFor } = load().api._internal;

test("channel from referrer host", () => {
  const own = "mmcapitals.com";
  const cases = [
    ["", "direct"],
    ["https://mmcapitals.com/buypath/", "internal"],
    ["https://www.google.com/", "search"],
    ["https://www.google.co.uk/", "search"],
    ["https://www.google.de/", "search"],
    ["https://www.bing.com/", "search"],
    ["https://duckduckgo.com/", "search"],
    ["https://search.brave.com/", "search"],
    ["https://chatgpt.com/", "ai"],
    ["https://chat.openai.com/", "ai"],
    ["https://www.perplexity.ai/", "ai"],
    ["https://claude.ai/", "ai"],
    ["https://gemini.google.com/", "ai"],
    ["https://copilot.microsoft.com/", "ai"],
    ["https://www.reddit.com/", "social"],
    ["https://old.reddit.com/", "social"],
    ["https://x.com/", "social"],
    ["https://t.co/", "social"],
    ["https://www.linkedin.com/", "social"],
    ["https://l.facebook.com/", "social"],
    ["https://www.youtube.com/", "social"],
    ["https://community.shopify.com/", "community"],
    ["https://apps.shopify.com/", "shopify"],
    ["https://www.shopify.com/", "shopify"],
    ["https://admin.shopify.com/", "shopify"],
    ["https://mail.google.com/", "email"],
    ["https://example.org/", "other"],
    ["https://notgoogle.com/", "other"],
    ["https://myshopify.com.evil.example/", "other"],
    ["not a url", "other"],
  ];
  for (const [ref, want] of cases) assert.equal(classify("", ref, own), want, ref || "(empty)");
});

test("channel from utm tags wins over the referrer; other parameters are ignored", () => {
  const ref = "https://www.google.com/";
  const cases = [
    ["?utm_source=chatgpt.com", "ai"],
    ["?utm_source=google&utm_medium=cpc", "ads"],
    ["?utm_source=reddit&utm_medium=paid_social", "ads"],
    ["?utm_source=google&utm_medium=organic", "search"],
    ["?utm_medium=email&utm_source=whatever", "email"],
    ["?utm_source=newsletter", "email"],
    ["?utm_source=linkedin", "social"],
    ["?utm_medium=social&utm_source=mastodon", "social"],
    ["?utm_source=community.shopify.com", "community"],
    ["?utm_source=shopify", "shopify"],
    ["?utm_source=partner-blog", "other"],
    ["?bp_test=1", "search"],
    ["?q=x&bp_test=1&ref=chatgpt", "search"],
  ];
  for (const [search, want] of cases) assert.equal(classify(search, ref, "mmcapitals.com"), want, search);
  assert.equal(classify("?bp_test=1", "", "mmcapitals.com"), "direct");
});

test("page names", () => {
  assert.equal(pageFromPath("/buypath/"), "home");
  assert.equal(pageFromPath("/buypath/index.html"), "home");
  assert.equal(pageFromPath("/buypath/cart-not-updating/"), "cart-not-updating");
  assert.equal(pageFromPath("/buypath/products-not-showing/index.html"), "products-not-showing");
  assert.equal(pageFromPath("/buypath/privacy/"), "");
  assert.equal(pageFromPath("/buypath/unknown-guide/"), "");
  assert.equal(pageFromPath("/stayfile/"), "");
});

test("link placements", () => {
  const app = "https://apps.shopify.com/buypath?utm_source=mmcapitals&utm_campaign=buypath";
  assert.equal(placementFor(app + "&utm_medium=website&utm_content=nav"), "nav");
  assert.equal(placementFor(app + "&utm_medium=website&utm_content=preflight-unverified"), "preflight-unverified");
  assert.equal(placementFor(app + "&utm_medium=website&utm_content=step2"), "step2");
  assert.equal(placementFor(app + "&utm_medium=guide&utm_content=cart-not-updating"), "guide");
  assert.equal(placementFor(app + "&utm_medium=website&utm_content=somewhere"), "");
  assert.equal(placementFor("https://example.com/?utm_content=nav"), "");
  assert.equal(placementFor("https://example.com/", "footer"), "footer");
  assert.equal(placementFor(app, "not-a-placement"), "");
});

test("client enums match the checker service", async (t) => {
  if (!fs.existsSync(SERVICE)) { t.skip("service source not found: set BUYPATH_PREFLIGHT_DIR"); return; }
  const svc = await import(pathToFileURL(SERVICE).href);
  const { PAGES, PLACEMENTS, RESULTS } = load().api._internal;
  assert.deepEqual([...PAGES], [...svc.PAGES]);
  assert.deepEqual([...PLACEMENTS], [...svc.PLACEMENTS]);
  assert.deepEqual([...RESULTS.guided_test], [...svc.RESULTS.guided_test]);
  assert.deepEqual([...RESULTS.har_analyzed], [...svc.RESULTS.har_analyzed]);
  assert.deepEqual([...RESULTS.check_completed], ["tech_error"]);
  for (const c of ["direct", "internal", "search", "ai", "social", "community", "shopify", "email", "ads", "other"]) {
    assert.ok(svc.CHANNELS.includes(c), c);
  }

  // Every payload the client can produce is accepted by the service as a beacon.
  const s = load({ href: "https://mmcapitals.com/buypath/cart-not-updating/?bp_test=1&utm_source=chatgpt.com", referrer: "https://chatgpt.com/" });
  for (const [ev, results] of Object.entries(RESULTS)) for (const r of results) s.api.track(ev, r);
  for (const p of PLACEMENTS) s.click("https://apps.shopify.com/buypath", { data: p });
  s.click("https://apps.shopify.com/buypath?utm_medium=guide&utm_content=cart-not-updating");
  const bodies = s.bodies();
  assert.equal(bodies.length, 1 + 5 + 3 + 1 + PLACEMENTS.length + 1);
  for (const b of bodies) assert.ok(svc.normalizeBeacon(b), JSON.stringify(b));
  const f = s.api.checkFields();
  assert.equal(svc.pick(svc.PAGES, f.page), f.page);
  assert.equal(svc.pick(svc.CHANNELS, f.channel), f.channel);
});

test("one page_view per load, sent as a cookieless text/plain beacon", () => {
  const s = load({ href: "https://mmcapitals.com/buypath/checkout-not-working/", referrer: "https://www.bing.com/" });
  assert.equal(s.calls.length, 1);
  const { url, opts } = s.calls[0];
  assert.equal(url, ENDPOINT);
  assert.equal(opts.method, "POST");
  assert.equal(opts.keepalive, true);
  assert.equal(opts.credentials, "omit");
  assert.equal(opts.referrerPolicy, "no-referrer");
  assert.equal(opts.headers["content-type"], "text/plain");
  assert.deepEqual(JSON.parse(opts.body), { event: "page_view", page: "checkout-not-working", channel: "search" });
  s.api.track("guided_test", "started");
  assert.equal(s.bodies().filter((b) => b.event === "page_view").length, 1);
});

test("no URL, referrer, query or host in any payload", () => {
  const s = load({
    href: "https://mmcapitals.com/buypath/?utm_source=google&utm_medium=organic&email=jane%40doe.com&bp_test=1#secret",
    referrer: "https://www.google.com/search?q=my-store-secret",
  });
  s.api.track("har_analyzed", "own");
  s.api.track("check_completed", "tech_error");
  s.click("https://apps.shopify.com/buypath?utm_source=mmcapitals&utm_medium=website&utm_campaign=buypath&utm_content=how");
  const all = s.calls.map((c) => c.opts.body).join("\n");
  assert.equal(s.calls.length, 4);
  for (const bad of ["http", "//", "google", "secret", "jane", "mmcapitals", "apps.shopify", "utm", "?", "#", "@"]) {
    assert.ok(!all.includes(bad), bad);
  }
  for (const b of s.bodies()) {
    for (const k of Object.keys(b)) assert.ok(["event", "page", "placement", "channel", "result", "test"].includes(k), k);
  }
  assert.deepEqual(JSON.stringify(s.api.checkFields()), JSON.stringify({ page: "home", channel: "search", test: true }));
});

test("Do Not Track and Global Privacy Control send nothing", () => {
  for (const opts of [{ nav: { doNotTrack: "1" } }, { nav: { globalPrivacyControl: true } }, { win: { doNotTrack: "1" } }]) {
    const s = load({ href: "https://mmcapitals.com/buypath/?bp_test=1", ...opts });
    s.api.track("guided_test", "started");
    s.api.track("check_completed", "tech_error");
    s.click("https://apps.shopify.com/buypath?utm_content=nav");
    assert.equal(s.calls.length, 0, JSON.stringify(opts));
    assert.equal(Object.keys(s.listeners).length, 0);
    assert.equal(JSON.stringify(s.api.checkFields()), "{}");
  }
  const s = load({ nav: { doNotTrack: "0", globalPrivacyControl: false } });
  assert.equal(s.calls.length, 1);
});

test("bp_test=1 marks every event of the page load", () => {
  const s = load({ href: "https://mmcapitals.com/buypath/mobile-add-to-cart-not-working/?bp_test=1", referrer: "https://www.reddit.com/" });
  s.api.track("guided_test", "completed");
  s.click("https://apps.shopify.com/buypath?utm_medium=guide&utm_content=mobile-add-to-cart-not-working");
  const bodies = s.bodies();
  assert.equal(bodies.length, 3);
  for (const b of bodies) { assert.equal(b.test, true); assert.equal(b.channel, "social"); }
  assert.equal(bodies[2].placement, "guide");
  const plain = load({ href: "https://mmcapitals.com/buypath/?bp_test=0" });
  assert.equal("test" in plain.bodies()[0], false);
});

test("install clicks never block navigation", () => {
  const s = load();
  const app = "https://apps.shopify.com/buypath?utm_content=preflight-pass";
  assert.equal(s.click(app), false);
  assert.equal(s.click(app, { type: "auxclick", button: 1 }), false);
  assert.equal(s.click(app, { type: "auxclick", button: 2 }), false);
  assert.equal(s.click("https://help.shopify.com/en/manual"), false);
  const placements = s.bodies().filter((b) => b.event === "install_clicked").map((b) => b.placement);
  assert.deepEqual(placements, ["preflight-pass", "preflight-pass"]);

  const broken = load({ fetchImpl: () => { throw new Error("blocked"); } });
  assert.equal(broken.click(app), false);
  assert.doesNotThrow(() => broken.api.track("guided_test", "started"));
});

test("invalid events and failures are swallowed", async () => {
  const s = load();
  s.api.track("guided_test", "nope");
  s.api.track("page_view", "");
  s.api.track("install_clicked", "nav");
  s.api.track("check_completed", "pass");
  assert.equal(s.calls.length, 1);

  let rejected = 0;
  const onUnhandled = () => { rejected++; };
  process.on("unhandledRejection", onUnhandled);
  const r = load({ fetchImpl: () => Promise.reject(new TypeError("Failed to fetch")) });
  r.api.track("har_analyzed", "sample");
  await new Promise((res) => setTimeout(res, 20));
  process.off("unhandledRejection", onUnhandled);
  assert.equal(rejected, 0);
  assert.equal(typeof r.api.track, "function");

  assert.doesNotThrow(() => load({ fetchImpl: () => { throw new Error("CSP"); } }));
  const nofetch = load({ win: { fetch: undefined } });
  assert.equal(typeof nofetch.api.checkFields, "function");
});

test("nothing is sent outside https://mmcapitals.com or from other pages", () => {
  for (const href of ["http://127.0.0.1:8000/buypath/", "https://preview.example.com/buypath/", "https://mmcapitals.com/buypath/privacy/", "https://mmcapitals.com/"]) {
    const s = load({ href });
    s.api.track("guided_test", "started");
    s.click("https://apps.shopify.com/buypath?utm_content=nav");
    assert.equal(s.calls.length, 0, href);
  }
});

test("no storage, cookie or identifier APIs are used", () => {
  for (const word of ["cookie", "localStorage", "sessionStorage", "indexedDB", "userAgent", "screen.", "crypto", "Math.random", "Date.now"]) {
    const code = SRC.replace(/\/\*[\s\S]*?\*\//g, "").replace(/\/\/.*$/gm, "");
    assert.ok(!code.includes(word), word);
  }
});
