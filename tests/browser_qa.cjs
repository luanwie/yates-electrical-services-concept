const fs = require('fs');
const path = require('path');
const puppeteer = require('puppeteer-core');
const { AxePuppeteer } = require('@axe-core/puppeteer');

const root = path.resolve(__dirname, '..');
const screenshotDir = path.join(root, 'screenshots');
const base = 'http://127.0.0.1:4173';
const chrome = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const viewports = [
  { name: 'mobile-390x844', width: 390, height: 844 },
  { name: 'tablet-768x1024', width: 768, height: 1024 },
  { name: 'desktop-1440x900', width: 1440, height: 900 },
  { name: 'ultrawide-1920x1080', width: 1920, height: 1080 },
];
const routes = ['/', '/emergency-electrician-kountze-tx/', '/electrical-services/', '/electrical-repair/', '/panel-upgrades/', '/generator-services/', '/ev-charger-installation/', '/about/', '/reviews/', '/service-area/', '/contact/', '/privacy/'];

async function settlePage(page) {
  await page.evaluate(async () => {
    const distance = Math.max(300, Math.floor(innerHeight * 0.75));
    for (let y = 0; y < document.documentElement.scrollHeight; y += distance) {
      window.scrollTo(0, y);
      await new Promise((resolve) => setTimeout(resolve, 30));
    }
    await Promise.all(Array.from(document.images).map((image) => image.decode().catch(() => undefined)));
    window.scrollTo(0, 0);
  });
}

