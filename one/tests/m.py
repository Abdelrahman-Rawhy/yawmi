import asyncio,json
from playwright.async_api import async_playwright
O='/home/claude/one/'
REC="""()=>{self.F=[];const vis=e=>e&&e.getClientRects().length>0;const f=()=>{const d=[...document.querySelectorAll('.disc')].filter(vis),r=d[0]&&d[0].getBoundingClientRect();const run=document.querySelector('#run');const lit=['pick','work','fin','past'].filter(i=>vis(document.getElementById(i)));F.push([Math.round(performance.now()),lit.join('+'),r?[r.x,r.y,r.width].map(v=>+v.toFixed(1)):null,vis(run)?+run.getBoundingClientRect().x.toFixed(1):null]);if(!self.ST)requestAnimationFrame(f)};self.ST=0;f()}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for vp in[(390,844),(360,640),(844,390)]:
     for lang in['en','ar']:
      c=await b.new_context(viewport={'width':vp[0],'height':vp[1]},timezone_id='Africa/Cairo',is_mobile=True,has_touch=True,device_scale_factor=2);g=await c.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)))
      await g.route('https://**',lambda x:x.abort());await g.goto('file://'+O+'index.html');await g.wait_for_timeout(400)
      if lang=='ar':await g.evaluate("document.getElementById('lang').click()");await g.wait_for_timeout(300)
      async def act(n,a,shot=None):
        await g.evaluate(REC);await a();await g.wait_for_timeout(700);F=await g.evaluate("()=>{self.ST=1;return F}")
        two=[f for f in F if '+' in f[1] or not f[1]];J=0;prev=None
        for f in F:
          if f[2] and prev:J=max(J,max(abs(f[2][i]-prev[i]) for i in range(3)))
          prev=f[2]
        R=[f[3] for f in F if f[3] is not None];jr=max([abs(x-y) for x,y in zip(R,R[1:])] or [0])
        print(vp,lang,n,'| two screens at once:',len(two),'| biggest disc step px:',round(J,1),'| start-button step:',round(jr,1),'| disc',F[0][2],'->',F[-1][2])
        if shot:await g.screenshot(path=O+f'm_{shot}_{vp[0]}_{lang}.png')
      await g.fill('#thing','Data Mining presentation')
      await act('pick>work',lambda:g.tap('#pick .go') ,'work')
      await act('start',lambda:g.tap('#run'),'run')
      await act('pause',lambda:g.tap('#run'),'paused')
      await act('history',lambda:g.tap('#hist'),'hist')
      await act('back',lambda:g.tap('#hist'))
      await act('done',lambda:g.tap('#done'),'fin')
      print('errors',E);await c.close()
asyncio.run(main())
