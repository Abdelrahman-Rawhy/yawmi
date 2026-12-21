import asyncio
from playwright.async_api import async_playwright
O='/home/claude/one/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':393,'height':851},timezone_id='Africa/Cairo',has_touch=True,is_mobile=True,locale='ar-EG');q=await c.new_page();E=[];q.on('pageerror',lambda e:E.append(str(e)))
    def ck(n,r):print('PASS' if r is True else 'FAIL',n,'' if r is True else r)
    await q.route('https://fonts*/**',lambda r:r.abort());await q.goto('file://'+O+'index.html');await q.wait_for_timeout(500)
    R="(()=>{const r=document.querySelector('.stage:not([hidden]) .disc').getBoundingClientRect();return[r.x,r.y,r.width,r.height].map(Math.round)})()"
    async def circle(n):
      r=await q.evaluate(R);v=q.viewport_size;ck(n+' '+str(r),abs(r[2]-r[3])<=1 and r[0]>=0 and r[1]>=0 and r[1]+r[3]<=v['height']+1 or r)
    async def clip(n):
      ck(n+': no cut text',await q.evaluate("(()=>{const D=document.querySelector('.stage:not([hidden]) .disc'),h=D.querySelector('h1');return h.scrollHeight<=h.clientHeight+2&&document.documentElement.scrollWidth<=innerWidth})()"))
    await circle('portrait');a=await q.evaluate(R);await q.tap('#thing');await q.set_viewport_size({'width':393,'height':487})
    pos=[]
    for i in range(12):pos.append((await q.evaluate(R))[1:3]);await q.wait_for_timeout(28)
    print('   moves:',pos);ck('glides, more than 4 steps',len(set(map(tuple,pos)))>4);await q.wait_for_timeout(300);await circle('keyboard');ck('button above the keyboard',await q.evaluate("document.querySelector('#pick .go').getBoundingClientRect().bottom<=innerHeight"));ck('page did not scroll',await q.evaluate('scrollY')==0);await q.screenshot(path=O+'s1.png')
    await q.fill('#thing','أخلص الموديل بتاع الداتا');await q.set_viewport_size({'width':393,'height':851});await q.wait_for_timeout(500);ck('back to the same place',await q.evaluate(R)==a);ck('line resets',await q.evaluate("document.activeElement.id!=='thing'"))
    for w,h in((851,393),(780,360),(640,320)):
      await q.set_viewport_size({'width':w,'height':h});await q.wait_for_timeout(400);await circle(f'{w}x{h}');await clip(f'{w}x{h}')
    await q.set_viewport_size({'width':851,'height':393});await q.wait_for_timeout(300);await q.screenshot(path=O+'s2.png')
    await q.set_viewport_size({'width':393,'height':851});await q.wait_for_timeout(300);ck('turned back',await q.evaluate(R)==a)
    await q.tap('#pick .go');await q.wait_for_timeout(500);x=await q.evaluate(R);await q.tap('#run');await q.wait_for_timeout(500);ck('start does not move the circle',await q.evaluate(R)==x or [x,await q.evaluate(R)]);await q.screenshot(path=O+'s3.png');ck('done hidden',not await q.is_visible('#done'))
    await q.set_viewport_size({'width':851,'height':393});await q.wait_for_timeout(400);await circle('running, turned');await clip('running');await q.screenshot(path=O+'s4.png')
    await q.set_viewport_size({'width':393,'height':851});await q.tap('#idea');await q.set_viewport_size({'width':393,'height':487});await q.wait_for_timeout(500);ck('park box above the keyboard',await q.evaluate("(()=>{const r=document.getElementById('idea').getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight})()"));await q.screenshot(path=O+'s5.png');await q.set_viewport_size({'width':393,'height':851});await q.wait_for_timeout(400)
    await q.tap('#run');await q.wait_for_timeout(400);await q.set_viewport_size({'width':780,'height':360});await q.wait_for_timeout(400);await circle('paused, turned');await q.screenshot(path=O+'s6.png');await q.evaluate("document.getElementById('hist').click()");await q.wait_for_timeout(500);ck('history turned',await q.evaluate("document.documentElement.scrollWidth<=innerWidth&&document.getElementById('past').offsetWidth>400"))
    print(E);await b.close()
asyncio.run(main())
