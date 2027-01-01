import sys,re,os
s=open(sys.argv[1]).read()
s=s.replace('"boo.noce.launcher"','"com.teslacoilsw.launcher"').replace('boo.noce.companion','com.teslacoilsw.launcherclientproxy').replace('feed-for-nocebo-backup.json','feed-for-nova-backup.json')
s=s.replace('FeedForNocebo','FeedForNova').replace('feed-for-nocebo-feeds','feed-for-nova-feeds')
i=s.index('  void connect() throws'); j=s.index('\n',s.index('\n',i)+1)
s=s[:i]+'''  void connect() throws Exception { ShadowBinder.setCallingUid(NOCEBO); got=bridge; assertEquals(O,got.getInterfaceDescriptor()); }'''+s[j:]
# Its own releases: another repository, other file names, and tags like V1.1
for x,y in (('repositories/1510766613/','repositories/1514378788/'),('github.com/someone/feed-for-nocebo','github.com/someone/feed-for-nova'),('"feed-for-nocebo-unofficial-"+v+".apk"','"feed-for-nova-"+UP.name(v)+".apk"'),('/feed-for-nocebo-unofficial-"+v+".apk"','/feed-for-nova-"+UP.name(v)+".apk"'),('V"+v','V"+UP.name(v)')): assert x in s,x; s=s.replace(x,y)
# These two sign in, after the warning
for n in ('linkRouting','keptStoriesSurviveARestartButNotASignIn'): s,k=re.subn(r'(public void '+n+r'\(\) throws Exception *\{)',r'\1 com.custom.glassdiscover.web.SignIn.INSTANCE.accept(app);',s); assert k==1,n
s=s.replace('a.requireViewById(R.id.btn_sign_in).performClick(); idle(); kept()','a.requireViewById(R.id.btn_sign_in).performClick(); idle(); ((AlertDialog)ShadowDialog.getLatestDialog()).getButton(-1).performClick(); idle(); kept()')
s=s.replace('void setupFoldsAway() throws Exception { fakeNet();','void setupFoldsAway() throws Exception { fakeNet(); app.getSharedPreferences("nocebo_feed_diagnostics",0).edit().clear().commit(); /* here the test itself has already bound it */')
# This app counts its own versions: 40 is 1.0
i=s.index('public void versionNames()'); j=s.index('\n',i); v=s[i:j]
for x,y in (('"4.0",UP','"1.0",UP'),('"4.1",UP','"1.1",UP'),('"5.0",UP','"2.0",UP'),('"12.3",UP','"9.3",UP'),('"4.2",UP','"1.2",UP'),('"4.9",UP','"1.9",UP'),('"4.9",BuildConfig','"1.9",BuildConfig'),('"V4.8"','"V1.8"'),('"V4.7"','"V1.7"'),('"V4.6"','"V1.6"'),('"V4.5"','"V1.5"'),('"V4.4"','"V1.4"'),('"V4.3"','"V1.3"'),('"V4.2"','"V1.2"'),('"V4.1"','"V1.1"'),('"4.1"','"1.1"'),('assertNull("no old name",UP.number("V1.0"));','')): assert x in v,x; v=v.replace(x,y)
s=s[:i]+v+s[j:]
i=s.rstrip().rindex('}'); s=s[:i]+open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'nova_tests.txt')).read()+'}\n'
open(sys.argv[2],'w').write(s)
