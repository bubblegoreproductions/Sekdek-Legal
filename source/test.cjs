const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),crypto=require('node:crypto');
let src=fs.readFileSync('SEKDEK-Legal-v4.html','utf8');
let script=src.split('<script>')[1].split('</script>')[0],css=src.split('<style>')[1].split('</style>')[0];
for(let x of [script,css])assert(src.includes('sha256-'+crypto.createHash('sha256').update(x).digest('base64')));
assert(!/fetch\(|XMLHttpRequest|WebSocket|sendBeacon|eval\(|type="file"|<iframe|<form\b|<script src|@import|url\(/i.test(src));
const storage=new Map(),snapshots=[];
function boot(blocked=false){
const elements={},handlers={},el=id=>elements[id]??={innerHTML:'',focus(){},select(){},replaceChildren(){}};
el('#memo-download').innerHTML=src.split('<template id="memo-download">')[1].split('</template>')[0];
el('#plate').innerHTML=src.split('<template id="plate">')[1].split('</template>')[0];
for(let name of ['export','corrected'])if(src.includes('id="pdf-'+name+'"'))el('#pdf-'+name).innerHTML=src.split('id="pdf-'+name+'">')[1].split('</template>')[0];
const context=vm.createContext({navigator:{clipboard:{writeText(t){elements.lastCopy=t}}},window:{scrollTo(){},print(){}},localStorage:{getItem(k){if(blocked)throw Error('disabled');return storage.get(k)??null},setItem(k,v){if(blocked)throw Error('disabled');storage.set(k,v)},removeItem(k){storage.delete(k)}},document:{querySelectorAll:()=>[],addEventListener:(k,h)=>handlers[k]=h,querySelector:el,getElementById:el}});
const run=s=>vm.runInContext(s,context);
run(script);
function page(){return el('main').innerHTML}
async function go(d){assert(page().includes('data-go="'+d+'"')||['home','outline','progress','library','prompts','privacy','about','principle'].includes(d),d+' unreachable');await handlers.click({target:{closest:()=>({dataset:{go:d}})}});assert(!/undefined|NaN/.test(page().replace(/base64,[A-Za-z0-9+/=]+/g,'')));}
function choose(k){handlers.change({target:{name:'choice',value:k}})}
return {page,go,choose,run,el}}
async function verifyIntro(a){
 const start=a.page();
 assert(start.includes('If defending myself in civil cases were jiu-jitsu'));
 assert(start.includes('blue belt, working toward purple'));
 assert(start.includes('spotting the holes in my own case'));
 await a.go('about');
 const about=a.page();
 assert(about.includes('What the belts mean') && about.includes('jiu-jitsu') && about.includes('Working toward purple'));
 assert(!/Brice|Frillici/.test(about));
 await a.go('home');
}
(async()=>{let {page,go,choose,run,el}=boot();
await verifyIntro(boot());
snapshots.push(page());
for(let d of ['library','outline','progress','prompts','privacy','about','principle']){await go(d);snapshots.push(page())}
assert(page().includes('download="The-Informed-Assertion-Principle.pdf"'));
assert.deepEqual(Buffer.from(page().split('base64,')[1].split('"')[0],'base64'),fs.readFileSync('The-Informed-Assertion-Principle.pdf'));
await go('about');assert(!/Brice|Frillici/.test(page()));assert(page().includes('What can be understood here'));
await go('prompts');assert(page().includes('Make the prompts your own'));for(let k=0;k<10;k++){await go('get'+k);assert.equal(el("lastCopy"),run("P["+k+"][2]"));assert(run('P['+k+'][2].length')>500)};let qs=new Set()
for(let i=0;i<10;i++){
 await go('outline');await go('l'+i);
 for(let j=0;j<4;j++){await go('p'+j);assert(page().includes('Sources for this lesson'));snapshots.push(page())}
 await go('quiz');await go('forward');assert(el('error').textContent);
 for(let score of (i===0?[7,8,10]:[10])){
 for(let j=0;j<10;j++){
 assert(page().includes('Question '+(j+1)+' of 10'));assert.equal((page().match(/type="radio"/g)||[]).length,3);
 qs.add(run('C[n].quiz[attempt.i][0]'));choose(j<score?0:1);
 if(i===0&&j===2){await go('q0');await go('q2');assert(page().includes('checked'))}
 snapshots.push(page());await go('forward')}
 assert(page().includes('<h1>'+score+' / 10'));assert.equal((page().match(/class="review"/g)||[]).length,10);
 assert.equal(run('total()'),score>=8?i+1:0);snapshots.push(page());
 if(score<10)await go('retry')
 }}
 assert.equal(qs.size,100);assert(page().includes('All ten lessons passed'));assert.equal(storage.size,1);
 let next=boot();assert.equal(next.run('total()'),10);await next.go('progress');await next.go('reset');assert.equal(boot().run('total()'),0);
 storage.set('sekdek.course.v2','["<script>"]');assert.equal(boot().run('total()'),0);assert(!boot(true).run('persist'));
 if(process.argv.includes('--export'))fs.writeFileSync('snapshots.json',JSON.stringify(snapshots));
 if(process.argv.includes('--pieces'))for(let i=1;i<=10;i++){
 src=fs.readFileSync('lessons/SEKDEK-'+String(i).padStart(2,'0')+'.html','utf8');
 script=src.split('<script>')[1].split('</script>')[0];
 assert(src.includes('sha256-'+crypto.createHash('sha256').update(script).digest('base64')));
 const a=boot();await verifyIntro(a);assert.equal(a.run('C.length'),1);assert.equal(a.run('solo'),i);
 await a.go('l0');await a.go('p3');assert.equal(a.page().includes('download="Practice-export.pdf"'),i===2);await a.go('quiz');
 for(let j=0;j<10;j++){a.choose(0);await a.go('forward')}
 assert(a.page().includes('Lesson complete'));await a.go('progress');assert.equal(a.run('total()'),1)
 }
 console.log('PASS: 100 distinct questions, 40 lesson views, 7/8/10 boundaries, retry, review, persistence, reset, malformed/blocked storage, script and CSS hashes, static network checks.')
})().catch(e=>{console.error(e);process.exitCode=1})
