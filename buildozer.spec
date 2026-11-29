[app]
title = SirenApp
package.name = sirenapp
package.domain = org.test
source.dir = .
source.include_exts = py,wav
version = 1.0
requirements = python3,kivy,pyjnius
orientation = portrait
android.permissions = MODIFY_AUDIO_SETTINGS
android.api = 36
android.minapi = 24
android.ndk = 29
android.accept_sdk_license = True
android.archs = arm64-v8a
p4a.branch = develop

[buildozer]
log_level = 2
warn_on_root = 0
