[app]
# (str) Title of your application
title = Currency Converter Pro

# (str) Package name
package.name = currency_converter

# (str) Package domain (needed for android/ios packaging)
package.domain = org.abdoudesigner

# (str) Source code where the main.py is located
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas,json,mp3

# (str) Application versioning
version = 1.0.0

# (list) Application requirements
# أضفنا المكتبات التي يحتاجها كودك بالضبط
requirements = python3,kivy==2.2.1,requests,urllib3,certifi,idna,charset-normalizer,kivmob,android

# (str) Supported orientations (landscape, portrait or all)
orientation = portrait

# (list) Permissions
# صلاحيات الإنترنت ضرورية لجلب الأسعار وعرض الإعلانات
android.permissions = INTERNET, ACCESS_NETWORK_STATE

# (int) Target Android API
android.api = 31

# (int) Minimum API your APK will support
android.minapi = 21

# (str) Android NDK version to use
android.ndk = 25b

# (bool) Use --private data storage (True) or --dir public storage (False)
android.private_storage = True

# (list) Android additionnal libraries (مهم لعمل KivMob)
android.gradle_dependencies = 'com.google.android.gms:play-services-ads:22.0.0'

# (list) The Android archs to build for
android.archs = arm64-v8a, armeabi-v7a

# (bool) Accept SDK license
android.accept_sdk_license = True

[buildozer]
# (int) Log level (0 = error only, 1 = info, 2 = debug)
log_level = 2

# (int) Display warning if buildozer is run as root
warn_on_root = 1
