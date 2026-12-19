# وصفات التنفيذ: ffmpeg وPIL

كل ما هنا مجرّب في بيئتنا (ffmpeg 8.1 + Python 3 + Pillow مع raqm).

## 0. الخطوط

```bash
mkdir -p ~/.fonts && cp assets/fonts/*.ttf ~/.fonts/ && fc-cache -f >/dev/null
```

أو مرّر المجلد لـffmpeg مباشرة: `fontsdir=assets/fonts`.

تحقّق أن الخط العربي يُشكّل حروفه صحيحة (لا حروف مقطّعة):

```bash
python3 -c "from PIL import features; print('raqm', features.check('raqm'))"
```

يجب أن يطبع `raqm True`. إن طبع `False` فالنص العربي سيخرج مقطّعاً — لا تسلّم شيئاً قبل إصلاحه.

## 1. النص العربي في PIL (الطريقة التي تعمل)

```python
from PIL import Image, ImageDraw, ImageFont
AR = dict(direction="rtl", language="ar")
f = ImageFont.truetype("assets/fonts/NotoKufiArabic-Black.ttf", 112)
img = Image.new("RGB", (1920, 1080), (10, 12, 16))
d = ImageDraw.Draw(img)
d.text((960, 470), "من يملك مضيق جبل طارق؟", font=f, fill=(255, 255, 255), anchor="ma", **AR)
```

**قاعدة الوضع:** عند `anchor="ls"` يرسم PIL النص من النقطة إلى اليمين. لذلك لسطر متمركز:

```python
total = f.getlength(text, direction="rtl", language="ar")
x0 = 1920/2 - total/2
d.text((x0, y), text, font=f, fill="white", anchor="ls", **AR)
```

**كلمة ملوّنة داخل سطر:** ارسم كل كلمة على حدة من اليمين إلى اليسار:

```python
space = f.getlength(" ")
total = sum(f.getlength(w, **AR) for w, _ in words) + space*(len(words)-1)
x = 1920/2 + total/2
for w, color in words:                     # أول كلمة هي الأيمن
    wl = f.getlength(w, **AR)
    d.text((x - wl, y), w, font=f, fill=color, anchor="ls", **AR)
    x -= wl + space + 4                    # +4 لتفادي التلاصق
```

لا تستعمل `anchor="ra"` مع RTL — يعكس ترتيب الكلمات.

## 2. منحنى تسارع (easing) يدوياً

```python
def ease_out_expo(t):   # دخول
    return 1 - 2 ** (-10 * t)

def ease_out_cubic(t):  # عدّاد
    return 1 - (1 - t) ** 3

def ease_in_out_sine(t):  # تقريب الخريطة
    import math
    return -(math.cos(math.pi * t) - 1) / 2
```

ولّد إطاراً لكل قيمة، لا تعتمد على `fade` وحدها.

## 3. تركيب بطاقة PNG فوق الفيديو (بشفافية وتلاشي)

```bash
ffmpeg -y -i base.mp4 -loop 1 -i card.png -filter_complex \
"[1:v]format=rgba,fade=t=in:st=0:d=0.35:alpha=1,fade=t=out:st=1.95:d=0.30:alpha=1[ov]; \
 [0:v][ov]overlay=0:0:enable='between(t,0,2.25)'" \
-c:v libx264 -crf 18 -pix_fmt yuv420p out.mp4
```

للشريط السفلي نفس الطريقة مع `overlay=0:0` (الشريط نفسه يحتوي موضعه في الصورة).

## 4. تقريب الخريطة (zoom)

```bash
ffmpeg -y -loop 1 -i map.png -vf \
"zoompan=z='1+0.6*(${t}/3)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps=30" \
-t 3 -c:v libx264 -crf 18 map_zoom.mp4
```

للتقريب على نقطة معيّنة بدّل `x`/`y` بإحداثيات النقطة:
`x='(px*iw/1920)-(iw/zoom/2)'` و`y='(py*ih/1080)-(ih/zoom/2)'`.

