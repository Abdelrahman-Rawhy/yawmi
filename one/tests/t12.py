"""The stopwatch: counts up, pauses, resets, stops for prayer and at 4 hours, and what it sends to the notification bar."""
import asyncio,datetime,json
from playwright.async_api import async_playwright
O='/home/claude/one/'
FAKE="""self.calls=[];const P=n=>new Proxy({},{get:(_,m)=>m==='then'?undefined:(a)=>{calls.push([n,m,a]);return Promise.resolve(m==='checkPermissions'?{display:'granted'}:m==='getPending'?{notifications:[]}:m==='getInfo'?{version:'1.17',build:'17'}:{})}});
const T=P('LT');self.Capacitor={isNativePlatform:()=>true,Plugins:{LocalNotifications:P('LN'),LiveTimer:OLD?{show:T.show,hide:T.hide}:{show:T.show,hide:T.hide,showUp:T.showUp},App:P('App')}};"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();at=datetime.datetime.fromisoformat
    async def new(when,lang='en',w=390,h=844,old=None):
        c=await b.new_context(reduced_motion='reduce',viewport={'width':w,'height':h},timezone_id='Africa/Cairo',has_touch=True,is_mobile=True,offline=True);q=await c.new_page();q.E=[];q.on('pageerror',lambda e:q.E.append(str(e)))
        if old is not None:await q.add_init_script('const OLD=%s;'%('true' if old else 'false')+FAKE)
        await q.add_init_script("if(!localStorage['oneThing.v1'])localStorage['oneThing.v1']=JSON.stringify({lang:'%s'})"%lang)
        await q.clock.install(time=at(when));await q.goto('file://'+O+'index.html');await q.fill('#thing','Study');await q.tap('#pick .go');return q
    def ck(n,r):print('PASS' if r else 'FAIL',n)
    T=lambda q,i:q.inner_text(i)
    q=await new('2026-12-22T08:00:00+02:00');ck('starts on 25',await T(q,'#clock')=='25:00')
    await q.screenshot(path=O+'sw1.png');await q.tap('[data-m=up]');ck('zero',await T(q,'#clock')=='0:00');await q.tap('#run');await q.clock.run_for(95000);ck('counts up '+await T(q,'#clock'),await T(q,'#clock') in('1:35','1:34'))
    await q.screenshot(path=O+'sw2.png');await q.reload();await q.clock.run_for(1000);ck('goes on after reload',(await T(q,'#clock')).startswith('1:3') and await T(q,'#run')=='Pause')
    await q.clock.run_for(3600000);ck('over an hour '+await T(q,'#clock'),(await T(q,'#clock')).startswith('1:01:3'));await q.tap('#run');v=await T(q,'#clock');await q.clock.run_for(60000);ck('pause holds',v==await T(q,'#clock') and await T(q,'#run')=='Continue')
    await q.screenshot(path=O+'sw3.png');await q.tap('#run');await q.clock.run_for(60000);ck('continue adds '+await T(q,'#clock'),(await T(q,'#clock')).startswith('1:02:3'));await q.tap('#run')
    ck('says Reset',await T(q,'[data-m=up]')=='Reset');await q.tap('[data-m=up]');ck('reset keeps the day total',await T(q,'#clock')=='0:00' and '1 h 2 min' in await T(q,'#spent') and await T(q,'[data-m=up]')=='Stopwatch')
    await q.tap('[data-m="45"]');ck('back to countdown',await T(q,'#clock')=='45:00');await q.tap('#run');await q.clock.run_for(60000);ck('countdown counts down '+await T(q,'#clock'),(await T(q,'#clock')) in("44:01","44:00","43:59"));await q.tap('#run');ck('chips hidden mid countdown',not await q.is_visible('#len'))
    await q.tap('#done');ck('time saved',(await q.evaluate("Object.values(JSON.parse(localStorage['oneThing.v1']).log)[0][0]"))['sec']>3780);ck('no errors',not q.E)
    q=await new('2026-12-22T11:40:00+02:00');await q.tap('[data-m=up]');await q.tap('#run');await q.clock.run_for(20*60000);ck('stops for Dhuhr '+await T(q,'#clock'),await q.is_visible('#pray') and await T(q,'#run')=='Continue' and (await T(q,'#clock')).startswith('1'))
    q=await new('2026-12-22T19:30:00+02:00');await q.tap('[data-m=up]');await q.tap('#run');await q.clock.run_for(241*60000);s=await q.evaluate("JSON.parse(localStorage['oneThing.v1'])");ck('stops at 4 hours',s['end'] is None and s['sec']==14400 and '4 hours' in await T(q,'#parkN'))
    q=await new('2026-12-22T09:00:00+02:00');await q.tap('[data-m=up]');await q.tap('#run');await q.clock.run_for(600000);await q.tap('#run');await q.clock.set_system_time(at('2026-12-23T09:00:00+02:00'));await q.clock.run_for(2000);await q.tap('#keep');ck('new day starts at zero',await T(q,'#clock')=='0:00')
    for old in(False,True):
        q=await new('2026-12-22T09:00:00+02:00',old=old);await q.tap('[data-m=up]');await q.tap('#run');await q.clock.run_for(3000);C=await q.evaluate('calls');L=[x for x in C if x[0]=='LT'];print('  ',json.dumps(L[-1]))
        if old:ck('old APK never shows a wrong countdown',all(x[1]=='hide' for x in L))
        else:
            await q.tap('#run');await q.clock.run_for(60000);await q.evaluate('calls=[]');await q.tap('#run');await q.clock.run_for(1000);u=[x for x in await q.evaluate('calls') if x[1]=='showUp'][-1][2];n=await q.evaluate('Date.now()');ck('bar counts up from the time already done',3000<=n-u['since']<=6000)
        ck('no errors',not q.E)
    for lang,w,h in(('ar',390,844),('ar',320,600),('en',320,600),('en',360,740)):
        q=await new('2026-12-22T09:00:00+02:00',lang,w,h);await q.tap('[data-m=up]')
        ck(f'fits {lang} {w}',await q.evaluate("(()=>{const l=document.getElementById('len'),a=l.children;return document.documentElement.scrollWidth<=innerWidth&&[...a].every(x=>{const r=x.getBoundingClientRect();return r.left>=0&&r.right<=innerWidth&&r.width>=36})})()"));await q.screenshot(path=O+f'sw-{lang}-{w}.png')
    await b.close()
asyncio.run(main())
