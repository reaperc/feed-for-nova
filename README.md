<p align="center">
  <img src="docs/pictures/swipe.svg" width="100%" alt="Feed for Nova. News, one swipe away: a black news feed slides in over the home screen.">
</p>

<h1 align="center">Feed for Nova</h1>

<p align="center">
  <b>An unofficial news feed for <a href="https://novalauncher.com">Nova Launcher</a>.</b><br>
  Made for Android 12 and newer, without root, Shizuku, or ADB.
</p>

<p align="center">
  <a href="../../releases"><b>Download</b></a> &nbsp;&nbsp; <a href="#where-it-stands">Where it stands</a> &nbsp;&nbsp; <a href="#before-you-sign-in-to-google">Before you sign in</a> &nbsp;&nbsp; <a href="docs/build.md">Build it</a>
</p>

<p align="center">
  <a href="https://buymeacoffee.com/reaperc"><img src="docs/pictures/buy-me-a-coffee.webp" width="440" alt="Buy me a coffee"></a>
</p>

> [!IMPORTANT]
> **Uninstall any other Nova feed app before you install this one,** like Nova Google Companion or Nova Rediscovery Companion. They all share one app ID, so Android says "App not installed" if one is still there. If you have an older Feed for Nova, see the next box first.

> [!IMPORTANT]
> **Coming from 1.2 or older?** You need to reinstall the app once. Save a backup in the app first, then [follow these six steps](#coming-from-12-or-older). Your sites, saved stories, and settings come back.

Swipe right on Nova's first home screen, and there used to be news. In December 2026, an update to the Google app put an end to that for many people. This app puts a feed back in the same spot, and adds one that you fill with your own websites, YouTube channels, and podcasts.

It's the sister of [Feed for Nocebo](https://github.com/reaperc/feed-for-nocebo), and nearly all of the code is the same. Both are based on [Nova Rediscovery Companion](https://github.com/FrontLines/nova-rediscovery-companion) by FrontLines and contributors, who did the original work and worked out how to connect to Nova. If you want something that people already use with Nova, start there.

None of this is made or approved by Nova, Nocebo, or Google.

<br>

## Where it stands

**It works in Nova Launcher.** That's been checked on one phone so far, so this is still an early version. You can [download it](../../releases) and try it on yours. Please open an [issue](../../issues) and say how it went, with your phone and Nova version, also when it just works.

The parts it shares with Feed for Nocebo have had more use there. Its [tests page](https://github.com/reaperc/feed-for-nocebo/blob/main/docs/testing.md) says what works on a real phone.

<br>

## What you get

<p align="center">
  <img src="docs/pictures/feed.svg" width="100%" alt="Two sample screens. Left: My feed with snow, a video, and a podcast. Right: an article in the reading view, read aloud.">
</p>

- **Four tabs.** Discover, Google News, *My feed*, and Read later. Hide the ones you don't use, as long as one stays.
- ***My feed* is yours.** Add up to 100 websites, YouTube channels, podcasts, and topics. You can also follow people on Bluesky and Mastodon without an account, and new releases of projects on GitHub. When several sites cover the same news, you see it once.
- **A feed that learns what you like.** Turn on **Learn my interests**, and names that keep coming back in what you read become topics on *My feed*, and in Discover too. You can keep or remove each one. The learning happens on your phone.
- **Save or follow from any app.** Share a story from the Google app or your browser to save it for later, or to follow its website or topic.
- **Feed profiles,** like one for work and one for the weekend, each with its own sites, tabs, and colors.
- **A line where you stopped last time,** so you know when you're all caught up.
- **One mixed feed.** Discover gets a *My feed* story after every five of its own. You can change how often, or turn it off.
- **Open stories your way,** in a small window over the feed, in your full browser, or in the reading view. You can pick for each website.
- **A three-dot menu on every Discover story,** also when Google didn't give it one, to open, save, share, or hide it.
- **Block a source** you're tired of, even before it shows up. Its stories disappear from every tab, and one tap brings them back. Or give it a break for a day or a week, and it comes back by itself.
- **A reading view** that shows just the article, in your own feed style. It keeps your place, opens pictures full screen, and lights up the part it's reading when it reads a story to you.
- **A lock on stories for subscribers,** so you know before you tap. They open in your browser, or you can hide them.
- **Translate a story** that's in another language. Your phone does it by itself, so the story never leaves it. The app downloads each language once, and asks first. Headlines on *My feed* can show up in English too, and a small button brings back the original.
- **Look up a word, or keep a line.** Hold a word in the reading view to see what it means. Mark the lines you like, and find them all in Read later. You can save them as one file, with a link to each story.
- **Folders** for the stories you save. The ones you've read can leave by themselves after a week or a month.
- **Read later as an e-book.** One tap puts your saved stories into an EPUB file for your e-reader. Stories for subscribers, and stories from sites that ask for no copies, stay out.
- **Double tap a story to save it,** if you turn that on.
- **Your TV shows,** with the next episode in your own time zone, and a notification if you want one. The dates are from [TVmaze](https://www.tvmaze.com/).
- **Search** that also finds words inside your saved stories and your highlights.
- **A briefing.** One tap reads you the weather, your calendar, and the top headlines from your own sites.
- **Your stories on the home screen,** in a widget that wears your feed style or lets your wallpaper show.
- **My radio** reads your saved articles aloud and plays new podcast episodes in between, with the screen off if you like. Tap **Play next** on a story, and it goes first. Videos have the button too, and those play one after the other in the feed.
- **Scores for your teams.** Soccer, the NBA, college basketball, tennis, and cricket are live. The NFL, the NHL, MLB, college football, the PWHL, and Formula 1 are updated about once an hour. Follow a team, and you can get a notification with the final score. The live scores are powered by [SportScore](https://sportscore.com/).
- **Widgets** for the weather, your calendar, notes, world clocks, exchange rates, and more. Hold one to move it.
- **A quick start** when you're new. It helps you pick your tabs, a few sites, and a look, and then four short tips show you around.
- **Alerts,** if you want them, when a website, topic, channel, or podcast has something new. You turn them on one by one. With quiet hours on, nothing buzzes at night, and you get one summary in the morning.
- **Something to read offline,** saved while you're on Wi-Fi.
- **No tracking,** and no server of its own. Stories that Google marks as ads are hidden, unless you turn that off.

<p align="center">
  <img src="docs/pictures/shapes.svg" width="100%" alt="One sample feed that changes through seven feed styles: Cards, Outlined, Bubbles, Glass, Big pictures, Compact list, and Divider lines.">
</p>

It starts out in AMOLED black. From there you have 26 color styles, seven feed styles, square, soft, or round corners, and text from 60% to 150%, and you can share your look as a short code. Codes work in both apps, so a friend on Nocebo can use yours.

The [Feed for Nocebo page](https://github.com/reaperc/feed-for-nocebo#readme) has the full tour.

<sub>The pictures on this page are drawings of the app, not screenshots, and the stories in them are made up.</sub>

<br>

## A better voice

The app reads aloud with your phone's own text-to-speech voice, and that one can sound pretty robotic. I love [Marmalade TTS](https://f-droid.org/packages/app.marmalade.tts/). It's a free, open source app with much nicer voices, and they run right on your phone.

Install it from F-Droid and open it once to download a voice. Then pick it as the engine in your phone's text-to-speech settings. On a Samsung phone, that's Settings > General management > Text-to-speech > Preferred engine. From then on, the briefing, your articles, and My radio all use it.

It's made by Maxwell Warren, not by me, and the code is [on GitHub](https://github.com/maxwhipw/marmalade-tts-android).

<br>

## Before you sign in to Google

You don't have to sign in. Only Discover and personal stories need it, and everything else works without it. In this app, there's a good reason to leave it at that.

**Nova only connects to a feed app that Android leaves open to debugging.** Nova Rediscovery Companion tried it without, and Nova never connected. So this app has to be open as well, and that means others could copy its data in two ways:

- with a computer that your phone trusts, while USB or wireless debugging is on
- with an app that you allow to use Shizuku

That data is your sites, your notes, and your saved stories. If you're signed in, it's also your Google sign-in, which could let somebody into your account. With debugging off and no Shizuku, nobody gets in this way.

The app warns you about this before it opens Google's sign-in page. If you sign in anyway, keep USB debugging, wireless debugging, and Shizuku off.

**You're also trusting this app with your sign-in.** You type your password on Google's own page, but that page opens inside this app. The app doesn't read your password. Still, any app that shows a web page this way could, so have a look at the code or build it yourself.

**And Google might not like it.** Google limits signing in from inside other apps, so this app tells Google that it's Chrome. Google could block that or send you a security alert. Doing that, hiding ads, and loading extra stories in the background may also be against Google's terms.

<br>

## Setting it up

Get the APK from the [releases page](../../releases), or [build it yourself](docs/build.md). The names in Nova's settings can differ between versions.

> [!IMPORTANT]
> This app is open to debugging, because Nova won't connect to it otherwise. Read [Before you sign in to Google](#before-you-sign-in-to-google) first.

1. Uninstall **Nova Google Companion**, **Nova Rediscovery Companion**, **Nova Feed Companion**, or any other feed app for Nova. They all share one app ID, because that's the only one Nova looks for. Feed for Nocebo can stay.
2. Install the APK. If Android asks, allow your browser to install apps. Then open **Feed for Nova** and allow **Display over other apps**, so the feed can slide over your home screen. If Android refuses, open the app's App info page, tap the three dots, choose **Allow restricted settings**, and try again.
3. In Nova's settings, look for **Feed page**, turn it on, and set **Feed provider** to **Google**. Under **Home screen**, turn **Infinite scroll** off.
4. In your phone's settings, go to Apps, open **Nova Launcher**, and tap **Force stop**. Press Home, then swipe right on the first home screen.

Coming from Feed for Nocebo? Save a backup there, and restore it here. Your sites, widgets, and look come along.

### Updating

The app checks GitHub once a day and tells you when there's a new version. Tap **Update**, and it downloads the new version and opens Android's installer. Nothing gets installed until you say so.

Your settings stay.

### Coming from 1.2 or older

Since version 1.3, the app is signed with a new key, and Android won't install it over an older version. So you need to reinstall the app once. After that, updates work the way they always have.

1. In the app's settings, open **Backup and help** and tap **Save to a file**. Pick a place like Downloads or Google Drive.
2. **Check that the file is there.** Uninstalling deletes everything in the app.
3. Uninstall the old Feed for Nova.
4. Download the new version from [Releases](../../releases/latest) and install it.
5. Open it, allow **Display over other apps**, and force stop **Nova Launcher** once. If that gives you trouble, steps 2 to 4 [above](#setting-it-up) say more.
6. In the app's settings, open **Backup and help**, tap **Restore from a file**, and pick your backup.

Your sites, saved stories, highlights, notes, widgets, colors, and settings all come back. A few things don't, so you'll need to:

- sign in to Google again, if you did before
- turn on alerts for your channels and podcasts again
- allow the calendar again, if you use it
- add the home screen widget again, and fill your Play next list

Then save a new backup, so the app can keep it up to date.

### If it doesn't work

**If Discover has a Sign in button,** you aren't signed in inside this app, or your sign-in has expired. Signing in through Nova itself doesn't carry over.

**If the feed doesn't open,** restart your phone and try once more. On a Samsung, also set the app's battery use to **Unrestricted**. Then please open an [issue](../../issues) and say which phone and which Nova version you have. **Copy diagnostics** in the app's settings gives you the technical details to paste in, without your account or your lists.

<br>

## More to read

- [Privacy](docs/privacy.md) explains each permission and lists everything the app connects to.
- [Known limits](docs/limits.md) covers what the app can't do.
- [Build it yourself](docs/build.md) has the steps, and explains how the app connects to Nova.
- [What's been tested](docs/testing.md), and what hasn't.

## Buy me a coffee

Enjoying your feed? You can [buy me a coffee](https://buymeacoffee.com/reaperc). It's a nice way to say thanks, and the app works the same either way.

## License

The app is under the MIT license. [LICENSE](LICENSE) has the original project's copyright notice next to this one's. The app also contains the Kotlin standard library and the Bergamot translator, which have their own licenses. [THIRD_PARTY.md](THIRD_PARTY.md) has the details, along with the services the app gets its data from.

Nova, Nocebo, Google, Discover, Google News, YouTube, Chrome, Android, Mozilla, Firefox, and the other names on this page belong to their owners. They're only here to say what the app works with.
