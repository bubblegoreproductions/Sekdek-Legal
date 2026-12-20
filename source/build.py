import hashlib,base64,json,random,html,re,zipfile
from pathlib import Path
from resources import r
def read(f):return Path(f).read_text()
lessons=read('lessons.txt')
prompts=[]
for block in read('prompts.txt').split('#')[1:]:
 head,body=block.strip().split('\n',1)
 prompts.append([*head.split('|'),body])
extras={}
for block in read('extras.txt').split('#')[1:]:
 head,*ps=block.strip().splitlines()
 key,label,title=head.split('|')
 extras[key]=[label,title,*ps]
cases=read('labs.txt').strip().splitlines()
qs=read('quiz.txt').strip().splitlines()
figs=[
('Before the first filing','Start|Save evidence','Request|Ask in writing','Follow up|Identify gaps','If stalled|Check the forum'),
('One PDF, in order','Letter|Pages 1–2','Index|Page 3','A + B|Pages 4–8','C + D|Pages 9–11'),
('Test the timeline','Offer received|Day 01','Contract ends|Day 03','Terms revised|Day 08','Release signed|Day 12'),
('Claimed items  /  $8,500','Treatment|6400','Wage loss|1850','Travel|250'),
('The paper trail','First request|Save packet','No response|Check receipt','Still missing|Name the gap','Next step|Verify deadline'),
('Net proceeds  /  example','Self • $36k gross|30000','Fee • $36k gross|18000','Fee • $54k gross|30000'),
('Track these separately','Portal|Submitted','Clerk|Accepted','Defendant|Served','Proof|Recorded'),
('Default LCR 7  /  judicial days','Moving papers|−9 days','Response|−4 days','Strict reply|−2 days','Consideration|Day 0'),
('Cost of another round','Additional gain|1500','New costs|3000','Net change|-1500'),
('Proof of closure','Terms|Signed copy','Money|Cleared funds','Correction|Updated ledger','Filed case|Docket check')]
def fig(i):
 name,*rows=figs[i]
 body=''
 for j,row in enumerate(rows):
  k,v=row.split('|')
  y=32+j*47
  if i in [3,5,8]:
   n=int(v)
   amt=('$' if n>=0 else '−$')+f'{abs(n):,}'
   w=abs(n)/[6400,30000,3000][[3,5,8].index(i)]*308
   body+=f'<text x="0" y="{y}">{k}</text><text x="310" y="{y}" text-anchor="end">{amt}</text><rect x="0" y="{y+9}" width="308" height="6" fill="#ded9cd"/><rect x="0" y="{y+9}" width="{w}" height="6" fill="{("#903e32" if n<0 or not j else "#355950")}"/>'
  else:
   body+=f'<path d="M0 {y+15}h310" stroke="#c6c2b6"/><text x="1" y="{y}" fill="#894338" font-size="11">0{j+1}</text><text x="28" y="{y}">{k}</text><text text-anchor="end" x="309" y="{y}" font-weight="bold">{v}</text>'
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 310 {168 if len(rows)==3 else 196}" role="img" aria-label="{name}" fill="#182923" font-family="Arial, sans-serif" font-size="14"><title>{name}</title>{body}</svg>'
course=[]
for i,l in enumerate(lessons.split('#')[1:]):
 a=l.strip().splitlines()
 t,d,o,links=a[0].split('|')
 units=[]
 for s in a[2:]:
  if s[0]=='@':units.append([s[1:],[]])
  elif s[0]=='!':case=s[1:].split('|')
  elif s[0]=='?':prompt=s[1:]
  elif s[0]=='+':task=s[1:]
  elif s[0]=='=':sheet=s[1:].split(' / ')
  else:units[-1][-1].append(s)
 lab=cases[i].split('|')
 keys=list(dict.fromkeys((links+' '+lab.pop()).split()))
 quiz=[]
 for j,q in enumerate(qs[i*10:i*10+10]):
  question,right,b,c,why=q.split('|')
  quiz.append([question,[right,b,c],why])
 assert len(units)==3 and len(quiz)==10
 course.append(dict(spec=read("specimens.txt").strip().splitlines()[i].split("|"),t=t,d=d,o=o,intro=a[1],u=units,case=case,prompt=prompt,task=task,sheet=sheet,lab=lab,refs=keys,quiz=quiz,fig=fig(i),figtitle=figs[i][0]))
