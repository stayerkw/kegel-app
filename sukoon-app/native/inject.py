"""يضيف خدمة التشغيل في الخلفية إلى مشروع أندرويد الذي يولّده Capacitor لتطبيق سكون (يُشغَّل بعد cap add).
آمن للتكرار، ويتوقف البناء برسالة واضحة إن لم يجد ما يتوقعه."""
import os, re, shutil, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
APP = sys.argv[1] if len(sys.argv) > 1 else 'android/app/src/main'

def fail(msg):
    sys.exit('inject.py: ' + msg)

jdst = os.path.join(APP, 'java/com/hamedaldahash/sukoon')
if not os.path.isdir(jdst):
    fail('لم يُعثر على مجلد الحزمة ' + jdst)
for f in os.listdir(os.path.join(ROOT, 'java')):
    shutil.copy(os.path.join(ROOT, 'java', f), jdst)
for d in os.listdir(os.path.join(ROOT, 'res')):
    dst = os.path.join(APP, 'res', d); os.makedirs(dst, exist_ok=True)
    for f in os.listdir(os.path.join(ROOT, 'res', d)):
        shutil.copy(os.path.join(ROOT, 'res', d, f), dst)

mp = os.path.join(APP, 'AndroidManifest.xml')
m = open(mp, encoding='utf-8').read().replace('\r\n', '\n')
for p in ['FOREGROUND_SERVICE', 'FOREGROUND_SERVICE_MEDIA_PLAYBACK', 'POST_NOTIFICATIONS', 'WAKE_LOCK']:
    if f'android.permission.{p}"' not in m:
        m = m.replace('</manifest>', f'    <uses-permission android:name="android.permission.{p}" />\n</manifest>', 1)
svc = '        <service android:name=".SukoonService" android:exported="false" android:foregroundServiceType="mediaPlayback" />\n'
if 'SukoonService' not in m:
    if '</application>' not in m:
        fail('لم يُعثر على </application>')
    m = re.sub(r'([ \t]*)</application>', svc + r'\1</application>', m, count=1)
open(mp, 'w', encoding='utf-8').write(m)
print(m)