## 5. العدّاد الرقمي

PIL لكل إطار (الأدق، ويسمح بالفاصلة):

```python
for i, v in enumerate(values):          # values = القيم المحسوبة بـeaseOutCubic
    txt = f"{int(v):,}"                 # 36,828,330
    ...                                  # ارسم ثم احفظ frames/%04d.png
```

`drawtext` في ffmpeg يصلح للأرقام فقط (لا تشكيل عربي):

```bash
ffmpeg -f lavfi -i color=c=0x090B0F:s=1920x1080:d=3 -vf \
"drawtext=fontfile=assets/fonts/IBMPlexSansArabic-Bold.ttf:text='%{eif\:min(t*24552220\,36828330)\:d}':fontsize=200:fontcolor=white:x=(w-text_w)/2:y=400" \
-frames:v 90 counter.mp4
```

لكن بلا فواصل الآلاف. للعرض النهائي استعمل PIL.

## 6. السبتيتر

**تحذير مقيس:** `subtitles=file.ass` في ffmpeg عندنا أخرج الحروف العربية مقطّعة (libass + Cairo). قبل الاعتماد عليه:

```bash
ffmpeg -y -f lavfi -i color=c=black:s=1920x1080 -vf "subtitles=cap.ass:fontsdir=assets/fonts" -frames:v 1 check.png
```

ثم افتح `check.png` بعينك. إن كانت الحروف مقطّعة:

- الحل 1: ارسم السبتيتر بـPIL إطاراً بإطار (يضمن الشكل والتوقيت).
- الحل 2: استعمل خطاً آخر في ASS (Noto Sans Arabic) وأعد الفحص.
- الحل 3: أخرج السبتيتر كـPNG sequence من Aegisub/Subtitle Edit على جهاز آخر.

هيكل ASS سليم:

```
[Script Info]
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Noto Sans Arabic,64,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,3.5,1.5,2,200,200,300,1
```

`MarginV: 300` يعني الكتلة على ارتفاع 300 px من الأسفل. لون ASS بصيغة `&HAABBGGRR`: السماوي `#00F3FF` = `&H00FFF300`.

## 7. المسار المتقطع

```python
def dash(p0, p1, progress, dash=26, gap=18, width=6):
    # ارسم الجزء المقطوع من p0 إلى p1 حسب progress (0..1)
    ...
```
احفظ إطاراً لكل قيمة progress. 200 كم ≈ 0.35 ث ≈ 10 إطارات.

## 8. تسلسل الصور إلى فيديو

```bash
ffmpeg -y -framerate 30 -i frames/%04d.png -c:v libx264 -crf 18 -pix_fmt yuv420p out.mp4
```

## 9. الموسيقى تحت الصوت

```bash
ffmpeg -y -i voice.wav -i music.wav -filter_complex \
"[1:a]volume=-26dB[m];[0:a][m]amix=inputs=2:duration=first:dropout_transition=0[a]" \
-map "[a]" mix.wav
```

## 10. فحص سريع قبل التسليم

```bash
# إطارات من كل عنصر
for t in 1.0 12.5 28.0; do ffmpeg -y -ss $t -i out.mp4 -frames:v 1 check_$t.png; done
```

افتح كل إطار بعينك: الموضع، الخط، اللون، الهامش، ووجود عنصر واحد فقط.

## 11. سكربت جاهز

`scripts/mg_card.py` يولّد: بطاقة عنوان، شريط اسم، إطار رقم. الاستعمال:

```bash
python3 scripts/mg_card.py title  --text "من يملك مضيق جبل طارق؟" --kicker "المضائق" --out card.png
python3 scripts/mg_card.py lower  --name "المراسل" --role "مراسل · الدار البيضاء" --out l3.png
python3 scripts/mg_card.py number --value 36828330 --label "سكان المغرب" --source "إحصاء 2024" --out num.png
```

كلها تُنتج PNG بشفافية جاهزاً للتركيب بـ`overlay`.
