"""Checks from Rajol's screen recording (Dec 21, 2026): keyboard, change, place names, switches, no cut link."""
import asyncio,json,re
from playwright.async_api import async_playwright
O='/home/claude/one/';exec(open(O+'t4.py').read().split('async def main')[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':360,'height':784},timezone_id='Africa/Cairo',locale='ar-EG',is_mobile=True,has_touch=True,device_scale_factor=2);q=await c.new_page();E=[];q.on('pageerror',lambda e:E.append(str(e)))
    def ck(n,r):print('PASS' if r is True else 'FAIL',n,'' if r is True else r)
    slow={'on':False,'n':0}
    async def web(r):
      u=r.request.url
      if 'bigdatacloud' in u:
        slow['n']+=1;ar='localityLanguage=ar' in u;await asyncio.sleep(.6);return await r.fulfill(json={'countryCode':'EG','city':'القاهرة' if ar else 'Cairo'},headers={'access-control-allow-origin':'*'})
      await r.abort()
    await q.route(re.compile('^https:'),web);await q.add_init_script(CAPJ)
    await q.add_init_script("self.GEO=[];self.MODE='ok';navigator.geolocation.getCurrentPosition=(y,n,o)=>{GEO.push(o.enableHighAccuracy);setTimeout(()=>MODE==='ok'||MODE==='second'&&o.enableHighAccuracy?y({coords:{latitude:30.0444,longitude:31.2357}}):n({code:3}),80)}")
    await q.goto('file://'+O+'index.html');await q.evaluate("localStorage['oneThing.v1']=JSON.stringify({lang:'ar',len:15,rem:{p:true,d:true}})");await q.reload();await q.wait_for_timeout(500)
    # place: two quick language taps must not leave the wrong name
    await q.tap('#gear');await q.wait_for_timeout(500);await q.tap('#locB');await q.wait_for_timeout(200);await q.tap('#lang');await q.wait_for_timeout(100);await q.tap('#lang');await q.wait_for_timeout(1500)
    ck('Arabic name in Arabic','القاهرة' in await q.inner_text('#locT'));await q.tap('#lang');await q.wait_for_timeout(200);ck('English name at once','Cairo' in await q.inner_text('#locT'));ck('no new check on a language tap','Checking' not in await q.inner_text('#verS'));await q.tap('#lang')
    await q.evaluate("MODE='second';GEO.length=0");await q.tap('#locB');await q.wait_for_timeout(400);ck('second try',await q.evaluate("GEO.join()")=='false,true');ck('then found','دوس' in await q.inner_text('#locS'))
    await q.evaluate("MODE='no'");h=await q.evaluate("locB.offsetHeight");await q.tap('#locB');await q.wait_for_timeout(500);t=await q.inner_text('#locS');ck('says it keeps the last place','آخر مكان' in t or t);ck('row keeps its height',await q.evaluate("locB.offsetHeight")==h)
    await q.screenshot(path=O+'n1.png')
    await q.tap('#remP');await q.wait_for_timeout(60);x=await q.evaluate("new DOMMatrix(getComputedStyle(remP,'::before').transform).e");ck('switch slides',0<x<20 or x);await q.tap('#remP');await q.tap('#hist');await q.wait_for_timeout(600)
    R="(()=>{const r=document.querySelector('.stage:not([hidden]) .disc').getBoundingClientRect();return[r.y,r.width].map(Math.round)})()"
    KB=lambda on:q.set_viewport_size({'width':360,'height':447 if on else 784})
    # keyboard, first time: learns its height
    await q.tap('#thing');await KB(1);await q.wait_for_timeout(500);end=await q.evaluate(R);await KB(0);await q.wait_for_timeout(700);home=await q.evaluate(R)
    # second time: the page is nearly in place before the window shrinks
    await q.tap('#thing');await q.wait_for_timeout(180);early=await q.evaluate(R);ck(f'moves before the keyboard {home}>{early}>{end}',abs(early[1]-end[1])<14);await KB(1);await q.wait_for_timeout(400);ck('same end',await q.evaluate(R)==end)
    await q.fill('#thing','Test');await q.evaluate("self.V=[];const f=()=>{if(document.getElementById('pick').hidden)return;V.push(thing.value);requestAnimationFrame(f)};f()");await q.tap('#pick .go');await KB(0);await q.wait_for_timeout(900);ck('text stays while it fades',await q.evaluate("V.every(x=>x==='Test')"))
    ck('timer screen fits, nothing cut',await q.evaluate("document.documentElement.scrollHeight<=innerHeight&&hist.getBoundingClientRect().bottom<=innerHeight") or await q.evaluate("[document.documentElement.scrollHeight,innerHeight]"));await q.screenshot(path=O+'n2.png');a=await q.evaluate(R)
    await q.tap('#run');await q.wait_for_timeout(500);ck('start keeps the circle',await q.evaluate(R)==a);ck('no empty scroll',await q.evaluate("document.documentElement.scrollHeight<=innerHeight"));await q.screenshot(path=O+'n3.png')
    await q.tap('#idea');await q.wait_for_timeout(60);await KB(1);await q.wait_for_timeout(500);await q.screenshot(path=O+'n4.png');ck('park box visible',await q.evaluate("idea.getBoundingClientRect().bottom<=innerHeight"));await q.fill('#idea','bla');await q.evaluate("idea.blur()");await KB(0);await q.wait_for_timeout(700);await q.tap('#park button');await q.tap('#run');await q.wait_for_timeout(400)
    # change: straight to the keyboard position, no drop in the middle
    await q.evaluate("self.setInterval0=setInterval;self.setInterval=(f,t)=>setInterval0(f,t===1000?20:t)");await q.tap('#change');await q.wait_for_timeout(600)
    await q.evaluate("self.Y=[];self.go=1;const g=()=>{const d=[...document.querySelectorAll('.disc')].find(e=>e.getClientRects().length);if(d)Y.push(Math.round(d.getBoundingClientRect().y));if(go)requestAnimationFrame(g)};g()")
    await q.tap('#sw');await q.wait_for_timeout(420);await KB(1);await q.wait_for_timeout(500);Y=await q.evaluate("(go=0,Y)");ck('circle does not drop and jump back',max(Y)<=max(Y[0],Y[-1])+4 or Y);ck('ready to type over',await q.evaluate("document.activeElement.id==='thing'&&thing.selectionEnd-thing.selectionStart===4"));ck('ends in the keyboard place',await q.evaluate(R)==end);await q.screenshot(path=O+'n5.png')
    # no keyboard comes (a hardware one): the page goes back and typing still works
    await q.evaluate("thing.blur()");await KB(0);await q.wait_for_timeout(700);await q.tap('#thing');await q.wait_for_timeout(1700);ck('hardware keyboard: back in place, still typing',await q.evaluate(R)==home and await q.evaluate("document.activeElement.id==='thing'"))
    print(E);await b.close()
asyncio.run(main())
