"""After finishing: start a new thing or keep going with the same one."""
import asyncio,datetime
from playwright.async_api import async_playwright
O='/home/claude/one/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    def ck(n,r):print('PASS' if r else 'FAIL',n)
    for lang,w,h in(('en',390,844),('ar',390,844),('en',851,393),('ar',851,393),('en',320,600)):
        c=await b.new_context(reduced_motion='reduce',viewport={'width':w,'height':h},timezone_id='Africa/Cairo',has_touch=True,is_mobile=True,offline=True);q=await c.new_page();E=[];q.on('pageerror',lambda e:E.append(str(e)))
        await q.add_init_script("if(!localStorage['oneThing.v1'])localStorage['oneThing.v1']=JSON.stringify({lang:'%s'})"%lang)
        await q.clock.install(time=datetime.datetime.fromisoformat('2026-12-22T09:00:00+02:00'));await q.goto('file://'+O+'index.html')
        S=lambda:q.evaluate("JSON.parse(localStorage['oneThing.v1'])");n=f'{lang} {w}: '
        await q.fill('#thing','Data Mining');await q.tap('#pick .go');await q.tap('#run');await q.clock.run_for(600000);await q.tap('#run');await q.tap('#done')
        ck(n+'both buttons on screen',await q.evaluate("['fresh','undo'].every(i=>{const r=document.getElementById(i).getBoundingClientRect();return r.width>60&&r.left>=0&&r.right<=innerWidth&&r.bottom<=innerHeight})&&document.documentElement.scrollWidth<=innerWidth"))
        await q.screenshot(path=O+f'fin-{lang}-{w}.png');await q.tap('#undo');ck(n+'keep going',await q.is_visible('#work') and await q.inner_text('#name')=='Data Mining' and '10' in await q.inner_text('#spent'));await q.tap('#done')
        await q.tap('#fresh');ck(n+'new thing is empty',await q.is_visible('#pick') and await q.input_value('#thing')=='');await q.screenshot(path=O+f'new-{lang}-{w}.png')
        await q.reload();await q.tap('#keep');ck(n+'way back',await q.inner_text('#name')=='Data Mining' and '10' in await q.inner_text('#spent') and (await S())['sec']==600)
        await q.tap('#done');await q.tap('#fresh');await q.fill('#thing','Stroke');await q.tap('#pick .go');ck(n+'starts at zero',await q.inner_text('#name')=='Stroke' and (await S())['sec']==0);await q.tap('#run');await q.clock.run_for(120000);await q.tap('#run');await q.tap('#done')
        L=(await S())['log']['2026-12-22'];ck(n+'both in history',sorted((x['t'],x['sec'],x['done']) for x in L)==[('Data Mining',600,True),('Stroke',120,True)])
        await q.tap('#fresh');await q.clock.set_system_time(datetime.datetime.fromisoformat('2026-12-23T09:00:00+02:00'));await q.reload();ck(n+'next day is clean',not await q.is_visible('#keep') and await q.is_visible('#pick'));ck(n+'no errors',not E)
    await b.close()
asyncio.run(main())
