# Build it yourself

[Back to the main page](../README.md)

The code here is at the same level as version 37 of Feed for Nocebo, and it builds both apps. Everything they share is in `app/src/main`. What's different for Nova is in `app/src/nova`, and those files take the place of the ones with the same name.

There is no Gradle project. `build.sh` builds the APK with Ubuntu's Android tools and the Kotlin compiler, and the top of the file lists what it needs. Put `LAUNCHER=nova` in front to get the Nova app:

```bash
LAUNCHER=nova TC=/path/to/jars KEYSTORE=/path/key.p12 KEYPASS_FILE=/path/pass ./build.sh /path/to/build out.apk
```

The page checks in `test` run with Node.js and the `jsdom` package:

```bash
npm install jsdom
node test/story-tools-check.js
```

`test/FeedTest.java` holds the Android tests, written for JUnit 4 and Robolectric. [`test/nova`](../test/nova/README.md) turns them into the ones for Nova. There's no script for running them yet.

Android won't install your build over one that was signed with another key, like the one from the releases page. Uninstall that one first.

## How it connects to Nova

This comes from the source and notes of [Nova Rediscovery Companion](https://github.com/FrontLines/nova-rediscovery-companion) v1.0.3:

- Nova looks for the package `com.teslacoilsw.launcherclientproxy` and its service `GoogleOverlayProxyService`. No other name works, so only one feed app for Nova can be installed at a time.
- The service answers with an `ILauncherOverlay` right away. Nocebo needs one more step in between.
- Nova only connects if the app has `android:debuggable` turned on. The main page explains [what that means for you](../README.md#before-you-sign-in-to-google).

## What's different from Feed for Nocebo

- It only accepts Nova Launcher, and refuses every other app.
- It's open to debugging, so it warns you before you sign in to Google. Web debugging and Android's own app backup stay off.
- It doesn't look for updates, and it doesn't ask for the permission to install apps.
- It has its own name and icon. Backups and style codes work in both.
