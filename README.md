# قواعد التصميم — Design Rules

مستودع واحد فيه **هوية التصميم** و**المهارات** اللي كيستعملوها الوكلاء باش يبنبو تطبيقات وفيديوهات
بنفس الشكل ونفس القواعد. أي وكيل كيبني تطبيق ولا موشن غرافيك كيقرا من هنا قبل ما يبدا.

> One repo with the design identity (colours, type, RTL, motion) and the skills that use it:
> a file-cabinet app over static hosting, and the Arabic reportage motion-graphics system.
> Public on purpose: any agent can read it.

## شنو كاين

```
design/
  tokens.md                     الهوية: الألوان، الخطوط، المقاسات، RTL، الحركة
  ia.md                         المعلوماتية (IA): كيفاش كتترتب الشاشات والتنقّل
  skills/motion-graphics-reportage/   حزمة موشن غرافيك الروبورتاج (SKILL.md + مراجع + خطوط + سكريبت)
skills/
  file-cabinet-app/             مهارة بناء تطبيق ملفات فوق استضافة ساكنة (Drive-like)
    SKILL.md
    references/manifest-and-hosting.md    سكيما الفهارس + surge pull/publish + فخ CORS
    references/ia-navigation.md           الشاشات، التنقّل، الحالات، اللمس
    references/design-tokens-rtl.md       التوكنز مطبّقة على التطبيق
    references/sources.md                 المراجع الحقيقية (Drive/Dropbox/Nextcloud/أنماط UI)
    scripts/make_manifest.py              كيبني _manifest.json ديال مشروع
    scripts/make_index.py                 كيبني projects.json + نسخ محلية للفهارس
    assets/titles.example.json            صيغة قواعد الأسماء
examples/
  khazna/                       التطبيق اللي تبنى بهاد المهارة (كود كامل + روابط حيّة)
```

## كيفاش يستعملو الوكيل

1. اقرا `design/tokens.md` و`design/ia.md` — هوما القاعدة.
2. اقرا `SKILL.md` ديال المهارة اللي كتخص المهمة (تطبيق ولا فيديو).
3. رجع للمراجع اللي كيسميهم الـ`SKILL.md` قبل التنفيذ، ماشي من بعد.
4. تحقق بالعين: سكرينشوت للشاشات، ولا فريم من الفيديو، قبل ما تقول «واجد».

التفاصيل فـ`AGENTS.md`.

## المثال الحيّ

- التطبيق: https://raff-khazna.surge.sh
- الكود: `examples/khazna/`
- الفهارس اللي كيقراها: https://raff-books.surge.sh/_manifest.json · https://raff-sawt.surge.sh/_manifest.json

## الرخصة

- الكود والسكريبتات: MIT.
- الخطوط: SIL Open Font License (شوف `design/skills/motion-graphics-reportage/assets/fonts/OFL-*.txt`)،
  وCairo وAmiri فـ`examples/khazna/fonts/` من Google Fonts بنفس الرخصة.
