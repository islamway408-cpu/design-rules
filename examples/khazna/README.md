# examples/khazna — تطبيق «خزانة»

تطبيق ملفات فوق استضافة ساكنة، مبني بهاد المستودع: كيقرا `projects.json`، من بعد `_manifest.json`
ديال كل مشروع، وكيعرض الملفات مع تشغيل صوت، عارض صور، بحث عام، وتحميل.

- حيّ: https://raff-khazna.surge.sh
- ثلاث لغات: العربية (RTL) · English · Français (LTR)، مع `?lang=ar|en|fr` فاي رابط.
- APK: https://raff-khazna.surge.sh/download/khazna-1.0.2.apk

## الملفات

```
index.html            الهيكل: شريط، مشغّل، sheet، عارض صور
app.css               التوكنز (حِبر/ليل/زليج) + المكوّنات
app.js                الراوتر، الجلب، البحث، المشغّل، العارض، التحميل
sw.js                 الفهارس من الشبكة أولاً، الواجهة stale-while-revalidate
manifest.webmanifest  PWA
projects.json         الفهرس العام (نموذج)
manifests/            نسخ محلية من فهارس المشاريع (تجاوز CORS)
fonts/  icons/        Cairo + Amiri + الأيقونات
```

## كيفاش تشغّلو

```bash
python3 -m http.server 8080     # من داخل المجلد
```

باش تعاود تبني الفهارس وتنشر، شوف `file-cabinet-app/SKILL.md` فمستودع `skills`.

## شنو تعلمنا منّو (وزيدو فالمهارة)

- الاستضافة الساكنة ما كتعطيش لائحة، فالفهرس كيتولّد من نسخة `surge pull` — ماشي من تخمين المسارات.
- ما كاينش CORS، فالفهارس كتنسخ محلياً.
- التحميل فالويب كيحاول blob، وإلا حل الصفحة؛ وفالـAPK كيمشي لـ`DownloadManager`.
- الـservice worker خاصو stale-while-revalidate، وإلا التحديثات كتبقى محبوسة.
