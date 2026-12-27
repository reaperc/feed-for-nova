package com.custom.glassdiscover.bridge

/**
 * What differs between launchers. This one is for Nocebo Launcher. The Nova version has another file in this place,
 * at app/src/nova, and shares everything that isn't there.
 */
object Launcher {
    /** Only these apps may drive the overlay. */
    val PACKAGES = setOf("boo.noce.launcher", "boo.noce.launcher.dev")
    const val PACKAGE = "boo.noce.launcher"
    const val NAME = "Nocebo Launcher"

    const val APP = "Feed for Nocebo"
    /** What this app calls itself when it asks a site for its feed. */
    const val AGENT = "FeedForNocebo"
    /** How the files that the app offers to save begin. */
    const val FILES = "feed-for-nocebo"
    /** YouTube's player wants to know which app it plays in. */
    const val ORIGIN = "https://boo.noce.companion/"

    /** Nocebo gets the overlay through a bridge. Other launchers take it right from the service. */
    const val HAS_BRIDGE = true
    /** Whether this app has releases of its own on GitHub, to look for newer ones and to report problems. */
    const val HAS_RELEASES = true
    /** Whether Android lets a computer with USB debugging into this app's data. Then a sign-in needs a warning first. */
    const val OPEN_TO_DEBUGGING = false
}
