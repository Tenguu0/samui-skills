# chatterbox-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · **العربية** · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

skill غير رسمي لـ Claude Code وCodex يشغّل نماذج Chatterbox من Resemble AI محليًا. ولّد الكلام بصوت مدمج أو استنسخ صوتًا من تسجيل.

## مقالات ذات صلة

- تجربة النموذج: [استنساخ الصوت مجانًا مع Chatterbox TTS على معالج حاسوب محمول](https://terryl.in/ar/blog/chatterbox-voice-cloning)
- مقارنة الأصوات المدمجة في TTS: [أصوات جاهزة: مقارنة 12 نموذجًا مفتوح المصدر لتحويل النص إلى كلام](https://terryl.in/ar/blog/open-source-tts-builtin-voices)
- مقارنة استنساخ الصوت: [استنساخ الصوت مجانًا: جرّبت 11 نموذجًا مفتوح المصدر](https://terryl.in/ar/blog/open-source-tts-voice-cloning)

## مستودعات ذات صلة

| المستودع | النموذج | مقال التجربة |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [استنساخ الصوت مجانًا مع VoxCPM2 حين أمزج العربية بالإنجليزية](https://terryl.in/ar/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [تحويل النص إلى صوت مجانًا: Kokoro TTS لدبلجة الألعاب بالإنجليزية](https://terryl.in/ar/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: استنساخ الصوت مجانًا لأغراض تجارية](https://terryl.in/ar/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [تجربة Fish Audio Drama 3: استنساخ الصوت بلا بطاقة مستقلة](https://terryl.in/ar/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: استنساخ الصوت بالذكاء الاصطناعي مجانًا على المعالج](https://terryl.in/ar/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: استنساخ الصوت، Intel GPU نحو 8 ثوانٍ للجملة](https://terryl.in/ar/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) ⭐ | Chatterbox | [استنساخ الصوت مجانًا مع Chatterbox TTS على معالج حاسوب محمول](https://terryl.in/ar/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS لاستنساخ الصوت: اختبار النطق بالصينية والإنجليزية](https://terryl.in/ar/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 لاستنساخ الصوت: مجاني حتى للاستخدام التجاري](https://terryl.in/ar/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice لاستنساخ الصوت بـ600 لغة: TTS غير تجاري](https://terryl.in/ar/blog/omnivoice-voice-cloning) |

## ما الذي يفعله

- يولّد الكلام بالإنجليزية والصينية ولغات أخرى.
- يضيف الضحك والقهقهة الخفيفة والسعال باستخدام Turbo.
- يعالج الجمل دفعة واحدة عبر `lines.json` ويولّد عدة نسخ باستخدام seed.
- يصدّر الصوت ويقارن النسخ في صفحة معاينة محلية.

## التثبيت

Claude Code

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.claude/skills/chatterbox-tts
```

Codex

```bash
git clone https://github.com/terrylinooo/chatterbox-tts ~/.agents/skills/chatterbox-tts
```

أو اطلب من الـ agent تثبيته.

```
Install this skill: https://github.com/terrylinooo/chatterbox-tts
```

لمشروع واحد فقط، انسخه بـ clone إلى `.claude/skills/chatterbox-tts` (Claude Code) أو `.agents/skills/chatterbox-tts` (Codex) داخل المشروع. أعد تشغيل الـ agent إذا لم يظهر الـ skill.

يتطلب Python 3.9+ و`git` و[`uv`](https://docs.astral.sh/uv/)، و`ffmpeg` للمعالجة اللاحقة وملفات MP3/OGG.

## الاستخدام

يفحص الـ agent نظامك ويعرض خطة الإعداد قبل أن يطلب الإذن بالتثبيت. وللاستنساخ يطلب تسجيلًا يحق لك استخدامه.

Claude Code

```
/chatterbox-tts doctor
/chatterbox-tts setup
/chatterbox-tts say "Welcome to the bar." in a calm voice
/chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
/chatterbox-tts clone from me.wav with turbo: "Can I keep a secret? [chuckle] A bartender keeps confidence."
/chatterbox-tts say "Bienvenue au bar." in French, as ogg for Godot
```

يدعم Codex الرمز `$` أو قائمة `/skills`.

```
$chatterbox-tts doctor
$chatterbox-tts setup
$chatterbox-tts say "Welcome to the bar." in a calm voice
$chatterbox-tts clone my voice from me.wav and say "A bartender keeps confidence.", 3 versions
```

### أو قلها ببساطة

استخدم لغة عادية مع أي من الـ agent.

```
استنسخ صوتي من me.wav وقل "يفتح المتجر عند الفجر."
اقرأ هذه الجملة مع قهقهة خفيفة في المنتصف، 3 نسخ
سجّل أصوات جمل NPC الإنجليزية هذه على المعالج لديّ، بصيغة ogg لـ Godot
```

| الأمر الفرعي | ما الذي يفعله |
|---|---|
| `doctor` | فحص للقراءة فقط للنظام والأدوات وما هو مثبت |
| `setup` | يعرض خطة التثبيت ثم يثبّت بعد موافقتك (`--models nano,en` افتراضيًا) |
| `say` | يقرأ النص بصوت مدمج (`--model en` أو `multi` أو `zh`) |
| `clone` | يقرأ النص بصوت مستنسخ من تسجيلك (`--ref`؛ Nano افتراضيًا) |

افتح `index.html` في مجلد الإخراج للاستماع إلى النسخ. [ملفات الإخراج والخيارات](../references/models.md#generation)

## العتاد

تعمل كل النماذج على معالجات Linux بمعمارية x86-64. يمكن لمستخدمي Windows تشغيل الـ skill داخل WSL2 (Ubuntu). ويمكن لبطاقات NVIDIA استخدام `setup --backend cuda`. [الأزمنة ومتطلبات القرص](../references/hardware.md)

على macOS (Apple Silicon) تعمل كل النماذج على GPU عبر `mps`.

## ما لا يستطيع فعله

- قراءة الجمل الصينية الممزوجة بالإنجليزية بشكل موثوق. [نتائج الاختبار](../references/models.md#test-results)
- اتباع تعليمات المشاعر مثل "قلها بغضب". استخدم نبرة التسجيل المرجعي أو `--exaggeration`.
- استخدام صوت مدمج مع Nano أو Turbo.
- مطابقة سرعة التسجيل المرجعي تمامًا. [إرشادات التسجيل](../references/models.md#reference-recording)
- التصدير دون علامة Perth المائية.

## الترخيص

- ملفات الـ skill مرخّصة بموجب [MIT](../LICENSE).
- كود Chatterbox وأوزانه مرخّصة بموجب MIT وتسمح بالاستخدام التجاري. [تفاصيل الترخيص والعلامة المائية](../references/license.md)

## المزيد من المؤلف

أدوات ذكاء اصطناعي لتطوير الألعاب بـ 15 لغة. <https://terryl.in/ar/blog>
