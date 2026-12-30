# What has been tested

[Back to the main page](../README.md)

- **On a real phone with Nova Launcher:** the feed opens and works on one phone so far. So does the reading view. So do hiding the status bar while you read, looking up a word, highlights, Play next, and the tip about Marmalade TTS in the settings. Not confirmed there yet: blocking a source, the smaller text sizes, the button back to the top, searching inside saved stories, the Update button, the briefing, following along with the voice, the home screen widget, and *My feed* stories in Discover. If you try it on yours, please open an [issue](https://github.com/reaperc/feed-for-nova/issues) and say how it went, with your phone and Nova version.
- **In a simulated Android 15:** 261 tests pass. Most are the ones from Feed for Nocebo, run with Nova in Nocebo's place. The others cover what's special here: Nova's way of connecting, refusing every other app, the warning before Google's sign-in, and finding its own new versions on GitHub.
- **On sample pages:** 33 separate scripts check the pages, such as layout, the row of icons, feed styles, readable menus, ads, loading more stories, and finding the article on pages that are built in different ways. One of them runs the reading view's code exactly the way the app does. Both apps use the same pages.
- **On a phone in Feed for Nocebo:** the shared parts have been used there. [Its tests page](https://github.com/reaperc/feed-for-nocebo/blob/main/docs/testing.md) says which ones.
