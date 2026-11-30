[app]
title = JARVIS AI
package.name = jarvisai
package.domain = org.jarvisai
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,json,db,sh
version = 1.0
requirements = python3,kivy
orientation = portrait
fullscreen = 0
android.permissions = INTERNET
android.api = 33
android.minapi = 21
android.ndk = 25b
android.accept_sdk_license = True
icon.filename = %(source.dir)s/mini_jarvis_logo.png

[buildozer]
log_level = 2
warn_on_root = 1
