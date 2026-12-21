import asyncio,json,math
from playwright.async_api import async_playwright
O='/home/claude/one/';exec(open(O+'t4.py').read().split('async def main')[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':360,'height':740},timezone_id='Africa/Cairo',locale='en-US',device_scale_factor=2);q=await c.new_page();E=[];q.on('pageerror',lambda e:E.append(str(e)))
    def ck(n,r):print('PASS' if r is True else 'FAIL',n,'' if r is True else r)
    await q.route('https://**',lambda x:x.abort());await q.add_init_script(CAPJ);await q.goto('file://'+O+'index.html');await q.evaluate("localStorage['oneThing.v1']=JSON.stringify({lang:'en',rem:{p:true,d:true}})");await q.reload();await q.wait_for_timeout(500)
    H="(N.filter(x=>x.id>=200).map(x=>new Date(x.schedule.at)).map(d=>d.getHours()+':'+d.getMinutes())).join()"
    async def hrs():return set((await q.evaluate(H)).split(','))
    async def pt(deg,k=.38):
      r=await q.evaluate("(()=>{const r=document.getElementById('dial').getBoundingClientRect();return[r.x,r.y,r.width]})()");a=math.radians(deg);return r[0]+r[2]*(.5+k*math.sin(a)),r[1]+r[2]*(.5-k*math.cos(a))
    async def rd():return await q.inner_text('#tpH')+':'+await q.inner_text('#tpM')
    await q.click('#gear');await q.wait_for_timeout(500);ck('old data 8:00',await q.inner_text('#remT')=='8:00 AM')
    await q.click('#remT');await q.wait_for_timeout(400);await q.screenshot(path=O+'c1.png')
    await q.mouse.click(*await pt(180));await q.wait_for_timeout(600);ck('tap 6, then minutes',(await rd())=='6:00' and await q.get_attribute('#tpM','aria-pressed')=='true');await q.mouse.click(*await pt(92));await q.wait_for_timeout(300);ck('tap 15',(await rd())=='6:15');await q.screenshot(path=O+'c2.png')
    x,y=await pt(90);await q.mouse.move(x,y);await q.mouse.down()
    for d in(100,110,120,132,138):await q.mouse.move(*await pt(d))
    await q.mouse.up();ck('drag to 23',(await rd())=='6:23')
    await q.click('#tpP');await q.click('#tpOk');await q.wait_for_timeout(500);ck('saved 6:23 PM',await q.inner_text('#remT')=='6:23 PM');ck('reminders moved',await hrs()=={'18:23'});ck('closed',not await q.evaluate("document.getElementById('tp').open"))
    await q.reload();await q.wait_for_timeout(500);await q.click('#gear');await q.wait_for_timeout(500);ck('kept',await q.inner_text('#remT')=='6:23 PM')
    await q.click('#remT');await q.mouse.click(*await pt(0));await q.click('#tpA');await q.click('#tpNo');await q.wait_for_timeout(300);ck('cancel changes nothing',await q.inner_text('#remT')=='6:23 PM')
    await q.click('#remT');await q.wait_for_timeout(100);await q.mouse.click(*await pt(0));await q.wait_for_timeout(400);await q.click('#tpA');await q.mouse.click(*await pt(0));await q.click('#tpOk');await q.wait_for_timeout(300);ck('midnight',await hrs()=={'0:0'})
    await q.click('#lang');await q.wait_for_timeout(300);await q.screenshot(path=O+'c0.png');await q.click('#remT');await q.wait_for_timeout(400);await q.screenshot(path=O+'c3.png');await q.set_viewport_size({'width':740,'height':360});await q.wait_for_timeout(300);await q.screenshot(path=O+'c4.png');ck('OK reachable sideways',await q.evaluate("(document.getElementById('tpOk').scrollIntoView(),document.getElementById('tpOk').getBoundingClientRect().bottom<=innerHeight)"));await q.click('#tpNo');await q.wait_for_timeout(300)
    await q.click('#remD');await q.wait_for_timeout(200);ck('off',await hrs()=={''} and await q.is_disabled('#remT'));print(E)
asyncio.run(main())
