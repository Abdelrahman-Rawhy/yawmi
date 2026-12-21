import subprocess as S,json,urllib.request as U,re
sh=lambda c:S.run(c,shell=True,capture_output=True,text=True).stdout
socks=re.findall(r'@(webview_devtools_remote_\\d+)',sh('adb shell cat /proc/net/unix'));print('sockets',socks)
if socks:
  sh('adb forward tcp:9222 localabstract:'+socks[-1]);T=json.load(U.urlopen('http://localhost:9222/json'));print([(t['url'],t['type']) for t in T])
  import websocket
  w=websocket.create_connection(T[0]['webSocketDebuggerUrl'],suppress_origin=True,timeout=60)
  JS="""(async()=>{const o={url:location.href,V:(document.documentElement.outerHTML.match(/const V=(\\d+),/)||[])[1],keys:Object.fromEntries(Object.keys(localStorage).map(k=>[k,localStorage[k].length+':'+localStorage[k].slice(0,40)])),native:!!(self.Capacitor&&Capacitor.isNativePlatform()),plug:Object.keys((self.Capacitor||{}).Plugins||{}),online:navigator.onLine,ua:navigator.userAgent};
  for(const u of['version.json','www/app.html'])try{const r=await fetch('https://raw.githubusercontent.com/Abdelrahman-Rawhy/yawmi/main/one/'+u+'?t='+Date.now(),{cache:'no-store'});const x=await r.text();o[u]=[r.status,x.length,x.slice(0,30),(x.match(/const V=(\\d+),/)||[])[1],x.trim().endsWith('</html>')]}catch(e){o[u]=String(e)}
  try{o.info=await Capacitor.Plugins.App.getInfo()}catch(e){o.info=String(e)}return JSON.stringify(o,null,1)})()"""
  w.send(json.dumps({'id':1,'method':'Runtime.evaluate','params':{'expression':JS,'awaitPromise':True,'returnByValue':True}}))
  while 1:
    m=json.loads(w.recv())
    if m.get('id')==1:print(m['result'].get('result',{}).get('value') or m);break
