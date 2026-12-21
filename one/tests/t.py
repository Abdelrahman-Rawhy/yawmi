import asyncio,datetime
from playwright.async_api import async_playwright
O='/home/claude/one/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(reduced_motion='reduce',viewport={'width':390,'height':844},timezone_id='Africa/Cairo',has_touch=True,is_mobile=True);pg=await c.new_page();E=[];pg.on('pageerror',lambda e:E.append(str(e)))
    await pg.clock.install(time=datetime.datetime.fromisoformat('2026-12-21T10:00:00+02:00'))
    await pg.goto('file://'+O+'index.html');J=pg.evaluate
    def ck(n,r):print('PASS' if r else 'FAIL',n)
    print(await J("oneT.prayers(new Date()).map(x=>x.n+' '+oneT.hhmm(x.at)).join(', ')"),await J("oneT.prayers(new Date(2026,6,14)).map(x=>oneT.hhmm(x.at)).join(', ')"))
    await pg.screenshot(path=O+'1.png')
    await pg.tap('text=This is it');ck('empty refused',await pg.is_visible('#pick'))
    await pg.fill('#thing','Data Mining presentation');await pg.reload();ck('draft kept',await pg.input_value('#thing')=='Data Mining presentation')
    await pg.tap('text=This is it');await pg.screenshot(path=O+'2.png')
    await pg.tap('#run');await pg.clock.run_for(600000);print(await pg.inner_text('#clock'),await pg.inner_text('#spent'),await J("localStorage['oneThing.v1']+Date.now()"));ck('15 left',(await pg.inner_text('#clock')) in('15:00','14:59'));ck('10 min',(await pg.inner_text('#spent')).startswith('10 min'))
    await pg.fill('#idea','<b>reply to Ali</b>');await pg.tap('#park button');ck('parked',await J("JSON.parse(localStorage['oneThing.v1']).ideas.length")==1)
    await pg.reload();ck('running after reload',await pg.inner_text('#run')=='Pause')
    await pg.tap('#run');await pg.clock.run_for(300000);ck('pause holds',(await pg.inner_text('#spent')).startswith('10 min'));await pg.tap('#run');await pg.screenshot(path=O+'3.png')
    await pg.clock.run_for(16*60000);ck('session end',await pg.inner_text('#run')=='Start' and '25 min' in await pg.inner_text('#spent') and 'Session done' in await pg.inner_text('#parkN'))
    await pg.clock.set_system_time(datetime.datetime.fromisoformat('2026-12-21T11:50:00+02:00'));await pg.tap('#run');await pg.clock.run_for(6*60000);ck('paused for Dhuhr',await pg.is_visible('#pray') and await pg.inner_text('#run')=='Continue');await pg.screenshot(path=O+'4.png')
    await pg.tap('#prayed');ck('banner gone',not await pg.is_visible('#pray'));await pg.tap('#run');await pg.clock.run_for(120000);ck('goes on after prayer',await pg.inner_text('#run')=='Pause');await pg.tap('#run')
    await pg.tap('#change');ck('change locked',await pg.is_disabled('#sw'));await pg.screenshot(path=O+'5.png');await pg.clock.run_for(12000);ck('then open',await pg.is_enabled('#sw'));await pg.tap('#stay')
    await pg.clock.set_system_time(datetime.datetime.fromisoformat('2026-12-22T09:00:00+02:00'));await pg.clock.run_for(2000);ck('next day asks',await pg.is_visible('#keep'));await pg.tap('#keep');ck('continue',await pg.is_visible('#work'))
    await pg.tap('#done');ck('done, thoughts as text',await pg.inner_text('#ideas li')=='<b>reply to Ali</b>');await pg.screenshot(path=O+'6.png',full_page=True)
    ck('overflow',await J("document.documentElement.scrollWidth<=innerWidth"));await pg.set_viewport_size({'width':340,'height':620});await pg.tap('#undo');await J("0");ck('small',await J("document.documentElement.scrollWidth<=innerWidth"));await J("document.documentElement.dataset.theme='light'");await pg.screenshot(path=O+'7.png')
    # Arabic, starting from data saved by the first version
    q=await c.new_page();q.on('pageerror',lambda e:E.append('AR '+str(e)));await q.clock.install(time=datetime.datetime.fromisoformat('2026-12-22T11:50:00+02:00'));await q.goto('file://'+O+'index.html')
    await q.evaluate("localStorage['oneThing.v1']=JSON.stringify({len:25,ideas:['a','b','c'],pr:{},sec:4000,thing:'Data Mining presentation',day:'2026-12-22',done:false,msg:'Session done.'})");await q.reload()
    ck('old data loads',await q.inner_text('#name')=='Data Mining presentation' and await q.evaluate("document.documentElement.lang")=='en')
    await q.evaluate("document.getElementById('lang').click()");ck('arabic',await q.evaluate("document.documentElement.dir")=='rtl' and await q.inner_text('#run')=='ابدأ' and '3 أفكار' in await q.inner_text('#parkN'));await q.screenshot(path=O+'a1.png')
    await q.reload();ck('language kept',await q.inner_text('#done')=='خلصتها')
    await q.tap('#run');await q.clock.run_for(7*60000);ck('dhuhr ar','الظهر' in await q.inner_text('#prayT'));await q.screenshot(path=O+'a2.png');await q.tap('#prayed')
    await q.tap('#change');await q.screenshot(path=O+'a3.png');await q.clock.run_for(12000);await q.tap('#sw');ck('back to pick',await q.is_visible('#pick'));await q.screenshot(path=O+'a6.png');await q.fill('#thing','أخلص البريزنتيشن');await q.tap('#pick .go');ck('language after new thing',await q.inner_text('#run')=='ابدأ')
    ck('no English left',not await q.evaluate("[...document.querySelectorAll('main *,dialog *')].filter(e=>!e.children.length&&e.id!=='lang'&&/[A-Za-z]{2}/.test(e.textContent)).map(e=>e.textContent).join()"))
    await q.tap('#done');await q.screenshot(path=O+'a4.png');await q.set_viewport_size({'width':340,'height':640});ck('small ar',await q.evaluate("document.documentElement.scrollWidth<=innerWidth"));await q.tap('#undo');await q.screenshot(path=O+'a5.png')
    print(E);await b.close()
asyncio.run(main())
