# قواعد التصميم — Design Rules

هاد المستودع فيه **هوية التصميم** فقط: الألوان، الخطوط، المقاسات، RTL، والحركة.
المهارات اللي كتستعمل هاد الهوية كاينة فمستودع منفصل: [`skills`](https://github.com/islamway408-cpu/skills).

> One repo with the design identity only (colours, type, RTL, motion).
> The skills that use it live in the `skills` repo: a file-cabinet app over static hosting,
> and the Arabic reportage motion-graphics system. Public on purpose: any agent can read it.

## شنو كاين

```
design/
  tokens.md                     الهوية: الألوان، الخطوط، المقاسات، RTL، الحركة
  ia.md                         المعلوماتية (IA): كيفاش كتترتب الشاشات والتنقّل
examples/
  khazna/                       التطبيق اللي تبنى بمهارة file-cabinet-app (كود كامل + روابط حيّة)
INDEX.md                        خريطة المستودعات الستة
```

## كيفاش يستعملو الوكيل

1. اقرا `design/tokens.md` و`design/ia.md` — هوما القاعدة.
2. اقرا `SKILL.md` ديال المهارة اللي كتخص المهمة (تطبيق ولا فيديو) — المهارات فمستودع `skills`.
3. رجع للمراجع اللي كيسميهم الـ`SKILL.md` قبل التنفيذ، ماشي من بعد.
4. تحقق بالعين: سكرينشوت للشاشات، ولا فريم من الفيديو، قبل ما تقول «واجد».

التفاصيل فـ`AGENTS.md`.

## المثال الحيّ

- التطبيق: https://raff-khazna.surge.sh
- الكود: `examples/khazna/`
- الفهارس اللي كيقراها: https://raff-books.surge.sh/_manifest.json · https://raff-sawt.surge.sh/_manifest.json

## الرخصة

- الكود والسكريبتات: MIT.
- الخطوط: SIL Open Font License (شوف `motion-graphics-reportage/assets/fonts/OFL-*.txt` فمستودع `skills`)،
  وCairo وAmiri فـ`examples/khazna/fonts/` من Google Fonts بنفس الرخصة.
