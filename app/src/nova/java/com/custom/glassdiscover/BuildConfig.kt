package com.custom.glassdiscover

/** Keep in sync with app/src/nova/AndroidManifest.xml. DEBUG stays off, although Android may look into this app. */
object BuildConfig {
    const val DEBUG = false
    const val VERSION_NAME = "1.1"
    const val VERSION_CODE = 41
    /** What the number of version 0.0 would be: see Updates.name. This app counts its own, so 40 is 1.0. */
    const val NAMED_FROM = 30
}
