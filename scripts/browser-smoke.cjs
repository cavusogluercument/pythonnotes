const { chromium } = require('playwright');
const assert = require('node:assert/strict');
(async () => {
 const browser = await chromium.launch();
 try {
  const page = await browser.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  const base = 'http://127.0.0.1:8000/';
  await page.goto(base);
  await page.locator('#lessons .lesson').last().waitFor();
  assert.equal(await page.locator('#lessons .lesson').count(),30);
  await page.getByRole('button',{name:'Mark complete',exact:true}).first().click();
  await page.locator('#search').fill('strings');
  assert.equal(await page.locator('#lessons .lesson').count(),1);
  await page.goto(base+'challenges.html');
  await page.locator('#challenge-list article').last().waitFor();
  assert.equal(await page.locator('#challenge-list article').count(),30);
  assert.equal(await page.locator('#graded-task option').count(),30);
  await page.locator('#challenge-list input[type=checkbox]').first().check();
  await page.goto(base+'exam.html');
  await page.locator('#exam input[type=radio]').first().check();
  await page.getByRole('button',{name:'Next',exact:true}).click();
  assert.match(await page.locator('#exam legend').innerText(),/^2 \/ 100/);
  await page.goto(base+'dashboard.html');
  assert.equal(await page.locator('#lesson-progress').getAttribute('value'),'1');
  assert.equal(await page.locator('#challenge-progress').getAttribute('value'),'1');
  assert.equal(await page.locator('#achievements article').count(),6);
  assert.equal(await page.locator('#certificate-print').isDisabled(),true);
  await page.goto(base+'playground.html');
  assert.equal(await page.locator('#editor').count(),1);
  assert.deepEqual(errors,[]);
  console.log('PASS: Academy navigation, lesson tracking, challenge tracking, exam navigation, dashboard, certificate eligibility and playground UI');
 } finally { await browser.close(); }
})().catch(e=>{console.error(e);process.exit(1)});
