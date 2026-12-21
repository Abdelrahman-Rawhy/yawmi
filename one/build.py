"""Makes the phone page (www/) from web.html: fonts inside the app, room for the status bar. Run after every edit of web.html."""
import re,shutil,json,sys
s=open('web.html',encoding='utf8').read()
v=re.search(r'const V=(\d+),',s).group(1)
if int(v)!=json.load(open('version.json'))['v']:sys.exit('V in web.html and v in version.json must match')
F=[('Outfit','100 900','outfit','@fontsource-variable/outfit/files/outfit-latin-wght-normal.woff2',None)]+[('Tajawal',w,'tajawal-'+w,f'@fontsource/tajawal/files/tajawal-arabic-{w}-normal.woff2','U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFC') for w in('500','700')]
css=''
for fam,w,n,src,ur in F:
    shutil.copy('node_modules/'+src,f'www/{n}.woff2')
    css+="@font-face{font-family:%s;font-weight:%s;font-display:swap;src:url(%s.woff2) format('woff2')%s}\n"%(fam,w,n,';unicode-range:'+ur if ur else '')
css+=':root{--t:var(--safe-area-inset-top,env(safe-area-inset-top,0px));--b:var(--sb,var(--safe-area-inset-bottom,env(safe-area-inset-bottom,0px)))}main{padding-top:calc(12px + var(--t))!important;padding-bottom:calc(24px + var(--b))!important}body{-webkit-user-select:none;user-select:none}input{-webkit-user-select:text;user-select:text}\n'
s,n=re.subn(r'<link href="https://fonts[^>]*>\n','',s);assert n==1
assert s.count('</style></head>')==1
s=s.replace('</style></head>',css+'</style></head>').replace('initial-scale=1"','initial-scale=1,viewport-fit=cover"')
open('www/app.html','w',encoding='utf8').write(s)
# the start page: use a downloaded page if it is newer than this APK's. If it failed to start twice, go back to the built-in one.
open('www/index.html','w',encoding='utf8').write('''<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>html,body{background:#0b0b0d;margin:0}</style></head><body><script>
(function(){var L=localStorage;try{var v=+L.getItem('appV')||0,h=L.getItem('appHtml'),n=+L.getItem('appTry')||0;
if(h&&v>%s&&n<2){L.setItem('appTry',n+1);document.open();document.write(h);document.close();return}
if(h&&v<=%s){L.removeItem('appHtml');L.removeItem('appV')}if(n>=2){L.setItem('appBad',v);L.removeItem('appHtml');L.removeItem('appV');L.removeItem('appTry')}}catch(e){}location.replace('app.html')})()
</script></body></html>
'''%(v,v));print('www ready, version',v)
