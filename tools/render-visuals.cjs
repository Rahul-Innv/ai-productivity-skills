// Run with Node, Playwright, and a locally installed Chromium browser.
const fs = require('node:fs/promises');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

async function render() {
  const root = path.resolve(__dirname, '..');
  const examples = JSON.parse(await fs.readFile(path.join(root, 'gallery/examples.json'), 'utf8'));
  const output = path.join(root, 'docs/images/skills');
  await fs.mkdir(output, { recursive: true });
  const browser = await chromium.launch({ executablePath: process.env.FIELDBOOK_CHROMIUM || undefined });
  try {
    const page = await browser.newPage({ viewport: { width: 488, height: 1100 }, deviceScaleFactor: 2.5, reducedMotion: 'reduce' });
    await page.goto(pathToFileURL(path.join(root, 'gallery/index.html')).href);
    await page.addStyleTag({ content: `
      header,footer,.intro,.case-links,.control-only,.plain-button,.copy-status,summary,input[type=range] {display:none!important}
      main.wrap, .gallery, .grid {width:100%!important;max-width:none!important;margin:0!important;padding:0!important;display:block!important}
      .case {width:488px!important;box-sizing:border-box;max-width:none!important;padding:26px!important;margin:0!important;
        border:0!important;border-top:7px solid #175844!important;border-radius:0!important;box-shadow:none!important;background:#fffef9!important}
      .case h2 {font-size:36px!important;line-height:1.07!important;margin:8px 0 14px!important}
      .case .lead,.case .plate,.case .decision,.case .receipt {font-size:18px;line-height:1.4}
      .case .label {font-size:13px!important}
      .case::after {content:"AI Productivity Fieldbook  ·  Rahul Krishna";display:block;margin-top:20px;color:#53615a;font:15px Arial,sans-serif}
      .message {resize:none;height:84px}
    ` });
    for (const slug of Object.keys(examples)) {
      const card = page.locator('article[data-slug="' + slug + '"]');
      if (await card.count() !== 1) throw new Error('Missing gallery case: ' + slug);
      await card.locator('details').evaluateAll(nodes => nodes.forEach(n => n.open = true));
      await card.locator('select').evaluateAll(nodes => nodes.forEach(n => {
        const value = document.createElement('strong');
        value.textContent = n.selectedOptions[0].textContent;
        n.replaceWith(value);
      }));
      await card.screenshot({ path: path.join(output, slug + '.png'), animations:'disabled' });
    }
  } finally { await browser.close(); }
}
render().catch(error => { console.error(error); process.exitCode = 1; });