assert len(course)==10 and len(qs)==100
r={k:v for k,v in r.items() if any(k in x['refs'] for x in course) or k in 'art plain pl faretta fedlaw gr24 upl help clark spell cr8 gr31 cr26 wac'.split()}
def engrave():
 b=['<svg viewBox="0 0 408 358" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Ten offset sheets forming a stepped architectural drawing"><title>Ten leaves, ten lessons</title>']
 for i in range(10):
  x=17+i*7;y=204-i*18
  b.append(f'<path d="M{x} {y}l199 -43 110 104 -199 44z" fill="{("#e5dfcc" if i==9 else "#192e2a")}" stroke="#d3cbb4" stroke-width="1.2"/>')
  if i==9:
   for j in range(34):
    b.append(f'<path d="M{x+7+j*2.76} {y+6+j*2.63}l174 -38" stroke="#23413a" stroke-width=".75"/>')
   b.append(f'<path d="M{x+102} {y+97}l20 -4 0 51 -10 -6 -10 12z" fill="#b2563f"/>')
 return ''.join(b)+'</svg>'
def h(s):return base64.b64encode(hashlib.sha256(s.encode()).digest()).decode()
def htmlfile(items,unit=0):
 js='const solo='+str(unit)+', EX='+json.dumps(extras,ensure_ascii=False)+', P='+json.dumps(prompts,ensure_ascii=False)+', C='+json.dumps(items,ensure_ascii=False)+', R='+json.dumps(r,ensure_ascii=False)+';\n'+read('app.js')
 css=read('design.css')
 out=read('shell.html').replace('STYLEHASH',h(css)).replace('JSHASH',h(js)).replace('INSERTCSS',css).replace('INSERTJS',js).replace('INSERTART',engrave())
 if unit in (0,2):
  for kind in ('export','corrected'):
   data=base64.b64encode(Path('Practice-'+kind+'.pdf').read_bytes()).decode()
   out=out.replace('</main>',f'</main><template id="pdf-{kind}"><a class="secondary" href="data:application/pdf;base64,{data}" download="Practice-{kind}.pdf">'+('Get the first PDF' if kind=='export' else 'Get the corrected PDF')+'</a></template>')
 paper='The-Informed-Assertion-Principle.pdf'
 encoded=base64.b64encode(Path(paper).read_bytes()).decode()
 out=out.replace('</main>',f'</main><template id="memo-download"><a class="primary" download="{paper}" href="data:application/pdf;base64,{encoded}">Download the full PDF ↓</a></template>')
 return out
from verification import register

def web():
 # Keep self-contained edition exports intact. Serve the original PDF bytes on demand.
 site=Path('../docs')
 site.mkdir(exist_ok=True)
 Path('../LEGAL_VERIFICATION.md').write_text(register(course,extras))
 page=htmlfile(course)
 for pdf in Path('.').glob('*.pdf'):
  raw=pdf.read_bytes()
  embedded='data:application/pdf;base64,'+base64.b64encode(raw).decode()
  assert page.count(embedded)==1
  page=page.replace(embedded,pdf.name)
  (site/pdf.name).write_bytes(raw)
 (site/'index.html').write_text(page)

