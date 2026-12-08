// End-to-end check of the generated wiki.html: articles, search, and the troubleshooting helper.
// Usage, from mya-study/:  python3 tools/build.py && node tools/test_wiki.js
// Needs Playwright with Chromium. Serves the folder on a local port; writes screenshots to the OS temp dir.
const { chromium, devices } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path'), os = require('os');

const ROOT = path.resolve(__dirname, '..');
const server = http.createServer((req, res) => {
  const p = path.join(ROOT, decodeURIComponent(new URL(req.url, 'http://x').pathname));
  if (!p.startsWith(ROOT) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': p.endsWith('.html') ? 'text/html; charset=utf-8' : 'application/octet-stream' });
  fs.createReadStream(p).pipe(res);
});
let failures = 0, passes = 0;
function check(cond, msg) { if (cond) passes++; else { failures++; console.log('FAIL', msg); } }

(async () => {
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const base = `http://127.0.0.1:${server.address().port}`;
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 }, reducedMotion: 'reduce' });
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  const page = await ctx.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));

  // --- Links into the wiki ---
  await page.goto(`${base}/index.html#set=23`);
  check(await page.getAttribute('#help', 'href') === 'wiki.html', 'exam page header links to wiki');
  await page.goto(`${base}/cards/psych-full-errors.html`);
  await page.click('#help');
  check(page.url().endsWith('/wiki.html'), 'flashcard page help link opens wiki');

  // --- Articles and data integrity ---
  const info = await page.evaluate(() => ({
    n: A.length, ids: A.map(a => a.id), minKw: Math.min(...A.map(a => a.kw.length)),
    badRel: A.flatMap(a => (a.rel || []).filter(r => !BY[r]).map(r => a.id + '->' + r)),
    badNode: Object.entries(N).flatMap(([k, n]) => [...(n.opts || []).map(o => o[1]), n.art && '@' + n.art, n.no].filter(Boolean)
      .filter(t => t.startsWith('@') ? !BY[t.slice(1)] : !N[t]).map(t => k + '->' + t)),
    arts: document.querySelectorAll('article.a').length, toc: document.querySelectorAll('#toc a').length,
    dupIds: A.length - new Set(A.map(a => a.id)).size, sets: SETS.length,
    setLinks: document.querySelectorAll('#sets-list td a[href^="index.html#set="]').length,
  }));
  check(info.n >= 50, `at least 50 articles, got ${info.n}`);
  check(info.arts === info.n && info.toc === info.n, 'every article rendered and in contents');
  check(info.dupIds === 0, 'article ids unique');
  check(info.minKw >= 20, `every article has keywords (min ${info.minKw})`);
  check(info.badRel.length === 0, 'related links resolve: ' + info.badRel.join(', '));
  check(info.badNode.length === 0, 'helper targets resolve: ' + info.badNode.join(', '));
  check(info.sets > 10 && info.setLinks === info.sets, `sets table lists every set (${info.setLinks}/${info.sets})`);
  // Every article is reachable from the helper, directly or via search.
  const unreached = await page.evaluate(() => {
    const seen = new Set();
    Object.values(N).forEach(n => { (n.opts || []).forEach(o => o[1].startsWith('@') && seen.add(o[1].slice(1))); if(n.art) seen.add(n.art); });
    return A.filter(a => a.cat === 'fix' && !seen.has(a.id)).map(a => a.id);
  });
  check(unreached.length === 0, 'every troubleshooting article is in the helper flowchart: ' + unreached.join(', '));

  // --- Search ---
  const top = async (q, k = 1) => { await page.fill('#q', q); return page.$$eval('#results .res', (rs, k) => rs.slice(0, k).map(r => r.dataset.go), k); };
  check((await top('progress gone'))[0] === 't-lost', 'search: progress gone -> t-lost');
  check((await top('study only starred', 3)).includes('fc-scope'), 'search: study only starred');
  check((await top('shortcts', 3)).includes('shortcuts'), 'search forgives a typo');
  check((await top('dark mode', 2)).includes('theme'), 'search: dark mode');
  check((await top('incognito', 2)).includes('private'), 'search: incognito');
  check((await top('cant change my answer', 3)).includes('t-locked'), 'search: cant change answer');
  check((await top('latex', 3)).some(id => id === 't-math' || id === 'math'), 'search: latex');
  check((await top('sync phone', 3)).includes('devices'), 'search: sync phone');
  check(await page.isHidden('#arts'), 'articles hidden while searching');
  await page.fill('#q', 'zzqxv');
  check((await page.textContent('#results')).includes('No results'), 'no-results message');
  await page.fill('#q', 'autoplay');
  await page.press('#q', 'Enter');
  check(page.url().endsWith('#fc-autoplay') && await page.isVisible('#fc-autoplay'), 'Enter opens top result');
  check(await page.inputValue('#q') === '' && await page.isHidden('#results'), 'opening a result clears search');
  await page.keyboard.press('/');
  check(await page.evaluate(() => document.activeElement.id === 'q'), '/ focuses search');
  await page.keyboard.press('Escape');

  // --- Helper flowchart ---
  const say = () => page.$$eval('#log .msg.bot', ms => ms.map(m => m.textContent).join(' | '));
  const choose = async label => { await page.click(`#choices .choice:text-is("${label}")`); await page.waitForTimeout(20); };
  await page.click('#botbtn');
  await page.waitForTimeout(30);
  check(await page.isVisible('#bot') && (await say()).includes('What is it about'), 'helper opens with a question');
  await choose('Flashcards');
  await choose('Built-in flashcard pages on this site');
  await choose('“Starred” or “Still learning” is greyed out');
  check((await say()).includes('0 cards') && (await say()).includes('Did that fix it?'), 'helper shows fix and asks if it worked');
  await choose('Back');
  check((await page.$$eval('#choices .choice', b => b.map(x => x.textContent))).includes('Autoplay keeps stopping'), 'Back returns to previous question');
  await choose('Autoplay keeps stopping');
  await choose('No, still stuck');
  check((await say()).includes('Reload the page'), 'still stuck gives general steps');
  await choose('Back to the start');
  await choose('My progress or saving');
  await choose('It’s all gone');
  await choose('Yes, same one');
  await choose('No');
  await choose('No');
  await choose('No, none of those');
  check((await say()).includes('Filters'), 'lost-progress flow reaches the filter check');
  await choose('No, still stuck');
  await choose('Start over');
  await page.fill('#askq', 'equations look like weird code');
  await page.press('#askq', 'Enter');
  await page.waitForTimeout(20);
  const opts = await page.$$eval('#choices .choice', b => b.map(x => x.textContent));
  check(opts.some(o => /Math/.test(o)), 'free text suggests the math article: ' + opts.join(' / '));
  await page.click('#choices .choice >> nth=0');
  await page.waitForTimeout(30);
  await page.click('#log .read >> nth=-1');
  check(/#(t-math|math)$/.test(page.url()), 'Read the full article jumps to it');
  await page.screenshot({ path: path.join(os.tmpdir(), 'wiki-desktop.png') });
  await page.keyboard.press('Escape');
  check(await page.isHidden('#bot') && await page.isVisible('#botbtn'), 'Escape closes the helper');

  // --- Deep links, dark theme, phone ---
  await page.goto(`${base}/wiki.html#help`);
  check(await page.isVisible('#bot'), '#help opens the helper');
  await page.goto(`${base}/wiki.html#t-copy`);
  await page.waitForTimeout(100);
  check(await page.evaluate(() => { const r = document.getElementById('t-copy').getBoundingClientRect(); return r.top >= 0 && r.top < innerHeight; }), 'article hash scrolls into view');
  await page.click('#theme');
  check(await page.evaluate(() => document.documentElement.dataset.theme) === 'dark', 'theme toggle');
  await page.screenshot({ path: path.join(os.tmpdir(), 'wiki-dark.png') });

  const m = await browser.newContext({ ...devices['iPhone 13'], reducedMotion: 'reduce' });
  await m.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  const mp = await m.newPage();
  mp.on('pageerror', e => errors.push(e.message));
  await mp.goto(`${base}/wiki.html`);
  check(await mp.evaluate(() => innerWidth === 390 && document.documentElement.scrollWidth <= innerWidth), 'no horizontal overflow on phone');
  check(await mp.isVisible('#tocm') && await mp.isHidden('#toc'), 'phone uses compact contents');
  await mp.screenshot({ path: path.join(os.tmpdir(), 'wiki-mobile.png') });
  await mp.tap('#botbtn');
  await mp.tap('#choices .choice >> nth=0');
  await mp.waitForTimeout(20);
  await mp.screenshot({ path: path.join(os.tmpdir(), 'wiki-mobile-bot.png') });
  check(await mp.evaluate(() => { const r = document.getElementById('bot').getBoundingClientRect(); return r.left >= 0 && r.right <= innerWidth; }), 'helper fits phone screen');

  check(errors.length === 0, 'no page errors: ' + errors.join(' | '));
  await browser.close(); server.close();
  console.log(`${passes} passed, ${failures} failed`);
  process.exit(failures ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
