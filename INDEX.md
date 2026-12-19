# خريطة المستودعات

كل مسؤولية فمستودع بوحدها، باش أي وكيل جديد يلقى بسهولة فين كيدير كلشي.

| المستودع | الرؤية | المسؤولية | شنو كاين |
| --- | --- | --- | --- |
| [`raff-al-nujum`](https://github.com/islamway408-cpu/raff-al-nujum) | خاص | تطبيق القراءة | مشروع أندرويد كامل + `android/app/src/main/assets/www/` |
| [`khazna`](https://github.com/islamway408-cpu/khazna) | عام | تطبيق خزانة الملفات | `www/` + مشروع أندرويد + سكريبتات البناء والنشر |
| [`books`](https://github.com/islamway408-cpu/books) | خاص | الكتب | `catalog.json`، نصوص `book.json`، `gloss.json`، الأغلفة، التوقيت، والصوت |
| [`skills`](https://github.com/islamway408-cpu/skills) | خاص | المهارات | `file-cabinet-app`، `motion-graphics-reportage` |
| [`channels`](https://github.com/islamway408-cpu/channels) | خاص | هوية القنوات | `قصة ومعلومة/` (identity + سكريبتات + أصول) |
| `design-rules` (هذا) | عام | نظام التصميم | `design/tokens.md`، `design/ia.md`، أمثلة، ومهارات مرجعية |

**المهارات فـ[`islamway408-cpu/skills`](https://github.com/islamway408-cpu/skills) (private).** هاد المستودع فيه الهوية فقط، بلا مهارات.

## قواعد ثابتة

- كل دفع كيدوز من وكيل الناشر. ما كاينش توكنات فأي مستودع.
- ما كاينش أسرار فالشجرة: لا `*.jks`، لا `keystore.properties`، لا `.env`، لا `.netrc`.
- ما كيتبدّلش visibility ديال شي مستودع بلا أمر صريح.
- كل نسخة APK كتخرج كـrelease فيه الـasset، وكيتم التحقق من الحجم وsha256 بالتنزيل من GitHub قبل أي «تم».
