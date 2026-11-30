[app]
title = Main JARVIS
package.name = mainjarvis
package.domain = org.jarvis.main
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json
version = 1.0
requirements = python3,kivy
icon.filename = %(source.dir)s/icon_512.png
orientation = portrait
fullscreen = 0
android.permissions = INTERNET

[buildozer]
log_level = 2
warn_on_root = 1
