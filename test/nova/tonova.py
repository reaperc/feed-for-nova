import sys,re,os
s=open(sys.argv[1]).read()
s=s.replace('"boo.noce.launcher"','"com.teslacoilsw.launcher"').replace('boo.noce.companion','com.teslacoilsw.launcherclientproxy').replace('feed-for-nocebo-backup.json','feed-for-nova-backup.json')
s=s.replace('FeedForNocebo','FeedForNova').replace('feed-for-nocebo-feeds','feed-for-nova-feeds')
i=s.index('  void connect() throws'); j=s.index('\n',s.index('\n',i)+1)
s=s[:i]+'''  void connect() throws Exception { ShadowBinder.setCallingUid(NOCEBO); got=bridge; assertEquals(O,got.getInterfaceDescriptor()); }'''+s[j:]
GONE='oddReleasesAreIgnored updatesWithATap readsTheRealAnswer saysOnceThatItIsNew refusesWrongFiles asksForThePermissionOnlyOnATap aboutPage checksByHand oddFilesOpenThePage updateNotice updatesFromTheFeed everyOptionIsOnOnePage'.split()
for n in GONE: s,k=re.subn(r'@Test( @Config\([^\n{]*?\))? public void '+n+r'\b','public void '+n,s); assert k==1,n
# These two sign in, after the warning
for n in ('linkRouting','keptStoriesSurviveARestartButNotASignIn'): s,k=re.subn(r'(public void '+n+r'\(\) throws Exception *\{)',r'\1 com.custom.glassdiscover.web.SignIn.INSTANCE.accept(app);',s); assert k==1,n
s=s.replace('a.requireViewById(R.id.btn_sign_in).performClick(); idle(); kept()','a.requireViewById(R.id.btn_sign_in).performClick(); idle(); ((AlertDialog)ShadowDialog.getLatestDialog()).getButton(-1).performClick(); idle(); kept()')
s=s.replace('void setupFoldsAway() throws Exception { fakeNet();','void setupFoldsAway() throws Exception { fakeNet(); app.getSharedPreferences("nocebo_feed_diagnostics",0).edit().clear().commit(); /* here the test itself has already bound it */')
i=s.rstrip().rindex('}'); s=s[:i]+open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'nova_tests.txt')).read()+'}\n'
open(sys.argv[2],'w').write(s)
