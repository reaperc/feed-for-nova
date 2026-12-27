# What has been tested

[Back to the main page](../README.md)

- **On a real phone with Nova Launcher:** nothing yet. That's the one test that matters most, so if you try it, please open an [issue](https://github.com/reaperc/feed-for-nova/issues) and say how it went, with your phone and Nova version.
- **In a simulated Android 15:** 198 tests pass. Most are the ones from Feed for Nocebo, run with Nova in Nocebo's place. The others cover what's special here: Nova's way of connecting, refusing every other app, the warning before Google's sign-in, and never asking GitHub for updates.
- **On sample pages:** 25 separate scripts check the pages, such as layout, the row of icons, feed styles, readable menus, ads, and loading more stories. Both apps use the same pages.
- **On a phone in Feed for Nocebo:** the shared parts have been used there. [Its tests page](https://github.com/reaperc/feed-for-nocebo/blob/main/docs/testing.md) says which ones.
