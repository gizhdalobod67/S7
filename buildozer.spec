[app]
title = Спецсигналы
package.name = sirenapp
package.domain = org.test
source.dir = .
source.include_exts = py,wav
version = 1.0
requirements = python3,kivy,pyjnius
orientation = portrait
android.permissions = MODIFY_AUDIO_SETTINGS
android.archs = arm64-v8a

[buildozer]
log_level = 2
