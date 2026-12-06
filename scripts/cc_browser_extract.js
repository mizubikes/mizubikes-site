// Competitive Cyclist sale-page extractor. Run in a browser tab that is on
// https://www.competitivecyclist.com/ (any page, robots.txt works), via the
// browser's JavaScript tool. Their site blocks automated (non-browser)
// requests, which is why this runs in a real browser.
//
// Step 1: paste this whole file and run it. It reads every page of the sale
//         collections below and returns a summary plus the brand list.
// Step 2: run `python3 scripts/cc_snapshot.py brands "<brand1>" "<brand2>" ...`
//         (or pipe the brand JSON) to get the brands the site covers, then run
//         in the browser:   ccKeep(["Brand A", "Brand B", ...])
// Step 3: for i = 0 .. chunks-1 run  ccShow(i)  then read the page text. Each
//         chunk is padded to ~50k characters so the text tool saves it to a
//         file. Pass those files to `python3 scripts/cc_snapshot.py build`.

window.CC_COLLECTIONS = [
  ['/rc/bikes-on-sale', 'Bikes'],
  ['/rc/wheels-tires-tubes-on-sale', ''],
  ['/rc/bike-components-on-sale', ''],
  ['/rc/tools-bike-maintenance-on-sale', ''],
  ['/rc/cycling-shoes-on-sale', 'Shoes'],
  ['/rc/bike-helmets-on-sale', 'Helmets'],
];

window.ccGrab = async function (path, type) {
  let page = 1, pages = 1, rows = [];
  while (page <= pages && page <= 70) {
    const h = await (await fetch(path + (page > 1 ? '?page=' + page : ''))).text();
    const m = h.match(/<script id="__NEXT_DATA__"[^>]*>([\s\S]*?)<\/script>/);
    if (!m) break;
    const pp = JSON.parse(m[1]).props.pageProps;
    pages = pp.totalPages || 1;
    const c = (((pp.plpData || {}).data || {}).collection || {});
    for (const e of (c.edges || [])) {
      const n = e.node, a = n.aggregates || {}, col = (n.colors || [])[0] || {};
      rows.push([n.id, (n.brand || {}).name || '', n.name, n.url, a.minSalePrice, a.minListPrice,
                 a.maxListPrice, (col.pliImage || col.tileImage || ''), n.stockStatus, type]);
    }
    page++;
    await new Promise(r => setTimeout(r, 600));
  }
  return rows;
};

window.ccKeep = function (brands) {
  // Keep site brands, then the markdowns worth showing: 20%+ off, 10%+ for
  // brands that rarely discount or popular current groupsets, 12%+ when the
  // saving is $400 or more. deal_finder.py applies its own rules after this.
  const ok = new Set(brands);
  const rare = new Set(['ENVE', 'Chris King', 'Industry Nine', 'Silca', 'Zipp', 'Roval', 'Cane Creek', 'Reserve', 'Wolf Tooth Components']);
  const popular = /Transmission|T-Type|XPLR|Red AXS|Force AXS|R92|R81|GRX|Dura-Ace|Ultegra|XTR|Eagle 90|Eagle 70/;
  const slug = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
  const kept = window.__ccRows.filter(r => {
    if (!ok.has(r[1])) return false;
    const s = +r[4], l = +r[5], pct = 1 - s / l;
    return pct >= 0.2 || (rare.has(r[1]) && pct >= 0.1) || (pct >= 0.12 && l - s >= 400) || (popular.test(r[2]) && pct >= 0.1);
  });
  // compact rows: url "" = slug(brand name), "#" = slug + "-" + id; image = color code when standard
  window.__ccBrands = [...new Set(kept.map(r => r[1]))];
  const compact = kept.map(r => {
    const a = '/' + slug(r[1] + ' ' + r[2]);
    let u = r[3];
    if (u === a) u = ''; else if (u === a + '-' + r[0].toLowerCase()) u = '#';
    const im = (r[7] || '').match(/^\/images\/items\/large\/([A-Z0-9]+)\/([A-Z0-9]+)\/([A-Z0-9]+)\.jpg$/);
    const img = im && im[2] === r[0] && im[1] === r[0].slice(0, 3) ? im[3] : (r[7] || '');
    return [r[0], window.__ccBrands.indexOf(r[1]), r[2], u, r[4], r[5], r[6] === r[5] ? '' : r[6], img,
            r[9] === 'Bikes' ? 1 : r[9] === 'Shoes' ? 2 : r[9] === 'Helmets' ? 3 : 0];
  });
  window.__ccChunks = [];
  let cur = [], len = 0;
  for (const r of compact) {
    const s = JSON.stringify(r).length + 1;
    if (len + s > 40000) { window.__ccChunks.push(cur); cur = []; len = 0; }
    cur.push(r); len += s;
  }
  if (cur.length) window.__ccChunks.push(cur);
  return JSON.stringify({ kept: compact.length, chunks: window.__ccChunks.length });
};

window.ccShow = function (i) {
  document.body.innerHTML = '';
  const pre = document.createElement('pre');
  const body = JSON.stringify({ i, brands: window.__ccBrands, rows: window.__ccChunks[i] });
  pre.textContent = 'CCSNAP' + body + 'CCEND' + 'z'.repeat(Math.max(0, 49850 - body.length));
  document.body.appendChild(pre);
  return pre.textContent.length;
};

(async () => {
  const seen = new Set(), counts = {};
  window.__ccRows = [];
  for (const [p, t] of window.CC_COLLECTIONS) {
    const rows = await window.ccGrab(p, t);
    counts[p] = rows.length;
    for (const r of rows) {
      if (seen.has(r[0])) continue;
      const sale = +r[4], lo = +r[5];
      if (!(sale > 0 && lo > 0 && sale <= lo * 0.9) || r[8] === 'OUT_OF_STOCK') continue;
      seen.add(r[0]);
      window.__ccRows.push(r);
    }
  }
  return JSON.stringify({ counts, onSale: window.__ccRows.length,
                          brands: [...new Set(window.__ccRows.map(r => r[1]))].sort() });
})();
