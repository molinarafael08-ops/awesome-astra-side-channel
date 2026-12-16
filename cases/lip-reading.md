# Lip reading

[← README](../README.md) · [中文](../README.zh-CN.md) · [JSON](../data/cases.json) · [All References](references.md)

> **What is hidden:** Audio track (muted video)  
> **Summary:** Raw model hits ~8% blind; rises to ~72% only by calling open-source lip-reading tools.

## Index

| Mark | Case | Author | Date | Source |
|---|---|---|---|---|
| 📊 | [Blind test on own 52s podcast clip](#volkov-podcast-lip) | Alex Volkov (ThursdAI) | Dec 16 | [Original](https://www.tokenpost.com/news/technology/76517) |
| 🎬 | [40 of 90 Chinese characters (with tools)](#op7418-40-of-90) | 歸藏 (@op7418) | Dec 13 | [Original](https://x.com/op7418/status/2132015279509328183) |
| ⚠️ | [Pacers courtside couple](#pacers-couple) | Alex (@alexmichael) | Dec 15 | [Original](https://x.com/alexmichael/status/2132910727107080670) |
| ⚠️ | [LeBron 2024 courtside clip](#kriskay-lebron) | Kris Kay (@thekriskay) | Dec 14 | [Original](https://x.com/thekriskay/status/2132498722500083835) |
| ⚠️ | [100% silent lip-reading claim, retracted](#caleb-retraction) | Caleb Eom (@calebfoundry) | Dec 13–14 | [Original](https://x.com/calebfoundry/status/2132211633027961219) |
| 🎬 | [Chinese dialect movie scenes (muted)](#chinese-dialect-lip) | 梅干菜烧饼不加肉 | Dec 15 | [Original](https://www.bilibili.com/video/BV1zjUuzAE9D/) |

<a id="volkov-podcast-lip"></a>
## 📊 Blind test on own 52s podcast clip

- **Author:** Alex Volkov (ThursdAI) (Dec 16)
- **Models:** GPT-6.3 Astra
- **Original link:** [https://www.tokenpost.com/news/technology/76517](https://www.tokenpost.com/news/technology/76517)
- **Given:** 52s silent clip (184 words) with audio stripped.
- **Hidden:** Spoken audio.
- **Reported result:** 8.2% (15/184) without tools; 71.7% after Astra ran 4 open-source lip-reading models and combined them.
- **Caveats:** Shows gap between raw visual perception and tool orchestration.
- **Links & follow-ups:** [MarsBit](https://news.marsbit.co/flash/20261216175115218873.html) · [EconoTimes](https://econotimes.com/GPT-6-3-Astra-Accuracy-Rises-From-8-2-to-71-7-After-Tool-Access-1787278)

<a id="op7418-40-of-90"></a>
## 🎬 40 of 90 Chinese characters (with tools)

- **Author:** 歸藏 (@op7418) (Dec 13)
- **Models:** GPT-6.3 Astra
- **Original link:** [https://x.com/op7418/status/2132015279509328183](https://x.com/op7418/status/2132015279509328183)
- **Given:** Muted speaking clip with tool access.
- **Hidden:** Spoken words.
- **Reported result:** 40/90 characters matched; author noted low accuracy and tool usage.
- **Caveats:** Single run.

<a id="pacers-couple"></a>
## ⚠️ Pacers courtside couple

- **Author:** Alex (@alexmichael) (Dec 15)
- **Models:** GPT-6.3 Astra
- **Original link:** [https://x.com/alexmichael/status/2132910727107080670](https://x.com/alexmichael/status/2132910727107080670)
- **Given:** Silent viral courtside footage.
- **Hidden:** Conversation audio.
- **Reported result:** Returned full dialogue, but couple had already told the press what they said.
- **Caveats:** Cannot separate lip reading from web/training knowledge.

<a id="kriskay-lebron"></a>
## ⚠️ LeBron 2024 courtside clip

- **Author:** Kris Kay (@thekriskay) (Dec 14)
- **Models:** GPT-6.3 Astra
- **Original link:** [https://x.com/thekriskay/status/2132498722500083835](https://x.com/thekriskay/status/2132498722500083835)
- **Given:** Famous 2024 silent courtside clip.
- **Hidden:** Audio.
- **Reported result:** ITavisen and Read My Lips AI noted the clip was transcribed online in 2024 and failed blind tests without hints.
- **Caveats:** No uncontaminated ground truth.
- **Links & follow-ups:** [ITavisen](https://itavisen.no/2026/12/16/ai-avslorer-pin-koder-passord-personvern/) · [Read My Lips AI](https://www.youtube.com/watch?v=6lnYL2c4Kb0)

<a id="caleb-retraction"></a>
## ⚠️ 100% silent lip-reading claim, retracted

- **Author:** Caleb Eom (@calebfoundry) (Dec 13–14)
- **Models:** GPT-6.3 Astra
- **Original link:** [https://x.com/calebfoundry/status/2132211633027961219](https://x.com/calebfoundry/status/2132211633027961219)
- **Given:** Clip presented as silent lip reading.
- **Hidden:** Audio.
- **Reported result:** After a Community Note, clarified a separate transcription service produced the text and Astra only edited it.
- **Caveats:** Author clarification on Dec 14.
- **Links & follow-ups:** [Clarification](https://x.com/calebfoundry/status/2132503593827627151) · [差生数码](https://www.youtube.com/watch?v=Vxv6zkmdtyc)

<a id="chinese-dialect-lip"></a>
## 🎬 Chinese dialect movie scenes (muted)

- **Author:** 梅干菜烧饼不加肉 (Dec 15)
- **Models:** GPT-6.3 Astra
- **Original link:** [https://www.bilibili.com/video/BV1zjUuzAE9D/](https://www.bilibili.com/video/BV1zjUuzAE9D/)
- **Given:** Audio stripped from famous movie clips.
- **Hidden:** Dialogue audio.
- **Reported result:** Claimed accurate lines and synthesized dialect dubs; famous scenes carry strong memorization risk.
- **Caveats:** Also see 沧溟客- and 白毛钢板萝莉大王 (explicitly disclaimed as guessing).
- **Links & follow-ups:** [沧溟客-](https://www.bilibili.com/video/BV1JLm2zvEm7/) · [白毛钢板萝莉大王](https://www.bilibili.com/video/BV1MVUKzBEaa/)
