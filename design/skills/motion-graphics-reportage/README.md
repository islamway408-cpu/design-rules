# الموشن جرافيك في الروبورتاج — حزمة مهارة

نظام كامل لموشن جرافيك الروبورتاج العربي، مبني على ما تفعله الجزيرة والبي بي سي، ومقيس لسير عملنا (ffmpeg + Python، بلا أدوبي).

## ما في الحزمة

```
SKILL.md                  القواعد والملخص — يُقرأ أولاً
plugin.json               بيانات الحزمة
references/
  01-elements.md          العناصر السبعة: موضع، مقاس، دخول، خروج، أخطاء
  02-typography.md        الخطوط، المقاسات، الألوان، قواعد RTL، الهوامش
  03-motion-timing.md     المدد، منحنيات التسارع، ترتيب الظهور، الصوت
  04-map-system.md        الخريطة: بيانات، إسقاط، طبقات، حركة، ممنوعات
  05-production-gate.md   البوابة (بحث ← سكريبت ← لقطات ← تقرير) وقواعد D1-D4
  06-ffmpeg-pil-recipes.md وصفات جاهزة: overlay، zoom، عدّاد، سبتيتر، تسلسل
assets/fonts/             8 خطوط عربية مجانية (SIL OFL) + رخصها
assets/examples/          5 إطارات نموذجية من النظام نفسه (فوق لقطات حقيقية، بلا خلفية كارت)
scripts/mg_card.py        مولّد بطاقة عنوان / شريط اسم / رقم
```

## التركيب

**Claude (الموقع أو التطبيق):** Settings ← Capabilities ← Skills ← Upload، وارفع ملف الـzip كما هو (SKILL.md في جذر الملف).

**Claude Code:** فك الضغط في مجلد مهاراتك:

```bash
mkdir -p ~/.claude/skills/motion-graphics-reportage
unzip motion-graphics-reportage.zip -d ~/.claude/skills/motion-graphics-reportage
```

**الخطوط:** انسخ `assets/fonts/*.ttf` إلى `~/.fonts/` ثم `fc-cache -f`، أو مرّر `fontsdir` لـffmpeg.

## أول استعمال

1. اقرأ `SKILL.md` كاملاً.
2. قبل أي فيديو: `references/05-production-gate.md` (البوابة إلزامية).
3. عند بناء عنصر: `01` للمواصفات و`03` للمدد.
4. جرّب السكربت:

```bash
python3 scripts/mg_card.py title --text "من يملك مضيق جبل طارق؟" --kicker "المضائق" --out card.png
```

## ملاحظات مقيسة في بيئتنا

- Pillow مع raqm يشكّل العربية صحيحاً. `subtitles` (libass) في ffmpeg أخرج الحروف مقطّعة مع Cairo — افحص أي سبتيتر بصرياً قبل التسليم.
- كل المقاسات على 1920×1080 و30 إطاراً. للشورت: ×0.9 وارفع الشريط السفلي إلى 18% من الأسفل.

## الترخيص

الكود والوثائق: MIT. الخطوط: SIL Open Font License 1.1 (انظر `assets/fonts/OFL-*.txt`).
