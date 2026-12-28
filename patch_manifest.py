# Adds the permissions the reminder app needs to the generated Android manifest.
p = "android/app/src/main/AndroidManifest.xml"
s = open(p, encoding="utf-8").read()
need = [
    ("android.permission.POST_NOTIFICATIONS", ""),
    ("android.permission.USE_EXACT_ALARM", ""),
    ("android.permission.SCHEDULE_EXACT_ALARM", ' android:maxSdkVersion="32"'),
    ("android.permission.RECEIVE_BOOT_COMPLETED", ""),
    ("android.permission.VIBRATE", ""),
    ("android.permission.WAKE_LOCK", ""),
]
add = ""
for name, extra in need:
    if name not in s:
        add += '    <uses-permission android:name="%s"%s />\n' % (name, extra)
s = s.replace("</manifest>", add + "</manifest>")
open(p, "w", encoding="utf-8").write(s)
print("Added permissions:\n" + add)
