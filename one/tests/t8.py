import asyncio,re
from playwright.async_api import async_playwright
W='/home/claude/yawmi/one/www/';O2='/home/claude/one/'
exec(open('/home/claude/one/t4.py').read().split('async def main')[0])
CAPJ=CAPJ.replace("App:{addListener","App:{getInfo:async()=>({build:'9'}),addListener")
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':393,'height':851},timezone_id='Europe/London',locale='en-US');q=await c.new_page();E=[];q.on('pageerror',lambda e:E.append(str(e)))
    def ck(n,r):print('PASS' if r is True else 'FAIL',n,'' if r is True else r)
    page=open(W+'app.html').read();mk=lambda n:page.replace('const V=12,','const V=%d,'%n);st={"v":12,'h':page,'apk':0,'ok':True}
    async def files(r):
      n=r.request.url.split('/')[-1].split('?')[0] or 'index.html';await r.fulfill(body=open(W+n,'rb').read(),content_type='text/html' if n.endswith('html') else 'font/woff2')
    async def raw(r):
      if not st['ok']:return await r.abort()
      H={'access-control-allow-origin':'*'}
      await (r.fulfill(json={'v':st['v'],'apk':st['apk']},headers=H) if 'version.json' in r.request.url else r.fulfill(body=st['h'],headers=H))
    await q.route('https://localhost/**',files);await q.route('https://raw.githubusercontent.com/**',raw);await q.add_init_script(CAPJ)
    async def go(n=1500):
      await q.goto('https://localhost/');await q.wait_for_timeout(n)
    ver="+(document.documentElement.outerHTML.match(/const V=(\\d+),/)||[])[1]";sub=lambda:q.inner_text('#verS')
    await go();await q.click('#gear');await q.wait_for_timeout(400);print(await q.inner_text('#ver'));ck('latest','latest version' in await sub());await q.screenshot(path=O2+'set_en.png');await q.click('#lang');await q.wait_for_timeout(300);await q.screenshot(path=O2+'set_ar.png');await q.click('#lang');await q.click('#hist');await q.wait_for_timeout(500);ck('back home',await q.is_visible('#pick'))
    await q.fill('#thing','Keep me');await q.click('#pick .go');await q.wait_for_timeout(400)
    st.update(v=13,h=mk(13));await go();ck('updates by itself on opening',await q.evaluate(ver)==13);ck('data kept',await q.inner_text('#name')=='Keep me')
    await q.click('#run');await q.wait_for_timeout(300);st.update(v=14,h=mk(14));await go();ck('never interrupts a session',await q.evaluate(ver)==13);c1=await q.inner_text('#clock')
    await q.click('#gear');await q.wait_for_timeout(400);ck('says ready','Version 14 is ready' in await sub());await q.screenshot(path=O2+'set_ready.png');await q.click('#ver');await q.wait_for_timeout(1500);ck('tap starts it, session still running',await q.evaluate(ver)==14 and await q.inner_text('#run')=='Pause');print(c1,await q.inner_text('#clock'));await q.click('#run')
    await q.click('#gear');await q.wait_for_timeout(400);st['ok']=False;await q.click('#ver');await q.wait_for_timeout(400);ck('offline message','online' in await sub());st['ok']=True;await q.click('#ver');await q.wait_for_timeout(400);ck('online again','latest' in await sub())
    st.update(v=15,h='<html>error page</html>');await go();ck('wrong file refused',await q.evaluate("localStorage.appV")=='14')
    bad='<html><body>broken<!--const V=15,--></body></html>';st.update(h=bad);await go(2500);print('after broken',await q.evaluate(ver));await go();await go();await go();ck('broken page: back to a working one, no loop',await q.is_visible('#work') and await q.evaluate(ver)==12);ck('remembers the bad one',await q.evaluate("localStorage.appBad")=='15')
    st.update(v=16,h=mk(16));await go();ck('next good version works',await q.evaluate(ver)==16)
    st['apk']=99;await go();await q.click('#gear');await q.wait_for_timeout(400);ck('link when a new APK is needed',await q.is_visible('#upd'))
    print(E);await b.close()
asyncio.run(main())
