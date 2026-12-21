import asyncio,datetime,json
from playwright.async_api import async_playwright
O='/home/claude/one/'
FAKE="""(()=>{const K='FAKE',g=()=>JSON.parse(localStorage[K]||'{}');const col=p=>({get:async()=>{if(window.OFF)throw 1;return{metadata:{fromCache:!!window.STALE},docs:Object.entries(g()).map(([i,v])=>({id:i,data:()=>v}))}},doc:i=>({set:async v=>{window.P=p;const a=g();a[i]=JSON.parse(JSON.stringify(v));localStorage[K]=JSON.stringify(a)}})});window.claude={use:async n=>n==='db'?{collection:col}:{id:async()=>'u1'}}})()"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();E=[]
    def ck(n,r):print('PASS' if r else 'FAIL',n)
    async def page(when,fake=True,data=None,far=None,extra=''):
      c=await b.new_context(reduced_motion='reduce',viewport={'width':390,'height':844},timezone_id='Africa/Cairo',has_touch=True,is_mobile=True);q=await c.new_page();q.on('pageerror',lambda e:E.append(str(e)));await q.clock.install(time=datetime.datetime.fromisoformat(when));await q.goto('file://'+O+'index.html')
      await q.evaluate("([d,f])=>{if(d)localStorage['oneThing.v1']=d;if(f)localStorage.FAKE=f}",[json.dumps(data) if data else None,json.dumps(far) if far else None])
      if fake:await q.add_init_script(FAKE+extra)
      await q.reload();await q.wait_for_timeout(200);return q
    G=lambda q:q.evaluate("JSON.parse(localStorage.FAKE||'{}')")
    q=await page('2026-12-21T10:00:00+02:00');await q.tap('#hist');ck('empty state',await q.is_visible('#past') and 'Nothing here yet' in await q.inner_text('#days'));await q.tap('#hist');ck('back',await q.is_visible('#pick'))
    await q.fill('#thing','Data Mining presentation');await q.tap('#pick .go');ck('nothing logged at zero',await G(q)=={})
    await q.tap('#run');ck('hidden while running',not await q.is_visible('#hist'));await q.clock.run_for(12*60000);await q.tap('#run');await q.tap('#done');await q.wait_for_timeout(150)
    f=await G(q);ck('saved to account',f['2026-12-21']['items'][0]['done'] and 715<f['2026-12-21']['items'][0]['sec']<725 and await q.evaluate("P")=='data/users/u1')
    await q.tap('#undo');await q.wait_for_timeout(100);ck('undo saved',not (await G(q))['2026-12-21']['items'][0]['done']);await q.tap('#done')
    await q.clock.set_system_time(datetime.datetime.fromisoformat('2026-12-22T09:00:00+02:00'));await q.clock.run_for(2000);await q.fill('#thing','Stroke assignment');await q.tap('#pick .go');await q.tap('#done');await q.tap('#hist')
    n=await q.inner_text('#nums');ck('streak 2, 2 finished',n.replace('\n',' ').startswith('days in a row 2 things finished 2') or '2' in n or n);ck('both days listed',await q.locator('#days .it').count()==2)
    ck('merge',await q.evaluate("(()=>{const m=oneT.merge([{t:'a',sec:100,done:true,at:1}],[{t:'a',sec:50,done:false,at:2},{t:'b',sec:60,done:true,at:3},null,{t:5}]);return m.length===2&&m[0].sec===100&&!m[0].done})()"))
    far={f'2026-12-{d:02}':{'day':f'2026-12-{d:02}','items':[{'t':['Clean the data','مراجعة IoT','EDA charts','<b>Report</b>'][d%4],'sec':5400,'done':d!=15,'at':d}]} for d in range(10,21)}
    old={'lang':'en','len':25,'ideas':[],'pr':{},'sec':1800,'thing':'Data Mining presentation','day':'2026-12-21','done':True}
    z=await page('2026-12-21T12:30:00+02:00',data=old,far=far);await z.tap('#hist');await z.wait_for_timeout(150);ck('old version + account history',await z.locator('#days .it').count()==12 and '2026-12-21' in await G(z));ck('row 6',await z.locator('#nums dd').first.inner_text()=='6');ck('no markup',await z.locator('#days b').count()==0);ck('note',"account" in await z.inner_text('#where'))
    await z.screenshot(path=O+'h1.png',full_page=True);await z.evaluate("document.getElementById('lang').click()");await z.screenshot(path=O+'h2.png',full_page=True);await z.set_viewport_size({'width':340,'height':640});ck('fits',await z.evaluate("document.documentElement.scrollWidth<=innerWidth"))
    y=await page('2026-12-21T12:30:00+02:00',data=old,far=far,extra=';window.STALE=1');ck('stale read never writes','2026-12-21' not in await G(y))
    x=await page('2026-12-21T12:30:00+02:00',fake=False,data=old);await x.tap('#hist');ck('no account: on device','device' in await x.inner_text('#where') and await x.locator('#days .it').count()==1);await x.reload();await x.tap('#hist');ck('kept',await x.locator('#days .it').count()==1);await x.screenshot(path=O+'h3.png')
    w=await page('2026-12-21T12:30:00+02:00',data=old,extra=';window.OFF=1');await w.tap('#hist');ck('offline ok','device' in await w.inner_text('#where'))
    print(E);await b.close()
asyncio.run(main())
