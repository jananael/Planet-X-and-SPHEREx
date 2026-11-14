# جولة على موقع SKYTRACE: شو بنعرض وشو بنحكي

لجنى. كل خطوة فيها: **وين تكبسي**، **شو تحكي للحكام (بالإنجليزي)**، و**الشرح بالعربي** إذا حد سأل.
(صفحة Visualization مش هون، لأنه في حدا تاني رح يشرحها.)

الموقع: https://skytrace-puce.vercel.app (أو http://localhost:3000 على الجهاز)
**قبل العرض بـ 10 دقائق:** افتحي https://skytrace-api-pwq3.onrender.com/api/health لحد ما يرد، وبعدين افتحي Vesta
مرة وحدة عشان الصور تنحفظ.

---

## 1. الصفحة الرئيسية (Home), 15 ثانية

**وين:** أول ما يفتح الموقع.

**احكي:**
> "The sky looks still, but it isn’t. NASA’s SPHEREx telescope maps the whole sky every six months, in 102 infrared
> colours. SKYTRACE lets anyone see what changed. Let’s start exploring."

**اكبسي:** Start Exploring.

**الشرح:** الصفحة بتقدم الفكرة: السماء بتتغير، وناسا عندها الصور، بس صعب تقارنيها. فوق في قائمة: Home، و Explorer،
و Observations & Results، و Visualization.

---

## 2. صفحة Explorer: اختيار المكان, 20 ثانية

**وين:** القائمة "How would you like to explore?"، وفيها 4 طرق:

| الخيار | شو بيعمل |
|---|---|
| **Explore with a guided story** | 3 قصص جاهزة: شي تحرك (Vesta)، شي تغيّر ضوءه (Mira)، أصغر من pixel (Barnard’s Star) |
| **Choose a suggested target** | 5 أهداف: Vesta، و 3I/ATLAS، و WISE 0855، و Barnard’s Star، و Mira |
| **Pick a point on the sky map** | خريطة سماء حقيقية. بتكبسي على أي نقطة، أو بتكتبي اسم جسم (مثلاً Sirius)، أو بتكبسي Andromeda / Orion / Pleiades |
| **Enter sky coordinates** | إحداثيات RA و Dec بالدرجات |

**احكي:**
> "You can start from a story, a famous object, the real sky map, or any coordinates. Let’s pick the asteroid Vesta."

**اكبسي:** Choose a suggested target ← **(4) Vesta**.

**الشرح:** RA و Dec زي خطوط الطول والعرض بس على السماء. كل هدف فيه تحت وصف قصير، وجملة "check" بتقول إذا اتأكدنا منه
على البيانات الحقيقية.

---

## 3. صفحة Observations & Results: الصور المتاحة, 15 ثانية

**وين:** بتفتح لحالها بعد ما تختاري الهدف.

**شو بيبين:**
- **عدد الصور والتواريخ:** مثلاً "4 images found / 1 reported date" لـ Vesta، من أرشيف ناسا (NASA/IPAC IRSA).
- **Detector band:** SPHEREx إله 6 كواشف (D1 لـ D6)، كل واحد بيشوف شريحة من الضوء تحت الأحمر. الموقع بيختار
  أنسب واحد تلقائياً.
- **Choose the dates:** بتختاري أي تواريخ بدك تقارنيها.

**احكي:**
> "SKYTRACE searched NASA’s archive and found the real SPHEREx images of this spot: here, two pictures of Vesta,
> three hours apart, on 13 July 2026."

**اكبسي:** View selected images.

---

## 4. العارض: Scientific view, 40 ثانية (أهم جزء)

**شو بيبين:** الصور الحقيقية، **كلها بنفس الاتجاه (الشمال لفوق)** و**بنفس مقياس السطوع**. هاد مهم لأنه SPHEREx بيصوّر
كل زيارة بزاوية مختلفة، فبدون هيك ما بتنفع المقارنة.

**الأدوات:**
| الأداة | شو بتعمل |
|---|---|
| **▶ Play** | بيبدّل بين الصور بسرعة (blink). الشي اللي بينط من مكانه هو اللي تحرك |
| **Compare** | خط بتسحبيه بين صورتين |
| **Difference** | بيطرح الصورة الأولى من الثانية. النجوم الثابتة بتختفي، والجسم المتحرك بيصير **نقطة بيضا ونقطة سودا** |
| **i** (فوق الصورة) | تفاصيل كل صورة: الوقت، والنطاق، والطول الموجي، والإصدار، واسم الملف الحقيقي |
| **Image settings & downloads** | Stretch (طريقة عرض السطوع)، وحجم المنطقة، و**تحميل GIF**، و**مشاركة الرابط** |

**احكي (وإنتِ مشغّلة Difference):**
> "Every image is aligned north-up and shown on the same brightness scale. In difference mode the fixed stars cancel
> out, and Vesta appears as a bright and a dark spot: where it is now, and where it was. It moved about 20 pixels,
> 124 arcseconds, in three hours."