def export():
 web()
 Path('lessons').mkdir(exist_ok=True)
 for i,item in enumerate(course,1):
  Path(f'lessons/SEKDEK-{i:02}.html').write_text(htmlfile([item],i))
 Path('SEKDEK-Legal-v4.html').write_text(htmlfile(course))
 md=['# SEKDEK LEGAL   /   THE ART OF AI PRO SE LITIGATION','Fourth edition · Washington civil practice · 19 December 2026','General education for self-represented adults. Fictional examples. No legal services. No guarantees. Check current rules, orders and individual deadlines.','## Course outline']
 for i,x in enumerate(course):
  md+=['### %02d   %s'%(i+1,x['t']),x['d'],' • '.join(z[0] for z in x['u']),f"Practice file — {x['lab'][0]}. Output — {x['o']}. Assessment — 10 questions, 8 required."]
 md+=['## Before you go to court', 'I’m not a lawyer. I asked AI to give me an honest answer. If defending myself in civil cases were jiu-jitsu, what belt would I be? It put me at blue belt, working toward purple. That’s probably giving me too much credit, but who cares.', 'Here’s what that means to me. When an adjuster says, “That’s our final offer,” I know enough to stay calm and ask how they came up with that number. Working toward purple means getting better at spotting the holes in my own case before their lawyer does.', 'I learned a lot of this between jobs and on lunch breaks. The advantage I can demonstrate is how quickly I can find the page, check the rule and take the heat out of a response. A person can learn those skills. The outcome still depends on the law, the facts, the proof and the risks.']
 for i,x in enumerate(course):
  md+=['## %02d   %s'%(i+1,x['t']),x['intro']]
  if i==1:md+=['Practice files in the studio archive — practice/Practice-export.pdf and practice/Practice-corrected.pdf. In the website, open Lesson 02, Practice.']
  for t,ps in x['u']:md+=['### '+t,*ps]
  md+=['### '+x['case'][0],x['case'][1],'### '+x['lab'][0],*x['lab'][1:],'### Fictional practice materials',*x['spec'][:-1],'### Compare your answer',x['spec'][-1],'### Reusable prompt',x['prompt'],'### '+x['o'],x['task'],' / '.join(x['sheet']),'### Verify the sources','\n'.join('- [%s](%s)'%r[k] for k in x['refs'])]
 md+=['## Prompts','### Make the prompts your own',*['These prompts are general guides. Keep telling the AI what you want and how you want it done. Try “Keep the dates in order. Put the source page beside each fact. Give me the unanswered questions first.” When something works, save that version and refine it as your workflow changes.', 'If it helps, paste the prompt by itself into another large language model (LLM) and ask, “How would you improve these instructions? Add detail where it helps and flag anything unclear.” Leave private case details out. Keep the edits that work for you.', 'This isn’t a course on LLMs. Do your homework on the tools you use, what they keep and where they get things wrong.'],'### Start one project per matter','Use the first block as project instructions. Use the rest as individual tasks. For consequential drafts, alternate the two review prompts and verify all sources yourself.']
 for i,(name,desc,body) in enumerate(prompts):md+=['### %02d   %s'%(i+1,name),desc,body]
 for label,title,*ps in extras.values():
  md+=['## '+label+' — '+title]
  for t in ps:
   if t=='!artWithPaper':t='!art'
   md.append('### '+t[1:] if t.startswith('@') else ('\n'.join('- [%s](%s)'%r[k] for k in t[1:].split(' ')) if t.startswith('!') else t.lstrip('~')))
  if title=='The Informed-Assertion Principle':md.append('[Download the full PDF](source/The-Informed-Assertion-Principle.pdf) · Also available from the course menu.')
 Path('SEKDEK-Course-v4.md').write_text('\n\n'.join(md))
 with zipfile.ZipFile('SEKDEK-Studio-v4.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
  for f in ['SEKDEK-Course-v4.md','SEKDEK-Legal-v4.html','Codex-handoff-v4.md']:z.write(f)
  for i,item in enumerate(course):z.writestr(f'lessons/SEKDEK-{i+1:02}.html',htmlfile([item],i+1))
  for f in ('Practice-export.pdf','Practice-corrected.pdf'):
   z.write(f,'practice/'+f)
   z.write(f,'source/'+f)
  z.write('The-Informed-Assertion-Principle.pdf','source/The-Informed-Assertion-Principle.pdf')
  z.write('packet.py','source/packet.py')
  z.writestr('site/index.html',htmlfile(course))
  z.writestr('course.json',json.dumps({'lessons':course,'sources':r,'prompts':prompts,'extras':extras},ensure_ascii=False,indent=2))
  for i,x in enumerate(course):z.writestr(f'figures/plate-{i+1:02}.svg',x['fig'])
  z.writestr('figures/cover.svg',engrave())
  for f in ['resources.py','verification.py','deadlines.md','build.py','app.js','design.css','shell.html','quiz.txt','labs.txt','specimens.txt','test.cjs','prompts.txt','extras.txt','Codex-handoff-v4.md']:z.write(f,'source/'+f)
  z.writestr('source/lessons.txt',read('lessons.txt'))
if __name__=='__main__':export()
