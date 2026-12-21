"""Keyboard shake: like Android, the bottom bar's space (--safe-area-inset-bottom) changes a moment before or after the window's size. The circle must move one way only, with no jump."""
import asyncio,sys
from playwright.async_api import async_playwright
F=sys.argv[1] if len(sys.argv)>1 else '/home/claude/yawmi/one/www/app.html'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();bad=0
    for order in('space first','size first'):
     for bar in(48,16):
      c=await b.new_context(viewport={'width':360,'height':784},timezone_id='Africa/Cairo',locale='ar-EG',is_mobile=True,has_touch=True);q=await c.new_page();await q.goto('file://'+F)
      IN=lambda v:q.evaluate("v=>{const s=document.documentElement.style;s.setProperty('--safe-area-inset-top','30px');s.setProperty('--safe-area-inset-bottom',v+'px')}",v)
      await q.evaluate("localStorage['oneThing.v1']=JSON.stringify({lang:'ar',len:15})");await q.reload();await IN(bar);await q.wait_for_timeout(500)
      async def kb(on):
        h={'width':360,'height':447 if on else 784};a=lambda:IN(0 if on else bar);z=lambda:q.set_viewport_size(h)
        for f in((a,z) if order=='space first' else (z,a)):
          await f();await q.wait_for_timeout(35)
      REC="()=>{self.P=[];self.go=1;const g=()=>{const d=[...document.querySelectorAll('.disc')].find(e=>e.getClientRects().length),r=d.getBoundingClientRect();P.push([r.y,r.width]);if(go)requestAnimationFrame(g)};g()}"
      async def rec(n,act):
        nonlocal bad
        await q.evaluate(REC);await act();await q.wait_for_timeout(650);P=await q.evaluate("(go=0,P)");out=[]
        for i,k in((0,'y'),(1,'size')):
          v=[x[i] for x in P];d=1 if v[-1]>=v[0] else -1;back=0;top=v[0]
          for x in v:
            top=max(top,x*d) if x is not v[0] else x*d;back=max(back,top-x*d)
          out.append((k,round(v[0]),round(v[-1]),'wrong way %.1f'%back));bad+=back>1.5
        print('FAIL' if any(float(o[3].split()[-1])>1.5 for o in out) else 'PASS',f'{order}, bar {bar}: {n}',out)
      async def open_(sel):
        await q.tap(sel);await q.wait_for_timeout(190);await kb(1)
      for i in(1,2,3):
        await rec(f'thing open {i}',lambda:open_('#thing'));await rec(f'thing close {i}',lambda:kb(0))
      await open_('#thing');await q.fill('#thing','Test');await q.press('#thing','Enter');await kb(0);await q.wait_for_timeout(900)
      for i in(1,2):
        await rec(f'idea open {i}',lambda:open_('#idea'));await rec(f'idea close {i}',lambda:kb(0))
      await c.close()
    print('bad:',bad);await b.close()
asyncio.run(main())