(async () => {
  fs.mkdirSync(screenshotDir, { recursive: true });
  const browser = await puppeteer.launch({ headless: true, executablePath: chrome, args: ['--no-sandbox', '--disable-gpu'] });
  const results = { generatedAt: new Date().toISOString(), viewports: [], routeSmoke: [], interactions: {}, axe: null };

  try {
    for (const viewport of viewports) {
      const page = await browser.newPage();
      await page.setCacheEnabled(false);
      await page.setViewport({ width: viewport.width, height: viewport.height, deviceScaleFactor: 1, isMobile: viewport.width < 600, hasTouch: viewport.width < 600 });
      const consoleErrors = [];
      const failedRequests = [];
      const badResponses = [];
      page.on('console', (message) => { if (message.type() === 'error') consoleErrors.push(message.text()); });
      page.on('pageerror', (error) => consoleErrors.push(error.message));
      page.on('requestfailed', (request) => failedRequests.push(`${request.url()} ${request.failure()?.errorText || ''}`));
      page.on('response', (response) => { if (response.status() >= 400) badResponses.push(`${response.status()} ${response.url()}`); });
      const response = await page.goto(base + '/', { waitUntil: 'networkidle0' });
      await settlePage(page);
      const metrics = await page.evaluate(() => ({
        innerWidth,
        innerHeight,
        clientWidth: document.documentElement.clientWidth,
        scrollWidth: document.documentElement.scrollWidth,
        scrollHeight: document.documentElement.scrollHeight,
        viewportMeta: document.querySelector('meta[name="viewport"]')?.content || '',
        h1Count: document.querySelectorAll('h1').length,
        formCount: document.forms.length,
        mainSections: document.querySelectorAll('main > section').length,
      }));
      await page.evaluate(() => {
        if (document.activeElement instanceof HTMLElement) document.activeElement.blur();
        document.documentElement.classList.add('capture-mode');
      });
      const screenshot = path.join(screenshotDir, `home-${viewport.name}.png`);
      await page.screenshot({ path: screenshot, fullPage: true });
      results.viewports.push({ ...viewport, status: response?.status(), metrics, overflow: metrics.scrollWidth > metrics.clientWidth, consoleErrors, failedRequests, badResponses, screenshot: path.relative(root, screenshot).replaceAll('\\', '/') });
      await page.close();
    }

    const mobile = await browser.newPage();
    await mobile.setCacheEnabled(false);
    await mobile.setViewport({ width: 390, height: 844, deviceScaleFactor: 1, isMobile: true, hasTouch: true });
    const requestsBefore = [];
    mobile.on('request', (request) => requestsBefore.push(request.url()));
    await mobile.goto(base + '/', { waitUntil: 'networkidle0' });

    await mobile.click('[data-menu-toggle]');
    const menuOpened = await mobile.$eval('[data-menu-toggle]', (button) => button.getAttribute('aria-expanded') === 'true') && await mobile.$eval('[data-mobile-nav]', (nav) => !nav.hidden);
    await mobile.keyboard.press('Escape');
    const menuClosedByEscape = await mobile.$eval('[data-menu-toggle]', (button) => button.getAttribute('aria-expanded') === 'false' && document.activeElement === button) && await mobile.$eval('[data-mobile-nav]', (nav) => nav.hidden);

    await mobile.click('[data-accordion-button]');
    const faqOpened = await mobile.$eval('[data-accordion-button]', (button) => button.getAttribute('aria-expanded') === 'true') && await mobile.$eval('#faq-1', (panel) => !panel.hidden);

    await mobile.reload({ waitUntil: 'networkidle0' });
    await mobile.keyboard.press('Tab');
    const skipLinkFocused = await mobile.evaluate(() => document.activeElement?.classList.contains('skip-link') || false);

    await mobile.type('#name', 'QA Test');
    await mobile.type('#phone', '4095550100');
    await mobile.type('#zip', '77625');
    await mobile.select('#service', 'Electrical repair');
    await mobile.type('#details', 'Controlled local prototype test.');
    const requestCountBeforeSubmit = requestsBefore.length;
    await mobile.click('button[type="submit"]');
    await new Promise((resolve) => setTimeout(resolve, 150));
    const formMessageVisible = await mobile.$eval('[data-form-message]', (element) => !element.hidden && element.textContent.includes('was not sent or stored'));
    const noNetworkOnSubmit = requestsBefore.length === requestCountBeforeSubmit;
    results.interactions = { menuOpened, menuClosedByEscape, faqOpened, skipLinkFocused, formMessageVisible, noNetworkOnSubmit };

    const axeResults = await new AxePuppeteer(mobile).analyze();
    results.axe = { violations: axeResults.violations.map((violation) => ({
      id: violation.id,
      impact: violation.impact,
      nodes: violation.nodes.length,
      help: violation.help,
      details: violation.nodes.map((node) => ({ target: node.target, html: node.html, summary: node.failureSummary })),
    })) };
    await mobile.close();

    const smoke = await browser.newPage();
    await smoke.setCacheEnabled(false);
    await smoke.setViewport({ width: 1280, height: 800, deviceScaleFactor: 1 });
    for (const route of routes) {
      const errors = [];
      const onError = (error) => errors.push(error.message);
      smoke.on('pageerror', onError);
      const response = await smoke.goto(base + route, { waitUntil: 'networkidle0' });
      const data = await smoke.evaluate(() => ({ title: document.title, h1Count: document.querySelectorAll('h1').length, lang: document.documentElement.lang, jsonLdValid: Array.from(document.querySelectorAll('script[type="application/ld+json"]')).every((node) => { try { JSON.parse(node.textContent); return true; } catch { return false; } }) }));
      results.routeSmoke.push({ route, status: response?.status(), errors: [...errors], ...data });
      smoke.off('pageerror', onError);
    }
    await smoke.close();
  } finally {
    await browser.close();
  }

  const output = path.join(root, 'browser-qa-results.json');
  fs.writeFileSync(output, JSON.stringify(results, null, 2));
  const failures = [
    ...results.viewports.filter((item) => item.status !== 200 || item.overflow || item.consoleErrors.length || item.failedRequests.length || item.badResponses.length),
    ...results.routeSmoke.filter((item) => item.status !== 200 || item.h1Count !== 1 || item.lang !== 'en-US' || !item.jsonLdValid || item.errors.length),
    ...Object.entries(results.interactions).filter(([, passed]) => !passed),
    ...results.axe.violations,
  ];
  console.log(JSON.stringify({ output, viewports: results.viewports.length, routes: results.routeSmoke.length, interactions: results.interactions, axeViolations: results.axe.violations, failures: failures.length }, null, 2));
  process.exitCode = failures.length ? 1 : 0;
})().catch((error) => { console.error(error); process.exit(1); });
