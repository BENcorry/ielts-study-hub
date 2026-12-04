# No shrinking enabled; keep WebView JS interfaces intact if added later.
-keepclassmembers class * {
    @android.webkit.JavascriptInterface <methods>;
}
