// Optional author check. Uses an already installed Playwright and Chromium.
async function main() {
  const { createRequire } = await import('node:module');
  const requireHere = createRequire(process.argv[1]);
  const { resolve } = await import('node:path');
  const { pathToFileURL } = await import('node:url');
  const { chromium } = requireHere('playwright');
  const input = process.argv[2];
  if (!input) throw new Error('Usage: node validation/check.js starter/index.html');
  const browser = await chromium.launch({
    ...(process.env.CHROMIUM_PATH ? {executablePath: process.env.CHROMIUM_PATH} : {})
  });
  try {
    const page = await browser.newPage({viewport: {width: 1280, height: 720}, offline: true});
    await page.goto(pathToFileURL(resolve(input)).href);
    const checkpoints = [
      ['Tab', 'a.skip', ''], ['Tab', 'a.button', ''],
      ['Shift+Tab', 'a.skip', ''], ['Tab', 'a.button', ''],
      ['Enter', '#participation', '#participation'],
      ['Tab', 'a[href="#event-title"]', '#participation'],
      ['Enter', '#event-title', '#event-title']
    ];
    const steps = [];
    for (const [key, target, hash] of checkpoints) {
      await page.keyboard.press(key);
      const state = await page.evaluate(({target, hash}) => {
        const el = document.activeElement, css = getComputedStyle(el), rect = el.getBoundingClientRect();
        const ring = el.matches(':focus-visible') && css.outlineStyle !== 'none' && parseFloat(css.outlineWidth) > 0;
        const inView = rect.bottom > 0 && rect.top < innerHeight && rect.right > 0 && rect.left < innerWidth;
        const label = el.id || el.textContent.trim().replace(/\s+/g, ' ').slice(0, 28);
        return {label, hash: location.hash, ring, inView, pass: el.matches(target) && location.hash === hash && ring && inView};
      }, {target, hash});
      steps.push({key, ...state});
      if (process.env.FOCUS_PNG && steps.length === 2) await page.screenshot({path: process.env.FOCUS_PNG});
    }
    const pass = steps.every(step => step.pass);
    console.log(JSON.stringify({engine: 'Chromium ' + browser.version(), viewport: '1280x720', input, pass, steps}, null, 2));
    if (!pass) process.exitCode = 1;
  } finally { await browser.close(); }
}
main().catch(error => {console.error(error); process.exitCode = 2;});
