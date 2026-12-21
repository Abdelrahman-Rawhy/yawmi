"""Whole-app motion check: taps through every screen and samples every visible element on every frame.
JUMP = most of a move happens in one frame. POP / GONE = fully appears or disappears in one frame."""
import asyncio,json,sys
from playwright.async_api import async_playwright
O='/home/claude/one/';exec(open(O+'t4.py').read().split('async def main')[0])
F=sys.argv[1] if len(sys.argv)>1 else '/home/claude/yawmi/one/www/app.html'
REC="""()=>{self.A=[];self.go=1;const ids=new Map();let n=0;const name=e=>{if(e.matches('.disc'))return'disc';if(!ids.has(e))ids.set(e,(e.id||e.className&&typeof e.className==='string'&&e.className||e.tagName)+'#'+(n++));return ids.get(e)};
const op=e=>{let o=1;for(;e&&e!==document.documentElement;e=e.parentElement){const c=getComputedStyle(e);if(c.visibility==='hidden'&&o===1)return 0;o*=+c.opacity}return o};
const g=()=>{const m={};for(const e of document.querySelectorAll('.disc,body>*:not(main):not(dialog),main button,main input,main h1,main h2,main p,main small,#clock,header span,.dot,.week span,.nums div,dialog[open]')){const r=e.getBoundingClientRect();if(!r.width||r.top<45&&!e.matches('.disc')||r.bottom>innerHeight-30)continue;const o=op(e);if(o>.02)m[name(e)]=[r.x+r.width/2,r.y+r.height/2,r.width,o]}A.push([performance.now(),m]);if(go)requestAnimationFrame(g)};g()}"""
def judge(A):
  out=[];names=set(k for _,m in A for k in m)
  ok=[y[0]-x[0]<34 for x,y in zip(A,A[1:])]
  for k in names:
    T=[m.get(k) for _,m in A]
    for i in(0,1,2):
      v=[x[i] for x in T if x];  
      if len(v)<3:continue
      tot=max(v)-min(v);st=[abs(b[i]-a[i]) for j,(a,b) in enumerate(zip(T,T[1:])) if a and b and min(a[3],b[3])>.25 and ok[j]]
      if tot>=5 and st and max(st)>.6*tot:out.append(f'JUMP {k} {"xyw"[i]} {max(st):.0f}px')
    o=[x[3] if x else 0 for x in T]
    for j,(a,b) in enumerate(zip(o,o[1:])):
      if not ok[j]:continue
      if a<.05 and b>.6:out.append(f'POP {k}')
      if a>.6 and b<.05:out.append(f'GONE {k}')
  ts=[t for t,_ in A];return sorted(set(out)),max(b-a for a,b in zip(ts,ts[1:]))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();N=0
    for l in('ar','en'):
      c=await b.new_context(viewport={'width':360,'height':784},timezone_id='Africa/Cairo',is_mobile=True,has_touch=True);q=await c.new_page();E=[];q.on('pageerror',lambda e:E.append(str(e)));await q.add_init_script(CAPJ+";localStorage.perm='granted'")
      await q.clock.install(time='2026-12-21T16:00:00+02:00');await q.goto('file://'+F)
      await q.evaluate("l=>localStorage['oneThing.v1']=JSON.stringify({lang:l,len:15,rem:{p:true,d:true},loc:{lat:30,lng:31.2,cc:'EG',nm:{ar:'القاهرة',en:'Cairo'},name:'Cairo',nl:l,at:Date.now()}})",l);await q.reload();await q.wait_for_timeout(600)
      await q.evaluate("(()=>{const s=document.documentElement.style;s.setProperty('--safe-area-inset-top','30px');s.setProperty('--safe-area-inset-bottom','24px')})()");await q.wait_for_timeout(400)
      async def kb(on):
        await q.evaluate("v=>document.documentElement.style.setProperty('--safe-area-inset-bottom',v+'px')",0 if on else 24);await q.wait_for_timeout(20);await q.set_viewport_size({'width':360,'height':447 if on else 784})
      async def step(n,*acts,wait=750):
        nonlocal N
        await q.evaluate("document.querySelector('main').getBoundingClientRect().height>innerHeight&&document.body.classList.contains('seeing')&&scrollTo(0,9999)");await q.wait_for_timeout(60);await q.evaluate(REC)
        for a in acts:await a() if callable(a) else await q.tap(a)
        await q.wait_for_timeout(wait);A=await q.evaluate("(go=0,A)");r,slow=judge(A);N+=len(r);print(('ok  ' if not r else 'BAD ')+l,n,r)
      op=lambda:kb(1);cl=lambda:kb(0);w=lambda:q.wait_for_timeout(180);fill=lambda i,t:(lambda:q.fill(i,t))
      await step('open settings','#gear');await step('switch off','#remD');await step('switch on','#remD');await step('open clock','#remT');await step('cancel clock','#tpNo');await step('language','#lang');await step('language back','#lang');await step('back home','#hist')
      await step('history','#hist');await step('back','#hist')
      await step('type','#thing',w,op);await step('close','%s'%'' or (lambda:kb(0)));await step('type again','#thing',w,op);await q.fill('#thing','Test');await step('choose',lambda:q.press('#thing','Enter'),cl,wait=950)
      await step('length','#len button:nth-child(2)');await step('start','#run');await step('park box','#idea',w,op);await q.fill('#idea','bla');await step('park box closes',cl);await step('park it','#park button');await step('pause','#run')
      await step('history from work','#hist');await step('back to work','#hist');await step('settings from work','#gear');await step('back to work 2','#hist')
      await q.clock.set_system_time('2026-12-21T17:00:01+02:00');await step('prayer time comes');await step('I prayed','#prayed')
      await step('done','#done');await step('undo','#undo');await step('change opens','#change');await step('stay','#stay');await step('continue','#run');await step('pause 2','#run');await q.tap('#change');await q.clock.run_for(11000);await q.wait_for_timeout(300)
      await step('change it','#sw',w,w,op,wait=950);await step('close after change',cl);print(E);await c.close()
    print('total',N);await b.close()
asyncio.run(main())
