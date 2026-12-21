"""Run after `npx cap add android`: signing with the same key as Yawmi, version numbers, icon, splash and exact alarms."""
import os,re,shutil,glob
A='android/app/';M=A+'src/main/';run=os.environ.get('GITHUB_RUN_NUMBER','1')
def sub(p,a,b):
    s=open(p,encoding='utf8').read();assert a in s,(p,a);open(p,'w',encoding='utf8').write(s.replace(a,b,1))
g=A+'build.gradle'
sub(g,"apply plugin: 'com.android.application'","""apply plugin: 'com.android.application'
def ks = new Properties()
file('keystore.properties').withInputStream { ks.load(it) }""")
sub(g,'versionCode 1','versionCode '+run);sub(g,'versionName "1.0"','versionName "1.'+run+'"')
sub(g,'    buildTypes {\n        release {',"""    signingConfigs {
        release {
            storeFile file(ks['storeFile'] ?: 'mydayroute.keystore')
            storePassword ks['storePassword']
            keyAlias ks['keyAlias']
            keyPassword ks['keyPassword']
        }
    }
    buildTypes {
        release {
            signingConfig signingConfigs.release""")
for f in('mydayroute.keystore','keystore.properties'):shutil.copy('../android/app/'+f,A+f)
sub(M+'AndroidManifest.xml','    <uses-permission android:name="android.permission.INTERNET" />','    <uses-permission android:name="android.permission.INTERNET" />\n    <uses-permission android:name="android.permission.USE_EXACT_ALARM" />\n    <uses-permission android:name="android.permission.VIBRATE" />')
sub(M+'res/values/styles.xml','<item name="android:background">@drawable/splash</item>','<item name="windowSplashScreenBackground">#0B0B0D</item>\n        <item name="windowSplashScreenAnimatedIcon">@drawable/ic_one</item>\n        <item name="postSplashScreenTheme">@style/AppTheme.NoActionBar</item>')
sub(M+'res/values/styles.xml','<item name="android:background">@null</item>','<item name="android:background">@null</item>\n        <item name="android:windowBackground">@drawable/one_bg</item>\n        <item name="android:statusBarColor">#0B0B0D</item>\n        <item name="android:navigationBarColor">#0B0B0D</item>')
for f in glob.glob(M+'res/drawable*/splash.png'):os.remove(f)
for f in('MainActivity.java','LiveTimer.java'):shutil.copy('java/'+f,M+'java/com/rawhy/onething/'+f)
shutil.copytree('res',M+'res',dirs_exist_ok=True)
print('android ready, 1.'+run)
