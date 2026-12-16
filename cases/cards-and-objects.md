# Cards and hidden objects

[← README](../README.md) · [中文](../README.zh-CN.md) · [JSON](../data/cases.json) · [All References](references.md)

> **What is hidden:** Card faces and objects inside fists  
> **Summary:** Failed a card-cut test; the main Go-stone demo carried an entertainment-skit disclaimer.

## Index

| Mark | Case | Author | Date | Source |
|---|---|---|---|---|
| ❌ | [Cutting a deck of cards](#zimubang-cut-deck) | 字母榜 | Dec 2026 | [Original](https://www.zhihu.com/question/2079054472190469850/answer/2116322388166165958) |
| 🎬 | [23-round riffle shuffle tracking](#zheryouliao-23-shuffle) | 这儿有料 | Dec 15 | [Original](https://www.bilibili.com/video/BV1i5UAzgExr/) |
| ⚠️ | [Go nigiri (stones inside closed fist)](#yike-go-nigiri) | 弈客万里行 | Dec 16 | [Original](https://www.bilibili.com/video/BV1o6UMzoEea/) |

<a id="zimubang-cut-deck"></a>
## ❌ Cutting a deck of cards

- **Author:** 字母榜 (Dec 2026)
- **Models:** GPT-6.3 Astra
- **Original link:** [https://www.zhihu.com/question/2079054472190469850/answer/2116322388166165958](https://www.zhihu.com/question/2079054472190469850/answer/2116322388166165958)
- **Given:** Starting deck order plus video of the cut.
- **Hidden:** Face of the top card after cut.
- **Reported result:** Guessed 8 of hearts (16th card) instead of 10 of spades (11th card).
- **Caveats:** Clean miss.
- **Links & follow-ups:** [36Kr](https://eu.36kr.com/zh/p/4113471639799298)

<a id="zheryouliao-23-shuffle"></a>
## 🎬 23-round riffle shuffle tracking

- **Author:** 这儿有料 (Dec 15)
- **Models:** GPT-6.3 Astra
- **Original link:** [https://www.bilibili.com/video/BV1i5UAzgExr/](https://www.bilibili.com/video/BV1i5UAzgExr/)
- **Given:** Video of 23 shuffles without flipping cards face-up.
- **Hidden:** Card positions.
- **Reported result:** Claimed Astra tracked interleave order across 23 rounds.
- **Caveats:** Single unverified clip.

<a id="yike-go-nigiri"></a>
## ⚠️ Go nigiri (stones inside closed fist)

- **Author:** 弈客万里行 (Dec 16)
- **Models:** GPT-6.3 Astra
- **Original link:** [https://www.bilibili.com/video/BV1o6UMzoEea/](https://www.bilibili.com/video/BV1o6UMzoEea/)
- **Given:** Video of fist holding Go stones.
- **Hidden:** Odd or even stone count inside fist.
- **Reported result:** Description explicitly states it is an entertainment skit, not a real test ("本片为趣味演绎,非产品实测").
- **Caveats:** Included so readers do not cite the clip as real evidence.
