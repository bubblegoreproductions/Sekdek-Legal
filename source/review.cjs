const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const path=require('node:path');
const fs=require('node:fs');

(async()=>{
  const browser=await chromium.launch({executablePath:process.env.CHROME || '/usr/bin/chromium'});
  try{
    const page=await browser.newPage({permissions:['clipboard-read','clipboard-write']});
    page.setDefaultTimeout(3500);
    const errors=[];
    page.on('pageerror',e=>errors.push(e.message));
    const go=d=>page.locator('[data-go="'+d+'"]:visible').first().click();
    await page.goto('http://127.0.0.1:3000/');
    await page.keyboard.press('Tab');
    assert(await page.locator(".skip").evaluate(el=>el===document.activeElement));
    await page.keyboard.press('Enter');
    assert.equal(await page.evaluate(()=>document.activeElement.id),'main');
    assert.equal(await page.locator('a[href*="LEGAL_VERIFICATION"]').count(),0);
    assert.equal((await page.request.get('http://127.0.0.1:3000/LEGAL_VERIFICATION.md')).status(),404);
    await go('l0');
    await go('p1');
    await page.goBack();
    assert.equal(await page.locator('.steps .on').innerText(),'Opening');
    await page.goForward();
    assert.equal(await page.locator('.steps .on').innerText(),'Method');
    await go('p3');
    await go('copy');
    assert.equal(await page.evaluate(()=>navigator.clipboard.readText()),await page.locator('#prompt').textContent());
    await page.pdf({path:'/tmp/worksheet.pdf'});
    await go('quiz');
    for(let i=9;i>=0;i--){
      await go('q'+i);
      await page.locator('input[value="0"]').check();
    }
    await go('p3'); await go('quiz');
    assert.equal(await page.locator('input:checked').count(),1);
    await go('q9'); await go('forward');
    assert.equal(await page.locator('h1').innerText(),'10 / 10');
    for (const file of fs.readdirSync(path.join(__dirname,'lessons'))){
      const url="http://127.0.0.1:3000/"+file;
      await page.route(url,route=>route.fulfill({path:path.join(__dirname,"lessons",file),contentType:"text/html"}));
      await page.goto(url);
      await go('l0'); await go('p3');
      await go('principle');
      const download=page.waitForEvent('download');
      await page.locator('a[download]').click();
      const pdf=await download;
      assert.deepEqual(fs.readFileSync(await pdf.path()),fs.readFileSync(path.join(__dirname,pdf.suggestedFilename())));
    }
    assert.deepEqual(errors,[]);
    console.log('Passed keyboard, history, clipboard, print generation, quiz review and offline downloads');
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