---

## 5. مربع "What you are seeing", 15 ثانية

**وين:** تحت الصور مباشرة.

**شو بيبين:** 5 أسطر بكلام بسيط:
- **What:** شو هالصور، ومن أي تلسكوب.
- **When:** التواريخ، وكم بينهم.
- **Light:** الطول الموجي. وإذا الصور مش بنفس "اللون" بيطلع تحذير.
- **Change:** شو تغيّر. لـ Vesta: "تحرك 20 pixel لجهة الشرق بـ 3.2 ساعات، ومطابق لمساره من JPL Horizons".
- **Remember:** "هاد جسم معروف، مش اكتشاف".

**احكي:**
> "Under the images, SKYTRACE explains the data in plain words: what, when, which light, and what changed. And it
> always says when something is a known object, not a discovery."

---

## 6. Explain the data, 20 ثانية

**وين:** زر "Explain the data" فوق العارض.

**شو بيبين لـ Vesta:** فيديو قصير بيبين **المدار الحقيقي** لـ Vesta حول الشمس (من JPL Horizons)، ووين صوّره
SPHEREx، وبعدين الصور الحقيقية مع دائرة على المكان المتوقع.
لأي مكان تاني (مثلاً Mira): شرح خطوة خطوة للصور نفسها.

**احكي:**
> "Explain the data shows Vesta’s real orbit from JPL Horizons, when SPHEREx photographed it, and where it should be
> in each image."

---

## 7. Simple explanation, 20 ثانية

**وين:** زر "✨ Simple explanation" جنب "Scientific view".

**شو بيبين:**
- **لـ Vesta و 3I/ATLAS:** الجسم وهو بيمشي على **السماء الحقيقية** (نجوم وأبراج حقيقية) من 2020 لـ 2030. الماضي خط
  متصل، والمستقبل خط منقّط "predicted"، ومكتوب عليه **TODAY**.
- **لأي مكان تاني:** "قصة المكان": وين المكان بالسماء وقدام أي برج، وهل هو جوا درب التبانة، ومتى صوّره SPHEREx،
  وبأي ضوء، وبعدين شو تعمل.

**احكي:**
> "For everyone else, there is a simple explanation: Vesta travelling across the real night sky, year by year, past
> real constellations. Solid is the past, dotted is a prediction."

---

## 8. Evidence Story: محرك الكشف, 20 ثانية

**وين:** انزلي تحت، "Follow the evidence".

**شو بيبين:**
- **01 What did we observe?:** زر **Analyze This Region** بيشغّل محرك يزن على صور حقيقية. بيدوّر على نقاط سطوعها
  أعلى من الضجيج بـ 5 مرات على الأقل (SNR ≥ 5)، بيربطها بين الصور، وبيقارنها بالأجسام المعروفة.
- **02 Can we trust the evidence?:** جودة الصور، والمحاذاة، وتوافق الأطوال الموجية، ونسبة الخطأ. مثلاً بيقول كم pixel
  معلّمة TRANSIENT (أشعة كونية مثلاً).
- **03 What should we do next?:** الخطوة الجاية.
- **Candidate evidence dossiers:** كل مرشّح مع صوره وأرقامه، وزر "View Evidence in Images" بيفتح صوره بالعارض.

**احكي:**
> "Our detection engine looks for sources above five sigma, links them across images and checks them against known
> objects. Every candidate stays ‘pending validation’: we never call anything a discovery."

**انتبهي:** أول تحليل لمكان جديد بياخد **دقايق** (بينزّل صور كبيرة). جربيه على Vesta قبل العرض عشان ينحفظ.

---

## 9. القصص الموجّهة (اختياري، إذا في وقت)

**وين:** Explorer ← Explore with a guided story.

| القصة | الهدف | الفكرة |
|---|---|---|
| Something moved | Vesta | كويكب بيتحرك بساعات |
| Something changed | Mira | نجم ثابت بس ضوءه بيكبر وبيصغر (كل ~11 شهر) |
| Smaller than a pixel | Barnard’s Star | أسرع نجم، بيتحرك أقل من pixel كل 6 شهور، وبيبين بالـ Difference |

---

## أسئلة ممكن تنسألي عن الموقع

| السؤال | الجواب |
|---|---|
| Is the data real? | Yes. Every image comes live from NASA’s IRSA archive (SPHEREx DR1 + QR3). Orbits from JPL Horizons. |
| Why are images rotated/aligned? | SPHEREx rotates between visits; we reproject every image north-up so they can be compared. |
| Why does the wavelength change? | Each SPHEREx detector sees a range of infrared colours across its field; we read the exact wavelength from NASA’s calibration files. |
| Did you discover anything? | No. Vesta is a known asteroid; it proves the tool works. Candidates from the engine stay “pending validation”. |
| Why is it slow sometimes? | The first time, images download from NASA’s archive (5–30 s each); after that they are cached. |
