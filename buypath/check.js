'use strict';
const steps = document.querySelector('#steps');
function bpCount(event, result) {
  try { if (window.BuyPathEvents) window.BuyPathEvents.track(event, result); } catch { /* ignore */ }
}
const questions = [
  ['Start with a product', 'Open your storefront in another tab. Pick an in-stock product and select a variant. Does the page show the right price and an enabled Add to Cart button?', 'Check whether the variant is available on the Online Store channel and in your market.', 'add-to-cart-not-working'],
  ['Check the cart', 'Click Add to Cart once. Open the cart. Is the correct variant there with the expected quantity and price?', 'Try the full cart page and compare it with the cart drawer. Check theme and app changes.', 'add-to-cart-not-working'],
  ['Open checkout', 'Use the standard checkout button. Does checkout open with the right items and subtotal? Stop here before entering personal details or paying.', 'Check the checkout button in a clean browser and review market and shipping settings.', 'checkout-not-working']
];
function render(i, failed = false) {
  const done = i === questions.length;
  const [title, prompt, tip, guide] = questions[i] || [];
  const result = done || failed;
  steps.innerHTML = '<div class="progress">' + questions.map((_, n) =>
    '<i class="' + (n < i ? 'passed' : n === i ? 'current' : '') + '"></i>').join('') + '</div>' +
    '<h2 tabindex="-1">' + (done ? 'You reached checkout' : failed ? 'Review step ' + (i+1) : title) + '</h2>' +
    '<p>' + (done ? 'You confirmed all three steps for this product. Repeat on another device. This test doesn’t verify payments or tracking.' : failed ? tip : prompt) + '</p>' +
    (failed ? '<p><a href="' + guide + '/">Open troubleshooting guide →</a></p>' : '') +
    (result ? '<a class="button" href="https://apps.shopify.com/buypath?utm_source=mmcapitals&amp;utm_medium=website&amp;utm_campaign=buypath&amp;utm_content=' + (done ? 'completed' : 'step'+(i+1)) + '">Monitor this path for free ↗</a> <button class="link" id="reset">Start over</button>' :
    '<div class="choices"><button id="yes">Yes, continue →</button><button id="no">No, help me</button></div><p class="note">Step ' + (i+1) + ' of 3 · Manual check · No payment</p>');
  function move(n, issue) {
    render(n, issue);
    steps.querySelector('h2').focus();
  }
  if (result) document.querySelector('#reset').onclick = () => move(0);
  else {
    document.querySelector('#yes').onclick = () => { if (i === 0) bpCount('guided_test', 'started'); if (i + 1 === questions.length) bpCount('guided_test', 'completed'); move(i+1); };
    document.querySelector('#no').onclick = () => { if (i === 0) bpCount('guided_test', 'started'); bpCount('guided_test', 'problem_step' + (i+1)); move(i, true); };
  }
}
render(0);
const file = document.querySelector('#har');
const results = document.querySelector('#results');
let generation = 0;
function report(input, sample) {
  const output = globalThis.analyzeBuyPath(input);
  results.textContent = sample ? 'Example only · Synthetic recording' : 'Your recording · Network evidence only';
  for (const [key,label] of [['cart','Cart'],['checkout','Checkout'],['pixels','Pixels']]) {
    const row = document.createElement('p');
    const item = output[key];
    row.textContent = label + ' · ' + ({pass:'Observed',fail:'Check issue',unknown:'Inconclusive'})[item.state] + ' — ' + item.detail;
    results.append(row);
  }
  const link = document.createElement('a');
  link.href = 'https://apps.shopify.com/buypath?utm_source=mmcapitals&utm_medium=website&utm_campaign=buypath&utm_content=' + (sample ? 'example' : 'recording');
  link.textContent = 'Get regular cart and checkout checks ↗';
  results.append(link);
  bpCount('har_analyzed', sample ? 'sample' : 'own');
}
file.onchange = async () => {
  const token = ++generation;
  const entry = file.files[0];
  results.textContent = '';
  if (!entry) return;
  file.value = '';
  if (entry.size > 15*1024*1024) { results.textContent = 'File too large. Record just the checkout steps.'; return; }
  try {
    const raw = await entry.text();
    if (token !== generation) return;
    const har = JSON.parse(raw);
    if (!Array.isArray(har?.log?.entries) || !har.log.entries.length) throw Error();
    report(har, false);
  } catch { if (token === generation) { results.textContent = 'Could not read this recording. Select a valid HAR with network requests.'; bpCount('har_analyzed', 'parse_error'); } }
};
document.querySelector('#sample').onclick = () => {
  generation++;
  file.value = '';
  report({log:{entries:[['GET','https://shop.example/products/bag',200,'document'],['POST','https://shop.example/cart/add.js',200,'fetch'],['GET','https://shop.example/checkouts/cn/demo',503,'document']].map(([method,url,status,type])=>({request:{method,url},response:{status,content:{mimeType:type==='document'?'text/html':'application/json'}},_resourceType:type}))}},true);
};
