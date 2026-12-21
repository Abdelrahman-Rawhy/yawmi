import asyncio
from playwright.async_api import async_playwright
exec(open('m.py').read().split('async def main')[0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();c=await b.new_context(viewport={'width':393,'height':851},is_mobile=True,has_touch=True,timezone_id='Africa/Cairo');g=await c.new_page();await g.route('https://**',lambda x:x.abort());await g.goto('file://'+O+'index.html');await g.wait_for_timeout(500)
    async def show(n):
      F=await g.evaluate("()=>{self.ST=1;return F}");L=[]
      for f in F:
        if f[2] and (not L or L[-1]!=f[2]):L.append(f[2])
      print(n,L)
    await g.tap('#thing');await g.evaluate(REC);await g.set_viewport_size({'width':393,'height':487});await g.wait_for_timeout(600);await show('keyboard opens')
    await g.fill('#thing','Model');await g.evaluate(REC);await g.tap('#pick .go');await g.wait_for_timeout(200);await g.set_viewport_size({'width':393,'height':851});await g.wait_for_timeout(900);await show('Enter, keyboard closes')
    # dialog open and close
    await g.tap('#change');await g.wait_for_timeout(300);await g.tap('#stay');await g.wait_for_timeout(60);print('closing fades',await g.evaluate("getComputedStyle(dlg).opacity"));await g.wait_for_timeout(200);print('closed',await g.evaluate("!dlg.open"))
asyncio.run(main())
