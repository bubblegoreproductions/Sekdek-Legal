const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

(async () => {
  const browser = await chromium.launch({executablePath:process.env.CHROME || '/usr/bin/chromium'});
  try {
    await Promise.all([390, 768, 1440, 320].map(async width => {
      const p = await browser.newPage({viewport:{width,height:900}, isMobile:width<500,hasTouch:width<800});
      const errors = [];
      p.on('pageerror', e => errors.push(e.message));
      p.setDefaultTimeout(3500);
      await p.addInitScript(() => {
        window.print = () => window.printed = true;
        Object.defineProperty(navigator,'clipboard',{value:{writeText:s=>window.copied=s}});
      });
      await p.goto('http://127.0.0.1:3000/');
      const check = async () => assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),width+' overflow '+await p.locator('h1,h2').first().innerText());
      const go = async d => {
        await p.locator('[data-go="'+d+'"]:visible').first().evaluate(b=>b.click());
        await check();
      };
      const downloads = async () => {
        for(const link of await p.locator('main a[download]').all()){
          const event = p.waitForEvent('download');
          await link.click();
          const file = await event;
          assert.deepEqual(fs.readFileSync(await file.path()),fs.readFileSync(path.join(__dirname,file.suggestedFilename())));
        }
      };
      await check();
      const notice=p.locator('.hero p + .notice');
      assert(await notice.isVisible());
      assert.match(await notice.innerText(),/Independently verify all legal information/);
      await p.screenshot({path:'/tmp/home'+width+'.png'});
      for(const d of ['outline','library','privacy','about','progress','home','principle']) await go(d);
      await downloads();
      await go('prompts');
      for(const [i,prompt] of (await p.locator('.prompt').all()).entries()){
        await prompt.locator('summary').click();
        await go('get'+i);
        assert.equal(await p.evaluate(()=>window.copied),await prompt.locator('.prompttext').textContent());
      }
      for(let i=0;i<10;i++){
        await go('outline'); await go('l'+i);
        if(i===4) assert.match(await p.locator('article').innerText(),/possible gap/);
        if(i===5) assert.match(await p.locator('article').innerText(),/does not guarantee payment/);
        for(let j=1;j<4;j++) {
          await go('p'+j);
          if(i===3 && j===1) assert.match(await p.locator('article').innerText(),/does not guarantee payment/);
        }
        await go('print'); assert(await p.evaluate(()=>window.printed));
        await go('copy'); const plain=await p.evaluate(()=>window.copied);
        await go('sample'); assert((await p.evaluate(()=>window.copied)).length>plain.length);
        if(i===1) {assert.equal(await p.locator('main a[download]').count(),2); await downloads()}
        await go('quiz');
        await go('forward'); assert(await p.locator('#error').innerText());
        for(const score of i===0?[7,8]:[10]){
          for(let j=0;j<10;j++){
            await p.locator('input[value="'+Number(j>=score)+'"]').evaluate(b=>b.click());
            await go('forward');
          }
          assert.equal(await p.locator('h1').innerText(),score+' / 10');
          if(score===7) await go('retry');
        }
      }
      await p.reload(); await go('progress');
      assert.equal(await p.locator('h2').first().innerText(),'Course complete');
      await p.locator('summary').click(); await go('reset');
      assert.match(await p.locator('h2').first().innerText(),/0 of 10/);
      assert.deepEqual(errors,[]);
      await p.close();
      console.log('Passed',width);
    }));
  } finally {await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
