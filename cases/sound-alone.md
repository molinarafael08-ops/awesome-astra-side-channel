# Sound alone

[← README](../README.md) · [中文](../README.zh-CN.md) · [JSON](../data/cases.json) · [All References](references.md)

> **What is hidden:** Entire scene (no video or occluded cup)  
> **Summary:** Strong on distinct sounds (engines, mahjong, echo gaps >=350 ms); dice-cup guessing fails most reruns.

## Index

| Mark | Case | Author | Date | Source |
|---|---|---|---|---|
| ⚠️ | [A die under a cup (1 hit vs. 5 misses)](#dice-under-cup) | @weiyux2021 & others | Dec 14–16 | [Original](https://x.com/weiyux2021/status/2132494564850282712) |
| 🎬 | [Water volume from pouring sound](#compass-water-volume) | 北斗导航Compass | Dec 15 | [Original](https://www.bilibili.com/video/BV1cWUwzLEv5/) |
| 🎬 | [Hot water pouring sound test](#quanquan-hot-water) | --圈圈-- | Dec 15 | [Original](https://www.bilibili.com/video/BV1E7UTzREje/) |
| 🎬 | [Scene rebuilt in code from 56s of sound](#lawery-56s-scene) | 金子 (@lawery_rolin) | Dec 12 | [Original](https://x.com/lawery_rolin/status/2131565952256930149) |
| 📊 | [Car faults from engine audio](#atareh-car-audio) | @atareh | Dec 13 | [Original](https://x.com/atareh/status/2132229301802295714) |
| 📊 | [Blind acoustic echolocation maze](#reddit-echolocation) | Reddit user (r/OpenAI) | Dec 13 | [Original](https://www.reddit.com/r/OpenAI/comments/1yjkq04/63astra_can_navigate_using_echolocation/) |
| 🎬 | [Mahjong clacking detected during a call](#raychui-mahjong-call) | Ray Chui (@raychuiai) | Dec 12 | [Original](https://www.youtube.com/watch?v=6p_uQrRhAF8) |
| 🎬 | [Desk-tapping "piano" song and wrong note](#kazike-desk-piano) | 数字生命卡兹克 | Dec 16 | [Original](https://c.m.163.com/news/a/LE9L1P2600097U7T.html) |

<a id="dice-under-cup"></a>
## ⚠️ A die under a cup (1 hit vs. 5 misses)

- **Author:** @weiyux2021 & others (Dec 14–16)
- **Models:** GPT-6.3 Astra
- **Original link:** [https://x.com/weiyux2021/status/2132494564850282712](https://x.com/weiyux2021/status/2132494564850282712)
- **Given:** Audio/video of shaking a die inside an opaque cup.
- **Hidden:** Final die face inside cup.
- **Reported result:** Viral clip guessed 3 on 3 (1/6 chance). Misses: TVBS, Phoenix Tech, 翼枫, 超侠NuCris (90k sims), 15460690963_bili. Whoops SEO hit with 1,800 sims.
- **Caveats:** 宝玉 (@dotey) questioned whether viral simulation overlays were generated post-hoc.
- **Links & follow-ups:** [TVBS miss](https://news.tvbs.com.tw/life/4065744) · [Phoenix Tech miss](https://pingce.ifeng.com/c/8yu5mxaD3tH) · [翼枫 Zhihu](https://www.zhihu.com/question/2115698343007593278/answer/2116109643785180154#comment-11636807334) · [超侠 90k miss](https://www.bilibili.com/video/BV167UuzaEER/) · [Bili miss](https://www.bilibili.com/video/BV1L8U3zAEkQ/) · [北荒孤鳩](https://www.bilibili.com/video/BV1eEUAzqEMJ/) · [Whoops SEO](https://seo.whoops.com.tw/gpt-6-3-astra-multimodal-physics-verification/) · [李莫游](https://www.bilibili.com/video/BV1WVUFz5Ey7/) · [dotey critique](https://x.com/dotey/status/2132919690213441783)

<a id="compass-water-volume"></a>
## 🎬 Water volume from pouring sound

- **Author:** 北斗导航Compass (Dec 15)
- **Models:** GPT-6.3 Astra
- **Original link:** [https://www.bilibili.com/video/BV1cWUwzLEv5/](https://www.bilibili.com/video/BV1cWUwzLEv5/)
- **Given:** Audio of water pouring into a cup.
- **Hidden:** Measuring cup scale.
- **Reported result:** Estimated 200 and 240 mL against ~200 and 250 mL on the cup.
- **Caveats:** Single clip.

<a id="quanquan-hot-water"></a>
## 🎬 Hot water pouring sound test

- **Author:** --圈圈-- (Dec 15)
- **Models:** GPT-6.3 Astra
- **Original link:** [https://www.bilibili.com/video/BV1E7UTzREje/](https://www.bilibili.com/video/BV1E7UTzREje/)
- **Given:** Audio of pouring water.
- **Hidden:** Water temperature.
- **Reported result:** Audio test distinguishing hot water from pouring pitch.
- **Caveats:** Single clip.

<a id="lawery-56s-scene"></a>
## 🎬 Scene rebuilt in code from 56s of sound

- **Author:** 金子 (@lawery_rolin) (Dec 12)
- **Models:** GPT-6.3 Astra
- **Original link:** [https://x.com/lawery_rolin/status/2131565952256930149](https://x.com/lawery_rolin/status/2131565952256930149)
- **Given:** 56 seconds of audio with no text description.
- **Hidden:** Original video footage.
- **Reported result:** Rebuilt the scene in code; side-by-side comparison posted with no scoring.
- **Caveats:** No quantitative evaluation.

<a id="atareh-car-audio"></a>
## 📊 Car faults from engine audio

- **Author:** @atareh (Dec 13)
- **Models:** GPT-6.3 Astra
- **Original link:** [https://x.com/atareh/status/2132229301802295714](https://x.com/atareh/status/2132229301802295714)
- **Given:** Six audio-only clips of faulty cars, each in a fresh chat.
- **Hidden:** Car model and fault.
- **Reported result:** First guess right on 5/6 (6/6 by second try); only 2 of 6 faults confirmed by teardown.
- **Caveats:** Later spun into carnoise.app.
- **Links & follow-ups:** [Write-up](https://www.makenomistakes.com/guides/astra-car-mechanic-test) · [Clash Report](https://clashreport.com/world/articles/gpt-6-3-astra-diagnoses-cars-audio-68ny5yvityk) · [carnoise.app](https://carnoise.app)

<a id="reddit-echolocation"></a>
## 📊 Blind acoustic echolocation maze

- **Author:** Reddit user (r/OpenAI) (Dec 13)
- **Models:** GPT-6.3 Astra
- **Original link:** [https://www.reddit.com/r/OpenAI/comments/1yjkq04/63astra_can_navigate_using_echolocation/](https://www.reddit.com/r/OpenAI/comments/1yjkq04/63astra_can_navigate_using_echolocation/)
- **Given:** Synthetic ping + echo audio clips only.
- **Hidden:** Grid maze layout.
- **Reported result:** Failed below ~200 ms; tracked delays >=350 ms (1–3% error at 5–10 s) and navigated a blind grid maze.
- **Caveats:** Also showed mono hearing and ~1 kHz pitch clustering.

<a id="raychui-mahjong-call"></a>
## 🎬 Mahjong clacking detected during a call

- **Author:** Ray Chui (@raychuiai) (Dec 12)
- **Models:** GPT-6.3 Astra, Claude Fable 5.2
- **Original link:** [https://www.youtube.com/watch?v=6p_uQrRhAF8](https://www.youtube.com/watch?v=6p_uQrRhAF8)
- **Given:** Simulated office call with faint background mahjong tile sounds.
- **Hidden:** Speaker's real location.
- **Reported result:** Astra spotted mahjong in 28 seconds directly from audio tokens.
- **Caveats:** Single staged test.

<a id="kazike-desk-piano"></a>
## 🎬 Desk-tapping "piano" song and wrong note

- **Author:** 数字生命卡兹克 (Dec 16)
- **Models:** GPT-6.3 Astra
- **Original link:** [https://c.m.163.com/news/a/LE9L1P2600097U7T.html](https://c.m.163.com/news/a/LE9L1P2600097U7T.html)
- **Given:** Finger taps on an office desk with no instrument audio.
- **Hidden:** Intended melody.
- **Reported result:** Reportedly named the melody and reproduced an intentional wrong note at the end.
- **Caveats:** Single demo reported via NetEase Tech.
