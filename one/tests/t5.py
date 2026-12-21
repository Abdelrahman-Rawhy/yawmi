import asyncio,datetime,json
from playwright.async_api import async_playwright
O='/home/claude/one/'
exec(open(O+'t4.py').read().split('async def main')[0].split('CAPJ=')[1].join(['CAPJ=','']))
CAPJ=CAPJ.replace("App:{addListener","App:{addListener")
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();E=[]
    def ck(n,r):print('PASS' if r is True or r==1 else 'FAIL',n,'' if r is True else r)
    T=datetime.datetime.fromisoformat
    # same numbers as Yawmi, 8 cities, 5 dates
    y=await (await b.new_context(reduced_motion='reduce',timezone_id='UTC')).new_page();await y.goto('file:///home/claude/yawmi/www/app.html');await y.wait_for_timeout(1000)
    q=await (await b.new_context(reduced_motion='reduce',timezone_id='UTC')).new_page();await q.goto('file://'+O+'index.html')
    C=[['EG',30.0444,31.2357],['EG',24.0889,32.8998],['SA',21.42,39.83],['AE',25.2,55.27],['GB',51.5,-0.12],['PK',24.86,67],['US',40.7,-74],['NO',69.6,18.9],['ID',-6.2,106.8]];D=['2026-12-21','2026-03-20','2026-06-21','2026-09-23','2027-02-28']
    a=await y.evaluate("([C,D])=>C.map(c=>D.map(d=>{S.loc={lat:c[1],lng:c[2],cc:c[0]};S.city='auto';S.pmeth='';S.asrH='';return Object.values(prayerTimes(new Date(d+'T12:00'),c[1],c[2])).join()}))",[C,D])
    z=await q.evaluate("([C,D])=>C.map(c=>D.map(d=>oneT.times(new Date(d+'T12:00'),c[1],c[2],oneT.PMETH[oneT.PM_CC[c[0]]||'mwl'],oneT.HANAFI_CC[c[0]]?2:1).map(x=>new Date(x[1]).toISOString().slice(11,16)).join()))",[C,D]);ck('45 days match Yawmi exactly',a==z or [a[0],z[0]])
    async def phone(tz,geo,cc,when,data=None,extra='',perm=True):
      c=await b.new_context(reduced_motion='reduce',viewport={'width':390,'height':844},timezone_id=tz,has_touch=True,is_mobile=True,geolocation=geo,permissions=['geolocation'] if perm else []);await c.grant_permissions(['geolocation'] if perm else []);g=await c.new_page();g.on('pageerror',lambda e:E.append(str(e)));g.REQ=[]
      async def r(x):g.REQ.append(x.request.url);await x.fulfill(json={'countryCode':cc,'city':'الإسكندرية' if 'localityLanguage=ar' in x.request.url else 'Alexandria'},headers={'access-control-allow-origin':'*'})
      await g.route('**/api.bigdatacloud.net/**',r);await g.route('https://fonts*/**',lambda x:x.abort());await g.add_init_script(CAPJ+extra);await g.clock.install(time=T(when));await g.goto('file://'+O+'index.html')
      if data:await g.evaluate("d=>localStorage['oneThing.v1']=d",json.dumps(data));await g.reload()
      await g.wait_for_timeout(250);return g
    J="JSON.parse(localStorage['oneThing.v1'])"
    g=await phone('Africa/Cairo',{'latitude':31.2001,'longitude':29.9187},'EG','2026-12-21T09:00:00+02:00');ck('does not ask at first open',await g.evaluate(J+".loc===undefined"));h0=await g.inner_text('#next')
    await g.fill('#thing','Report');await g.tap('#pick .go');await g.wait_for_timeout(500);ck('found the place',await g.evaluate(J+".loc.cc==='EG'&&"+J+".loc.nm.en==='Alexandria'"));ck('time changed: '+h0+' > '+await g.inner_text('#next'),await g.inner_text('#next')!=h0);ck('only rough coordinates sent',all('latitude=31.20&longitude=29.92' in u for u in g.REQ))
    ck('reminders use the place',await g.evaluate("Math.abs(N.find(x=>x.id===101).schedule.at-oneT.prayers(new Date())[1].at)<1"))
    await g.tap('#gear');ck('row',(await g.inner_text('#locT'))=='Prayer times for Alexandria');await g.screenshot(path=O+'l1.png',full_page=True);await g.evaluate("document.getElementById('lang').click()");await g.wait_for_timeout(300);ck('Arabic place','الإسكندرية' in await g.inner_text('#locT'));await g.screenshot(path=O+'l2.png',full_page=True)
    await g.context.set_geolocation({'latitude':24.0889,'longitude':32.8998});await g.clock.set_system_time(T('2026-12-21T10:00:00+02:00'));await g.evaluate("document.dispatchEvent(new Event('visibilitychange'))");await g.wait_for_timeout(500);ck('looks again by itself after 30 minutes',await g.evaluate(J+".loc.at>Date.now()-60000"))
    n=await phone('Africa/Cairo',{'latitude':1,'longitude':1},'','2026-12-21T09:00:00+02:00',perm=False);await n.fill('#thing','x');await n.tap('#pick .go');await n.wait_for_timeout(500);ck('refused: Cairo, not asked again',await n.evaluate(J+".noLoc===true&&!"+J+".loc") and 'AM' in await n.inner_text('#next'))
    d=await phone('Asia/Dubai',{'latitude':25.2,'longitude':55.27},'AE','2026-12-21T09:00:00+04:00',data={'lang':'en','len':25,'ideas':[],'pr':{},'sec':900,'thing':'Old thing','day':'2026-12-21','done':False,'log':{'2026-12-20':[{'t':'a','sec':900,'done':True,'at':1}]},'rem':{'p':True,'d':False}},extra=";window.NEW=1")
    ck('Dubai, no place yet: no times',await d.inner_text('#next')=='');ck('old data and settings kept',await d.evaluate(J+".log['2026-12-20'].length===1&&"+J+".rem.d===false"))
    await d.tap('#gear');await d.tap('#locB');await d.wait_for_timeout(500);ck('Dubai: '+await d.inner_text('#next'),'Dhuhr 12:1' in await d.inner_text('#next'));pass
    await d.tap('#hist');await d.evaluate("document.getElementById('change').click()");await d.clock.run_for(12000);await d.tap('#sw');await d.fill('#thing','New');await d.tap('#pick .go');ck('new thing keeps place, log, switches',await d.evaluate(J+".loc.cc==='AE'&&"+J+".rem.d===false&&"+J+".log['2026-12-20'].length===1"))
    print(E);await b.close()
asyncio.run(main())
