// End-to-end check of the built flashcard pages (cards/*.html) and their buttons on the exam page.
// Usage, from mya-study/:  python3 tools/build.py && node tools/test_flashcards.js
// Needs Playwright with Chromium. Serves the folder on a local port; writes nothing outside a temp dir.
const { chromium, devices } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');

const ROOT = path.resolve(__dirname, '..');
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css' };
const server = http.createServer((req, res) => {
  const p = path.join(ROOT, decodeURIComponent(new URL(req.url, 'http://x').pathname));
  if (!p.startsWith(ROOT) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': TYPES[path.extname(p)] || 'application/octet-stream' });
  fs.createReadStream(p).pipe(res);
});

let failures = 0, passes = 0;
function check(cond, msg) { if (cond) { passes++; } else { failures++; console.log('FAIL', msg); } }
const sleep = ms => new Promise(r => setTimeout(r, ms));
// Deck sizes come from the card files, so adding cards does not break the test.
const deckSize = name => fs.readFileSync(path.join(ROOT, `psych/flashcards/Psych_Full_Review_${name}_Flashcards.txt`), 'utf8').split('\n').filter(l => l.includes(' - ')).length;
const NP = deckSize('Personality'), NE = deckSize('Errors'), NS = deckSize('Social'), ND = deckSize('Disorders');

(async () => {
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const base = `http://127.0.0.1:${server.address().port}`;
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 1200, height: 900 } });
  // External fonts/KaTeX are not needed for the test and may be unreachable.
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  const page = await ctx.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));

  // --- Exam page: four deck buttons on Full Review only ---
  await page.goto(`${base}/index.html#set=23`);
  const decks = await page.$$eval('.decks a', as => as.map(a => [a.textContent.trim(), a.getAttribute('href')]));
  check(decks.length === 4, `4 deck buttons on Full Review, got ${decks.length}`);
  check(decks[0][1] === 'cards/psych-full-personality.html' && new RegExp(NP + '$').test(decks[0][0]), 'Personality button + count');
  check(decks[3][1] === 'cards/psych-full-disorders.html' && new RegExp(ND + '$').test(decks[3][0]), 'Disorders button + count');
  check((await page.textContent('.counts')).includes(String(NP + NE + NS + ND)), 'flashcard total shown');
  await page.goto(`${base}/index.html#set=15`);
  check((await page.$$('.decks a')).length === 0, 'no deck buttons on other sets');

  await page.goto(`${base}/cards/psych-full-all.html`);
  const combined = await page.evaluate(() => DECK.cards);
  const firstCase = combined.findIndex(c => c.case);
  check(combined.length === NP + NE + NS + ND && new Set(combined.map(c => c.id)).size === combined.length, 'all source cards appear once');
  check(firstCase > 0 && combined.slice(firstCase).every(c => c.case), 'cases follow all terms');
  const topicOrder = ['Errors in Thinking', 'Social Psychology', 'Personality', 'Disorders, Learning, Memory & Therapy'];
  for (const partition of [combined.slice(0, firstCase), combined.slice(firstCase)]) {
    const topics = partition.map(c => c.d.split(' · ', 1)[0]);
    check(topics.every((topic, i) => !i || topicOrder.indexOf(topic) >= topicOrder.indexOf(topics[i - 1]))
      && JSON.stringify([...new Set(topics)]) === JSON.stringify(topicOrder), 'partition has all four topics in course order');
  }
  check((await page.textContent('#tfront')) === combined[0].t, 'combined deck shows terms first');
  await page.evaluate(index => { for (let i = 0; i < index; i++) doNext(); }, firstCase);
  check((await page.textContent('#tfront')) === combined[firstCase].d, 'combined deck shows case descriptions first');

  // --- Open a deck from the exam page ---
  await page.goto(`${base}/index.html#set=23`);
  await page.click('.decks a:first-child');
  await page.waitForURL(/cards\/psych-full-personality\.html$/);
  check((await page.textContent('#title')) === 'Personality', 'deck title');
  check((await page.textContent('#count')).replace(/\s+/g, ' ').trim() === `1 / ${NP}`, 'starts at 1 / N');
  check((await page.textContent('#tfront')) === 'Ring of Gyges', 'front shows first term');
  check((await page.getAttribute('#back', 'href')) === '../index.html#set=23', 'back link to exam');

  const flipped = () => page.$eval('#card', c => c.classList.contains('flipped'));
  // --- Flip: click, Space, arrow up ---
  await page.click('#card');
  check(await flipped(), 'click flips');
  await page.keyboard.press('Space');
  check(!(await flipped()), 'Space flips back (no double flip)');
  await page.keyboard.press('ArrowUp');
  check(await flipped(), 'ArrowUp flips');

  // --- Track progress (default on): → = Know, ← = Still learning, Z = undo ---
  await page.keyboard.press('ArrowRight');
  check((await page.textContent('#nknow')) === '1', 'Know tally 1');
  check(!(await flipped()), 'flip resets on next card');
  check((await page.textContent('#count')).includes('2'), 'advanced to card 2');
  await page.keyboard.press('ArrowLeft');
  check((await page.textContent('#nlearn')) === '1', 'Still learning tally 1');
  await page.keyboard.press('z');
  check((await page.textContent('#nlearn')) === '0' && (await page.textContent('#count')).trim().startsWith('2'), 'undo restores tally and position');
  await page.click('#mlearn');
  check((await page.textContent('#nlearn')) === '1', 'Still learning button');
  check((await page.textContent('.row:nth-child(2) .mk')).includes('Still learning'), 'list shows mark');

  // --- Star: key S on card 3, list button on another ---
  const star3 = await page.textContent('#tfront');
  await page.keyboard.press('s');
  check((await page.getAttribute('#star', 'aria-pressed')) === 'true', 'S stars card');
  await page.click('.row:nth-child(5) .iconbtn');
  await page.click('[data-list="star"]');
  const starredRows = await page.$$eval('.row .t', ts => ts.map(t => t.firstChild.textContent));
  check(starredRows.length === 2 && starredRows.includes(star3), 'starred list shows 2 cards');
  await page.click('[data-list="all"]');

  // --- Swipe right = Know (mouse drag on the card) ---
  const box = await page.locator('#card').boundingBox();
  const before = +(await page.textContent('#nknow'));
  await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
  await page.mouse.down();
  for (let i = 1; i <= 10; i++) await page.mouse.move(box.x + box.width / 2 + i * 15, box.y + box.height / 2);
  await page.mouse.up();
  check(+(await page.textContent('#nknow')) === before + 1, 'swipe right marks Know');
  check(!(await flipped()), 'swipe does not flip');

  // --- Resume after reload ---
  const pos = (await page.textContent('#count')).trim();
  await page.reload();
  check((await page.textContent('#count')).trim() === pos, 'position restored after reload');
  check(await page.isVisible('#resumed'), 'resume notice shown');
  check((await page.getAttribute('#star', 'aria-pressed')) !== null, 'star state element present');

  // --- Options: turn off progress tracking -> arrows navigate ---
  await page.click('#opts');
  await page.uncheck('#o-sort');
  await page.click('#dlg button[value="close"]');
  check((await page.textContent('#count')).replace(/\s+/g, ' ').trim() === `1 / ${NP}`, 'changing mode restarts round');
  check(await page.isDisabled('#prev'), 'prev disabled on first card');
  await page.keyboard.press('ArrowRight');
  await page.keyboard.press('ArrowRight');
  await page.keyboard.press('ArrowLeft');
  check((await page.textContent('#count')).trim().startsWith('2'), 'arrow navigation');
  await page.click('#next');
  check((await page.textContent('#count')).trim().startsWith('3'), 'next button');

  // --- Front = definition ---
  await page.click('#opts');
  await page.selectOption('#o-front', 'def');
  await page.click('#dlg button[value="close"]');
  check((await page.textContent('#sfront')) === 'Definition', 'definition-first orientation');
  await page.click('#opts'); await page.selectOption('#o-front', 'term'); await page.click('#dlg button[value="close"]');

  // --- Shuffle: queue is a permutation, list (original order) unchanged ---
  await page.click('#shuffle');
  const q = await page.evaluate(() => S.session.queue);
  check(q.length === NP && new Set(q).size === NP, 'shuffled queue is a permutation');
  check(q.join() !== (await page.evaluate(() => IDS.join())), 'shuffle changed order');
  check((await page.textContent('.row:first-child .t')).startsWith('Ring of Gyges'), 'list keeps original order');
  await page.click('#shuffle');
  check((await page.evaluate(() => S.session.queue.join())) === (await page.evaluate(() => IDS.join())), 'unshuffle restores original order');

  // --- Fisher–Yates uniformity on 3 items ---
  const dist = await page.evaluate(() => { const c = {}; for (let i = 0; i < 60000; i++) { const k = shuffled([0, 1, 2]).join(''); c[k] = (c[k] || 0) + 1; } return c; });
  check(Object.keys(dist).length === 6 && Object.values(dist).every(v => Math.abs(v - 10000) < 600), 'shuffle is uniform ' + JSON.stringify(dist));

  // --- Starred-only deck, sort and finish a round ---
  await page.click('#opts');
  await page.selectOption('#o-filter', 'star');
  await page.check('#o-sort');
  await page.click('#dlg button[value="close"]');
  check((await page.textContent('#count')).replace(/\s+/g, ' ').trim() === '1 / 2', 'starred only: 2 cards');
  await page.keyboard.press('ArrowRight');
  await page.keyboard.press('ArrowLeft');
  check(await page.isVisible('#done'), 'completion screen');
  const stats = await page.$$eval('.stat', s => Object.fromEntries(s.map(x => [x.querySelector('span').textContent, x.querySelector('b').textContent])));
  check(stats['Know'] === '1' && stats['Still learning'] === '1' && stats['Not sorted'] === '0' && stats['Complete'] === '100%' && stats['Cards reviewed'] === '2', 'summary ' + JSON.stringify(stats));
  await page.click('#d-learn');
  check((await page.textContent('#count')).replace(/\s+/g, ' ').trim() === '1 / 1', 'review still-learning cards');
  await page.click('#opts'); await page.click('#o-restart');
  // Still learning only filter uses saved marks
  await page.click('#opts'); await page.selectOption('#o-filter', 'learn'); await page.click('#dlg button[value="close"]');
  const nLearn = await page.evaluate(() => Object.values(S.marks).filter(m => m === 'learn').length);
  check((await page.textContent('#count')).includes(`/ ${nLearn}`), 'still-learning filter uses saved marks');

  // --- Empty state ---
  await page.evaluate(() => { S.stars = {}; });
  await page.click('#opts'); await page.selectOption('#o-filter', 'star'); await page.click('#dlg button[value="close"]');
  check(await page.isVisible('#empty'), 'empty state for no starred cards');
  await page.click('#studyall');
  check((await page.textContent('#count')).includes(`/ ${NP}`), 'study all from empty state');

  // --- Autoplay: front then back then next ---
  await page.click('#opts'); await page.uncheck('#o-sort'); await page.selectOption('#o-interval', '2'); await page.click('#dlg button[value="close"]');
  await page.click('#play');
  await sleep(2300);
  check(await flipped(), 'autoplay flips after one interval');
  await sleep(2100);
  check((await page.textContent('#count')).trim().startsWith('2') && !(await flipped()), 'autoplay advances');
  await page.keyboard.press('ArrowRight');
  check((await page.getAttribute('#play', 'aria-pressed')) === 'false', 'manual input pauses autoplay');

  // --- End of deck without sorting ---
  await page.evaluate(() => { S.session.pos = S.session.queue.length - 1; render(); });
  await page.click('#next');
  check(await page.isVisible('#done') && !(await page.isVisible('#tally')), 'done after last card (no sort tally)');

  // --- Per-deck isolation ---
  await page.goto(`${base}/cards/psych-full-errors.html`);
  check((await page.textContent('#count')).replace(/\s+/g, ' ').trim() === `1 / ${NE}` && !(await page.isVisible('#resumed')), 'other deck has its own state');

  // --- XSS-safe rendering: card text is never parsed as HTML ---
  check((await page.evaluate(() => /<[a-z]/i.test(document.getElementById('tfront').innerHTML))) === false, 'card text rendered as text');

  // --- Study toggle: All / Starred / Still learning, on a fresh deck ---
  const scopeOn = () => page.$eval('[data-scope][aria-pressed="true"]', b => b.dataset.scope);
  check(await scopeOn() === 'all', 'toggle starts on All cards');
  check(await page.isDisabled('[data-scope="star"]'), 'Starred disabled with no stars');
  check((await page.textContent('#scopetip')).includes('star'), 'tip explains how to star');
  await page.keyboard.press('s');                       // star card 1
  await page.click('#mknow'); await page.click('#mknow');
  await page.keyboard.press('s');                       // star card 3
  check((await page.textContent('#n-star')) === '2' && !(await page.isDisabled('[data-scope="star"]')), 'Starred count 2 and enabled');
  await page.click('[data-scope="star"]');
  check(await scopeOn() === 'star' && (await page.textContent('#count')).replace(/\s+/g, ' ').trim() === '1 / 2', 'Starred toggle studies only 2 cards');
  check((await page.textContent('#scopetip')).includes('only your starred'), 'starred mode is labelled');
  check(await page.evaluate(() => S.settings.filter) === 'star', 'toggle and Options filter stay in sync');
  await page.keyboard.press('s');                       // unstar current card mid-round: it stays in this round
  check((await page.textContent('#count')).includes('/ 2') && (await page.textContent('#n-star')) === '1', 'unstarring keeps the round, updates count');
  await page.click('#mknow'); await page.click('#mknow');
  check(await page.isVisible('#done') && (await page.isVisible('.scope')), 'done screen keeps the toggle');
  await page.click('[data-scope="all"]');
  check((await page.textContent('#count')).includes(`/ ${NE}`), 'back to All cards');
  await page.evaluate(() => { S.session.pos = S.session.queue.length - 1; render(); });
  await page.click('#mknow');
  check(await page.isVisible('#d-star') && (await page.textContent('#d-star')).includes('1 starred'), 'done screen offers starred cards');
  await page.click('#d-star');
  check((await page.textContent('#count')).replace(/\s+/g, ' ').trim() === '1 / 1', 'done-screen shortcut studies starred');
  await page.click('[data-scope="all"]');
  await page.click('[data-list="star"]');
  check(await page.isVisible('#liststudy') && (await page.textContent('#liststudy')) === 'Study these 1 card', 'list offers Study these');
  await page.click('#liststudy');
  check(await scopeOn() === 'star' && !(await page.isVisible('#liststudy')), 'list button starts starred round');
  await page.click('[data-list="all"]');

  // --- Mobile layout: no horizontal overflow; swipe left = next when not sorting ---
  const m = await browser.newContext({ ...devices['iPhone 13'] });
  await m.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  const mp = await m.newPage();
  mp.on('pageerror', e => errors.push(e.message));
  await mp.goto(`${base}/cards/psych-full-social.html`);
  check(await mp.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'no horizontal overflow on phone');
  await mp.screenshot({ path: path.join(require('os').tmpdir(), 'fc-mobile-top.png') });
  await mp.tap('#card');
  check(await mp.$eval('#card', c => c.classList.contains('flipped')), 'tap flips on phone');
  await mp.screenshot({ path: path.join(require('os').tmpdir(), 'fc-mobile.png') });
  await page.screenshot({ path: path.join(require('os').tmpdir(), 'fc-desktop.png') });

  check(errors.length === 0, 'no page errors: ' + errors.join(' | '));
  await browser.close(); server.close();
  console.log(`${passes} passed, ${failures} failed`);
  process.exit(failures ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });

