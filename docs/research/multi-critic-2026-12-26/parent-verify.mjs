import { chromium } from 'playwright';
import fs from 'node:fs';

const browser = await chromium.launch({ executablePath: 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', headless: true });
const base = 'http://127.0.0.1:8766';
const out = {};

// 1. Desktop scrollY=0 frozen card check
{
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const p = await ctx.newPage();
  await p.goto(base + '/', { waitUntil: 'networkidle' });
  await p.waitForTimeout(3000);
  out.desktopFrozen3s = await p.evaluate(() => {
    const c = document.querySelector('.card');
    const s = c.querySelector('.card-summary');
    const h = c.querySelector('h3');
    const r = c.getBoundingClientRect();
    return {
      opacity: getComputedStyle(c).opacity,
      cardTop: +r.top.toFixed(2),
      visiblePx: +(window.innerHeight - r.top).toFixed(2),
      titleTop: +h.getBoundingClientRect().top.toFixed(2),
      titleVisibleInViewport: h.getBoundingClientRect().top < window.innerHeight,
      summaryColor: getComputedStyle(s).color,
      fontSize: getComputedStyle(s).fontSize,
    };
  });
  await p.evaluate(() => window.scrollTo(0, 700));
  await p.waitForTimeout(600);
  out.atScrollY700 = await p.evaluate(() => [...document.querySelectorAll('.card')].map(c => ({ top: Math.round(c.getBoundingClientRect().top), op: Number(getComputedStyle(c).opacity).toFixed(3) })));
  await ctx.close();
}

// 2. Viewport sweep for redline A
out.headerSweep = {};
for (const [w, h] of [[320, 568], [360, 640], [375, 667], [390, 844], [414, 896], [430, 932]]) {
  for (const lang of ['en', 'zh']) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, isMobile: true, hasTouch: true });
    const p = await ctx.newPage();
    await p.goto(base + (lang === 'en' ? '/' : '/zh/'), { waitUntil: 'networkidle' });
    await p.waitForTimeout(700);
    out.headerSweep[`${w}x${h}-${lang}`] = await p.evaluate(() => {
      const hd = document.querySelector('.site-header').getBoundingClientRect();
      const links = [...document.querySelectorAll('.site-nav a')].map(a => {
        const range = document.createRange(); range.selectNodeContents(a);
        const rects = [...range.getClientRects()].filter(r => r.width > 0 && r.height > 0);
        const tops = [...new Set(rects.map(r => Math.round(r.top)))];
        const b = a.getBoundingClientRect();
        return { t: a.textContent.trim(), x: +b.x.toFixed(1), y: +b.y.toFixed(1), w: +b.width.toFixed(1), h: +b.height.toFixed(1), textLines: tops.length };
      });
      const rowYs = [...new Set(links.map(l => l.y))].sort((a, b) => a - b);
      const sameRowGaps = [];
      for (let i = 1; i < links.length; i++) {
        if (links[i].y === links[i - 1].y) sameRowGaps.push(+(links[i].x - (links[i - 1].x + links[i - 1].w)).toFixed(1));
      }
      const firstCard = document.querySelector('#selected .card')?.getBoundingClientRect();
      const selH2 = document.querySelector('#selected h2')?.getBoundingClientRect();
      return {
        headerH: +hd.height.toFixed(2), pct: +(hd.height / window.innerHeight * 100).toFixed(2),
        navRows: rowYs.length, allTextSingleLine: links.every(l => l.textLines === 1),
        minSameRowGap: sameRowGaps.length ? Math.min(...sameRowGaps) : null,
        links: links.map(l => `${l.t}@${l.x},${l.y}`),
        selectedH2ViewportY: selH2 ? +selH2.top.toFixed(1) : null,
        firstCardViewportY: firstCard ? +firstCard.top.toFixed(1) : null,
        scrollWidth: document.documentElement.scrollWidth,
      };
    });
    await ctx.close();
  }
}

