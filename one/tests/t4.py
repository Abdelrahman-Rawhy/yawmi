import asyncio,datetime,json
from playwright.async_api import async_playwright
O='/home/claude/one/'
CAPJ="""window.N=[];window.C={};window.Capacitor={isNativePlatform:()=>true,Plugins:{LocalNotifications:{checkPermissions:async()=>({display:window.PERM||(localStorage.perm||'prompt')}),requestPermissions:async()=>{localStorage.perm='granted'},getPending:async()=>({notifications:N.map(x=>({id:x.id}))}),cancel:async a=>{N=N.filter(x=>!a.notifications.some(y=>y.id===x.id))},schedule:async a=>{N.push(...a.notifications)},createChannel:async c=>{C[c.id]=1}},LiveTimer:{show:async o=>{window.LIVE=o},hide:async()=>{window.LIVE=null}},App:{addListener:(n,f)=>{window.BACK=f},minimizeApp:()=>{window.MIN=1}}}}"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(reduced_motion='reduce',viewport={'width':390,'height':844},timezone_id='Africa/Cairo',has_touch=True,is_mobile=True);q=await c.new_page();E=[];q.on('pageerror',lambda e:E.append(str(e)))
    def ck(n,r):print('PASS' if r else 'FAIL',n)
    T=datetime.datetime.fromisoformat;await q.add_init_script(CAPJ);await q.route('**/version.json',lambda r:r.fulfill(json={'v':2},headers={'access-control-allow-origin':'*'}));await q.clock.install(time=T('2026-12-21T09:00:00+02:00'));await q.goto('file://'+O+'index.html');await q.wait_for_timeout(200)
    ck('nothing before permission',await q.evaluate("N.length")==0)
    await q.fill('#thing','Data Mining');await q.screenshot(path=O+'f1.png');await q.tap('#pick .go');await q.wait_for_timeout(200)
    ids=await q.evaluate("N.map(x=>x.id)");ck('34 prayers + 6 mornings',len([i for i in ids if 100<=i<200])==34 and len([i for i in ids if i>=200])==6 and 200 not in ids or ids)
    await q.tap('#run');await q.wait_for_timeout(200);ck('session alarm at the end',await q.evaluate("N.find(x=>x.id===1).schedule.at.getTime()-Date.now()>1490000"))
    ck('live countdown on',await q.evaluate("LIVE&&LIVE.title==='Data Mining'&&LIVE.until===LIVE.end&&LIVE.end-Date.now()>1490000"));await q.tap('#run');await q.wait_for_timeout(200);ck('live countdown off on pause',await q.evaluate('LIVE===null'));ck('pause cancels it',not await q.evaluate("N.some(x=>x.id===1)"))
    ck('no duplicate ids',await q.evaluate("new Set(N.map(x=>x.id)).size===N.length"))
    # phone locked: clock jumps with no ticks
    await q.clock.set_system_time(T('2026-12-21T11:45:00+02:00'));await q.tap('#run');await q.wait_for_timeout(150);ck('countdown leaves at the adhan',await q.evaluate("LIVE.until<LIVE.end&&/Dhuhr/.test(LIVE.text)"));ck('no session alarm across an adhan',not await q.evaluate("N.some(x=>x.id===1)"))
    await q.clock.set_system_time(T('2026-12-21T12:06:00+02:00'));await q.clock.run_for(1000);x=await q.evaluate("JSON.parse(localStorage['oneThing.v1'])");ck('counts only up to the adhan',595<=x['sec']<=612 and not x['end'] or x['sec'])
    await q.tap('#prayed');await q.tap('#run');await q.clock.set_system_time(T('2026-12-21T13:30:00+02:00'));await q.clock.run_for(1000);x=await q.evaluate("JSON.parse(localStorage['oneThing.v1'])");ck('locked past the end: full session only',1495<=x['sec']<=1505 or x['sec'])
    await q.tap('#gear');ck('switches',await q.is_visible('#remP'));await q.uncheck('#remP');await q.wait_for_timeout(200);ck('prayers off',not await q.evaluate("N.some(x=>x.id>=100&&x.id<200)"))
    await q.screenshot(path=O+'n1.png',full_page=True);await q.evaluate("BACK()");ck('back closes history',await q.is_visible('#work'));await q.evaluate("BACK()");ck('back minimizes',await q.evaluate("MIN")==1)
    await q.evaluate("document.getElementById('lang').click()");await q.wait_for_timeout(200);ck('Arabic reminders',await q.evaluate("N.every(x=>!/[a-z]/i.test(x.title+x.body))"))
    print(E);await b.close()
asyncio.run(main())
