// Optional test tool only. Pass an installed axe.min.js path as the first argument.
const {chromium}=require('playwright');
const fs=require('node:fs');
(async()=>{
  const browser=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/chromium'});
  try {
    const p=await browser.newPage();
    await p.goto('http://127.0.0.1:3000/');
    await p.evaluate(fs.readFileSync(process.argv[2],'utf8'));
    const go=d=>p.evaluate(d=>document.querySelector('[data-go="'+d+'"]').click(),d);
    let failures=0;
    for(const width of [320,1280]){
      await p.setViewportSize({width,height:850});
      for(const d of ['home','outline','prompts','privacy','library','principle','about','progress','outline','l1','p3','quiz','result']){
        if(d==='result'){
          for(let i=0;i<10;i++){
            await p.locator('[name=choice]').first().check();
            await go('forward');
          }
        }else await go(d);
        if(d==='prompts') await p.evaluate(()=>document.querySelectorAll('details').forEach(x=>x.open=true));
        const issues=await p.evaluate(async()=>{
          const report=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});
          return report.violations.map(v=>[v.id,v.nodes[0].target,v.nodes[0].failureSummary]);
        });
        if(issues.length){console.log(width,d,issues);failures++}
      }
    }
    console.log('Views with violations',failures);
    if(failures)process.exitCode=1;
  }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