// 3. Chinese line-breaking & desktop axes
{
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, reducedMotion: 'reduce' });
  const p = await ctx.newPage();
  const lineBreak = async (sel) => p.evaluate((sel) => {
    const el = document.querySelector(sel); if (!el) return null;
    const cs = getComputedStyle(el);
    const chars = [];
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    let n;
    while ((n = walker.nextNode())) {
      for (let i = 0; i < n.textContent.length; i++) {
        const r = document.createRange(); r.setStart(n, i); r.setEnd(n, i + 1);
        const b = r.getBoundingClientRect();
        if (b.width) chars.push({ ch: n.textContent[i], y: Math.round(b.y) });
      }
    }
    const lines = [];
    for (const c of chars) {
      const last = lines[lines.length - 1];
      if (!last || Math.abs(last.y - c.y) > 3) lines.push({ y: c.y, text: c.ch });
      else last.text += c.ch;
    }
    return { fs: cs.fontSize, ls: cs.letterSpacing, w: +el.getBoundingClientRect().width.toFixed(1), lines: lines.map(l => l.text) };
  }, sel);

  await p.goto(base + '/zh/', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  out.zhDesktop = { tagline: await lineBreak('.tagline'), h2: await lineBreak('.section h2') };
  await p.goto(base + '/zh/browse/', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  out.zhBrowseH1 = await lineBreak('h1');
  await p.goto(base + '/zh/about/', { waitUntil: 'networkidle' });
  out.zhAbout = {
    h1: await lineBreak('h1'),
    aboutBodyMatches: await p.evaluate(() => document.querySelectorAll('.about-body').length),
    bodyPWidths: await p.evaluate(() => [...document.querySelectorAll('main .section p')].map(el => ({ cls: el.className, w: Math.round(el.getBoundingClientRect().width), emWidth: +(el.getBoundingClientRect().width / parseFloat(getComputedStyle(el).fontSize)).toFixed(1) }))),
    principles: await p.evaluate(() => ({ dtFs: getComputedStyle(document.querySelector('.principles dt')).fontSize, ddFs: getComputedStyle(document.querySelector('.principles dd')).fontSize })),
    ledeFs: await p.evaluate(() => getComputedStyle(document.querySelector('.lede')).fontSize),
  };
  await p.goto(base + '/about/', { waitUntil: 'networkidle' });
  out.enAboutBodyWidth = await p.evaluate(() => [...document.querySelectorAll('main .section p')].map(el => ({ cls: el.className, w: Math.round(el.getBoundingClientRect().width) })));

  await p.goto(base + '/', { waitUntil: 'networkidle' });
  out.axesDesktop = await p.evaluate(() => {
    const statsTxt = [...document.querySelectorAll('.stats div')].map(d => { const r = d.getBoundingClientRect(); const cs = getComputedStyle(d); return { boxX: +r.x.toFixed(2), textX: +(r.x + parseFloat(cs.paddingLeft)).toFixed(2) }; });
    const cards = [...document.querySelectorAll('.card')].map(c => { const r = c.getBoundingClientRect(); return { boxX: +r.x.toFixed(2), w: +r.width.toFixed(2) }; });
    const heroRight = document.querySelector('.hero-copy > div');
    const hr = heroRight ? heroRight.getBoundingClientRect() : null;
    return { stats: statsTxt, cards, heroRightX: hr ? +hr.x.toFixed(2) : null, repoTextX: document.querySelector('.repo-name') ? +document.querySelector('.repo-name').getBoundingClientRect().x.toFixed(2) : null, cardTextX: +(document.querySelector('.card h3').getBoundingClientRect().x).toFixed(2) };
  });
  out.statsValues = await p.evaluate(() => [...document.querySelectorAll('.stats div')].map(d => d.textContent.trim().replace(/\s+/g, ' ')));
  out.allLede = await p.evaluate(() => document.querySelector('#all .lede')?.textContent.trim());
  out.allCount = await p.evaluate(() => document.querySelectorAll('#all li.repo').length);

  await p.hover('.card h3 a');
  await p.waitForTimeout(350);
  out.cardH3Hover = await p.evaluate(() => { const a = document.querySelector('.card h3 a'); const cs = getComputedStyle(a); return { color: cs.color, bg: cs.backgroundColor, textDecorColor: cs.textDecorationColor, textDecorLine: cs.textDecorationLine }; });
  await p.hover('.repo-name');
  await p.waitForTimeout(350);
  out.repoNameHover = await p.evaluate(() => { const a = document.querySelector('.repo-name'); const cs = getComputedStyle(a); return { color: cs.color, bg: cs.backgroundColor, textDecorColor: cs.textDecorationColor, textDecorLine: cs.textDecorationLine }; });
  await ctx.close();
}

// 4. Mobile 390 details: repo order/baseline/archived, font scale 150%, media count
{
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  const p = await ctx.newPage();
  await p.goto(base + '/', { waitUntil: 'networkidle' });
  out.mobile390 = await p.evaluate(() => {
    const items = [...document.querySelectorAll('#all li.repo')];
    const sample = items[0];
    const num = sample.querySelector('.repo-num').getBoundingClientRect();
    const name = sample.querySelector('.repo-name').getBoundingClientRect();
    const lang = sample.querySelector('.repo-lang').getBoundingClientRect();
    const actions = sample.querySelector('.repo-actions').getBoundingClientRect();
    const sum = sample.querySelector('.repo-sum').getBoundingClientRect();
    // measure glyph tops via Range
    const glyphTop = (el) => { const r = document.createRange(); r.selectNodeContents(el); return +r.getBoundingClientRect().top.toFixed(2); };
    return {
      itemH: +sample.getBoundingClientRect().height.toFixed(2),
      orderYs: { name: +name.top.toFixed(2), lang: +lang.top.toFixed(2), actions: +actions.top.toFixed(2), sum: +sum.top.toFixed(2) },
      langVsNameGlyphTopDiff: +(glyphTop(sample.querySelector('.repo-lang')) - glyphTop(sample.querySelector('.repo-name'))).toFixed(2),
      numVsNameGlyphTopDiff: +(glyphTop(sample.querySelector('.repo-num')) - glyphTop(sample.querySelector('.repo-name'))).toFixed(2),
      archivedAloneLineCount: (() => {
        let c = 0;
        for (const it of items) {
          const tag = it.querySelector('.tag-archived'); if (!tag) continue;
          const ty = Math.round(tag.getBoundingClientRect().top);
          const ny = Math.round(it.querySelector('.repo-name').getBoundingClientRect().top);
          const ay = Math.round(it.querySelector('.repo-actions').getBoundingClientRect().top);
          if (Math.abs(ty - ny) > 5 && Math.abs(ty - ay) > 5) c++;
        }
        return c;
      })(),
      allSectionHeight: +document.querySelector('#all').getBoundingClientRect().height.toFixed(1),
      totalScrollHeight: document.documentElement.scrollHeight,
      mainMediaCount: document.querySelectorAll('main img, main svg, main picture, main canvas, main video').length,
      linkCount: document.querySelectorAll('a').length,
      mainLinkCount: document.querySelectorAll('main a').length,
      statsHeight: +document.querySelector('.stats').getBoundingClientRect().height.toFixed(1),
    };
  });

  // 150% root font on 320px
  await p.setViewportSize({ width: 320, height: 568 });
  await p.addStyleTag({ content: 'html { font-size: 24px !important; }' });
  await p.waitForTimeout(200);
  out.font150_320 = await p.evaluate(() => ({ scrollWidth: document.documentElement.scrollWidth, innerWidth: window.innerWidth }));
  await ctx.close();
}

// 5. Dark mode card vs bg and top border
{
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, colorScheme: 'dark', reducedMotion: 'reduce' });
  const p = await ctx.newPage();
  await p.goto(base + '/', { waitUntil: 'networkidle' });
  out.dark = await p.evaluate(() => {
    const b = getComputedStyle(document.body);
    const c = document.querySelector('.card');
    const cs = getComputedStyle(c);
    const a = document.querySelector('a.demo');
    const as = a ? getComputedStyle(a) : null;
    return {
      bodyBg: b.backgroundColor, cardBg: cs.backgroundColor,
      cardBorderTop: cs.borderTopWidth + ' ' + cs.borderTopColor,
      cardBorderSide: cs.borderLeftWidth + ' ' + cs.borderLeftColor,
      demoBg: as ? as.backgroundColor : null, demoColor: as ? as.color : null,
    };
  });
  await ctx.close();
}

await browser.close();
fs.writeFileSync('audit-io/multi-critic/parent-verify.json', JSON.stringify(out, null, 2));
console.log(JSON.stringify(out, null, 2));
