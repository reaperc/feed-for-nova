package com.custom.glassdiscover.bridge

/** What differs between launchers. This one is for Nova Launcher. */
object Launcher {
    /** Only this app may drive the overlay. */
    val PACKAGES = setOf("com.teslacoilsw.launcher")
    const val PACKAGE = "com.teslacoilsw.launcher"
    const val NAME = "Nova Launcher"

    const val APP = "Feed for Nova"
    const val AGENT = "FeedForNova"
    const val FILES = "feed-for-nova"
    const val ORIGIN = "https://com.teslacoilsw.launcherclientproxy/"

    const val HAS_BRIDGE = false
    const val HAS_RELEASES = false
    /** Nova doesn't connect to an app without android:debuggable, so the manifest has it. */
    const val OPEN_TO_DEBUGGING = true
}
