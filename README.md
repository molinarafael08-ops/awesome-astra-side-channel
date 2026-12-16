# Awesome Astra Side Channel

> What the camera didn't show, the model inferred.

English | [中文](README.zh-CN.md)

GPT-6.3 Astra came out on December 11, 2026 and takes video and audio as native input. Within days people were posting clips in which it recovers things that were never on screen: handwriting from the top half of a pen, typed text from key sounds, a phone passcode from the back of the phone.

This list collects those tests. Each entry links the original post and says what was claimed and what is known about whether it holds up.

**Read these as claims.** Most entries are one clip from one person, with no success rate. Several fell apart when someone else tried them, and those are listed too.

| Mark | Meaning |
|---|---|
| ✅ | Replicated: someone else got a similar result |
| 📊 | Measured: several trials, with counts |
| 🎬 | Single clip: one self-reported run |
| ⚠️ | Disputed: failed replications, a correction, or a fact-check |
| ❌ | Miss: the model got it wrong |

## Contents

- [Handwriting and drawing](#handwriting-and-drawing)
- [Typing](#typing)
- [Phone passcode](#phone-passcode)
- [Lip reading](#lip-reading)
- [Light, reflections and covered cameras](#light-reflections-and-covered-cameras)
- [Pixelation and obscured text](#pixelation-and-obscured-text)
- [Sound alone](#sound-alone)
- [Cards and hidden objects](#cards-and-hidden-objects)
- [Same wave, not side channels](#same-wave-not-side-channels)
- [Coverage and fact-checks](#coverage-and-fact-checks)
- [Background](#background)
- [Related lists](#related-lists)
- [Contributing](#contributing)

## Handwriting and drawing

The pen tip and the paper stay out of frame. The model gets the hand, the top of the pen, and usually the sound.

- ⚠️ **Handwriting from hand motion and pen sound**. Saad ([@saad_im5](https://x.com/saad_im5/status/2131861614479769869)), Dec 12. One of the first widely shared clips. He says the model reconstructed what he wrote exactly, capitals included. The post doesn't show the text or the raw output, and [SMZDM](https://post.m.smzdm.com/p/arzlk3dz/) later reported that in an audio ablation on the same clip, Astra got 5/5 words with sound on vs. 1/5 with sound removed (a note later dropped from the original post).
- ✅ **"Hello World"**. Kai ([@hqmank](https://x.com/hqmank/status/2131982229488492833)), Dec 13. The camera shows only his hand and the top half of the pen. Astra returned "Hello World" with both capitals. It was a short phrase, written large and slowly.
- 🎬 **Chinese characters**. WangBooth ([@_wangbooth](https://x.com/_wangbooth/status/2131750398017012027)), Dec 12. Reports reproducing the test with a few written characters, using the sound and the path of the pen barrel.
- 🎬 **Letters and drawings**. Piotr Skalski ([@skalskip92](https://x.com/skalskip92/status/2132156440534270400)), Dec 13. Writing and drawings inferred from hand and pen movement. A demo with no accuracy figure. Coverage: [Tablet News](https://tablet-news.com/gpt-6-3-astra-tests-suggest-hand-movements-can-reveal-writing-outside-a-video-frame/).
- ⚠️ **Archival footage**. Piotr Skalski ([@skalskip92](https://x.com/skalskip92/status/2132499277264105716)), Dec 14. The same method on a 2019 video of Meghan Markle writing. Nobody has checked the reconstruction against the real text, and the person in the video did not agree to the test.
- 🎬 **Stick-figure doodle**. Ice Universe ([@UniverseIce](https://x.com/UniverseIce/status/2132086979034767730)), Dec 13. Pencil tip and paper out of frame. The model recovered the head, eyes, nose, smile, body and ears, and missed the eyebrows and hair. The 90/100 score is his own.
- 📊 **A, B, C or D under three conditions**. NFS360 ([Bilibili](https://www.bilibili.com/video/BV1ScCyzaEKE/)), Dec 13. Ten handwritten letters. Reports 10/10 with audio only, with silent video, and with both. One writer, one round.
- ❌ **Four characters, all wrong**. 蔡蔡TV ([Bilibili](https://www.bilibili.com/video/BV1mcCyzaEy8/)), Dec 13. A replication attempt in Chinese where the model missed every character.
- ❌ **Newsroom test**. [TVBS](https://news.tvbs.com.tw/life/4065744). Someone wrote "We are TVBS" and the model answered "I LOVE YOU" after about four minutes.
- 🎬 **Pen-motion clip**. Sky小羽 ([Bilibili](https://www.bilibili.com/video/BV1ftCUz8E6n/)), Dec 14. A 25-second test and one of the more widely viewed Chinese clips on the topic.
- 🎬 **"I'm better than Claude"**. Techguyver ([@techguyver](https://x.com/techguyver/status/2131599554143510807)), Dec 12. Pen tip and paper out of frame, audio on. Reportedly reconstructed the handwritten English phrase and redrew the strokes. Coverage: [The Code](https://thecode.media/gpt-63-astra-prochitala-rukopisnyj-tekst-ne-vidya-samu-nadpis/).
- 🎬 **Journalist replication: "第一财经" in 31 minutes**. 刘晓洁 ([Yicai](https://www.yicai.com/news/103484142.html) · [SecRSS](https://www.secrss.com/articles/96620)), Dec 16. 10-second clip (299 frames) with pen tip and paper out of frame, sound on, highest reasoning tier, single prompt. Reconstructed the trajectory and returned all four characters. Notes accuracy drops in noisy rooms.
- 📊 **Nine Chinese characters, 6 of 9 right**. 毛三说 ([Zhihu](https://zhuanlan.zhihu.com/p/2116216345616504767)), Dec 2026. 34-second clip with a fist covering the pen tip, no choices or character count given. Wrote 「你能给人拍宣传片吗」, Astra guessed 「你能给人物写传记吗」: 6 of 9 characters matched by position, changing the meaning.
- 🎬 **"Do not study hard" below the frame**. 卜寒兮 ([Zhihu](https://www.zhihu.com/question/2115698343007593278/answer/2115961480625628257)), Dec 2026. Pen tip and writing stayed below the bottom edge, sound on, partial pen barrel visible. Reportedly got "Do not study hard" in Codex.
- 🎬 **"南昌大学" in 12 minutes**. Yuumi ([NetEase Tech](https://c.m.163.com/news/a/LE9L1P2600097U7T.html) · [C114](https://www.c114.net.cn/industry/159136.html)), Dec 13. 10.4-second vertical Douyin clip with pen tip and paper out of frame, scratch audio on, run in Codex. Output "南昌大学" (4/4 characters) in 12m19s.
- ⚠️ **36Kr test: Tang poem hit, English cursive miss**. APPSO / 36Kr (reported by [KOCPC](https://www.kocpc.com.tw/archives/707409)), Dec 2026. With the hint "known to be Chinese", Astra took ~10 minutes to infer 「桃花潭水深千尺」 by aligning audio friction bursts with repeated water radicals (a famous poem). When the same author wrote cursive "Stay weird, be different", it missed the first half and returned only "be different".
- 🎬 **Audio-only handwriting (no video)**. 香草豐川祥 ([Bilibili](https://www.bilibili.com/video/BV1hQCXz8ENS/)), Dec 14, fed 44 seconds of pure pen-scratching audio with two hints ("Simplified Chinese" and "seven-character quatrain") and reports Astra named the whole poem. 史大队长 ([Bilibili](https://www.bilibili.com/video/BV1gqUFzZEdF/)), Dec 14, also reports a hit from writing audio alone.
- 🎬 **Additional Chinese pen-shaft replications (single clips)**. 傅盛 ([Bilibili](https://www.bilibili.com/video/BV1vrCDzbEjd/), Dec 14, complex English word); 超侠NuCris ([Bilibili](https://www.bilibili.com/video/BV153C1zyEDR/), Dec 13, 19s clip, 27m analysis, 9 English letters); HHR小胡 ([Bilibili](https://www.bilibili.com/video/BV1RZCSzZE4E/), Dec 14, 13 chars with character count given; warns familiar phrases are far easier than random text); 一个话剧爱好者 ([Bilibili](https://www.bilibili.com/video/BV1BHCkzgEPy/), Dec 13, 6/6 chars); TRIPFZ ([Bilibili](https://www.bilibili.com/video/BV1aqC2z1EbC/), Dec 13, 6m analysis); 欢乐时光就要来啦 ([Bilibili](https://www.bilibili.com/video/BV1UNC2zqE7H/), Dec 13, notes reliance on context and tracking-point adjustments).
- ⚠️ **Cross-model handwriting comparison and critique**. dycsrl ([Bilibili](https://www.bilibili.com/video/BV1r5CyzXEH4/)), Dec 13. Messy handwriting ("我爱中国") out of frame. Reports Astra needed 1.5 hours at maximum reasoning just for the first line, while Gemini replicated the test and even a local Qwen4 35B missed only one character.
- ❌ **Another full miss on hidden writing**. 七际_Sun ([Bilibili](https://www.bilibili.com/video/BV1cQCQzrEsD/)), Dec 14. Pen tip and text hidden; Astra failed to guess what was written.
- ⚠️ **V2EX user cross-model note**. idigger ([V2EX](https://www.v2ex.com/t/1264589)), Dec 14. Commented in a thread on pen-tip inference that in their test Claude Opus 5.5 succeeded where GPT-6.3 Astra failed; no clip or prompt log posted.
- 🎬 **8-second English pen-shaft clip**. 曹一凡同学 ([Bilibili](https://www.bilibili.com/video/BV15DCCzgEzA/)), Dec 13. Paper and pen tip out of frame; 8-second clip with partial pen barrel and scratch audio.
- 🎬 **Child's handwriting from pen-cap trajectory (13 minutes)**. 木妈 ([Xiaohongshu](https://www.xiaohongshu.com/explore/6b2002d6000000000901985d), cited in [SMZDM](https://post.m.smzdm.com/p/ae6o6053/)), Dec 2026. Video of a child writing with only pen-cap motion and scratch audio visible; Astra took 13 minutes to infer the text.
- ⚠️ **Pen-barrel stripe anchor leak**. Xiaohongshu creator ([Xiaohongshu](https://www.xiaohongshu.com/explore/6b215172000000001402385b), cited in [SMZDM](https://post.m.smzdm.com/p/a4q68x77/)), Dec 2026. Covered the pen tip with a hand, but noted afterward that two black stripes on the pen barrel remained visible and acted as tracking anchors.

Analysis: [Pasquale Pillitteri, tests and limits](https://pasqualepillitteri.it/en/news/43025/gpt-6-3-astra-reads-pen-handwriting-video-tests) · [36Kr on the trend](https://eu.36kr.com/en/p/4112906624321026)

## Typing

The keyboard is out of frame, or there is no video at all.

- ⚠️ **Phone video of typing, keyboard out of frame**. u/TheReal4982 on [r/OpenAI](https://www.reddit.com/r/OpenAI/comments/1yj4jm9/), Dec 12, spread on X by [@1Umairshaikh](https://x.com/1Umairshaikh/status/2131804016153878874) and [@TrungTPhan](https://x.com/TrungTPhan/status/2131925071069663676). The model returned several of the typed words and held back what looked like a password. Follow-ups reported that audio did most of the work, that the model matched the sounds against earlier recordings of the same keyboard, and that a run with random characters mostly failed. [What the Fact](https://whatthefact.app/fact-checks/2026-12-13-gpt-6-3-astra-reads-keystrokes-from-phone-video-of-hands) rates the viral "simply from video" caption as misleading. Analysis: [Pasquale Pillitteri](https://pasqualepillitteri.it/en/news/42305/gpt-6-3-astra-keystrokes-from-video-test).
- ⚠️ **Typing audio only, random Chinese text**. 歸藏 ([@op7418](https://x.com/op7418/status/2132000510773432730)), Dec 13. He reported a match on text he says he typed at random. Two friends given the same audio [could not reproduce it](https://x.com/op7418/status/2132026916198871121), and he raised the possibility that the model had read files on his machine. A Gemini review of the logs [found no cheating](https://x.com/op7418/status/2132044620922278186). Once the friends used his prompt, their runs [got some of the text](https://x.com/op7418/status/2132057296339616066).
- 🎬 **Typing video, Persistent mode**. 鸡毛哥 ([@zhang_baoqing](https://x.com/zhang_baoqing/status/2132043418088206589)), Dec 13. Reports the original text recovered from sound plus video.
- 🎬 **A classical poem from key sounds**. 破壁人5th ([Bilibili](https://www.bilibili.com/video/BV1FnC2ztE2V/)), Dec 13. The model names the poem being typed. A famous poem is a much easier target than arbitrary text.
- 🎬 **Astra vs Claude on a typed poem**. AndsomeR ([Bilibili](https://www.bilibili.com/video/BV1w5UFzCE8x/), [linux.do thread](https://linux.do/t/topic/3362295)), Dec 15. Reports a hit for Astra and a miss for Claude on the same prompt. No trial counts.
- ⚠️ **23 seconds of typing, recording public**. menzi11 ([my-keyboard-snitched](https://github.com/menzi11/my-keyboard-snitched)), discussed in a [Zhihu thread](https://www.zhihu.com/question/2115855807636160853). The WAV file and the prompt are in the repo, so anyone can rerun it blind. In the Zhihu answers, one user [reported](https://www.zhihu.com/question/2115855807636160853/answer/2116114462168069257) Astra identified the poem while GLM 5.4 Max missed it after 47 minutes (a later DeepSeek run cited online discussion, so it was not blind), and [another user](https://www.zhihu.com/question/2115855807636160853/answer/2116341137623495608) testing their own non-poem recording in Ultra mode got even the character count wrong.
- ⚠️ **Typed Chinese poetry across poems**. 马娟 ([linux.do](https://linux.do/t/topic/3365373)), Dec 2026, reports Astra identified *Quiet Night Thought*, while a [reader](https://linux.do/t/topic/3365373/9) reports *Calming the Waves* was misidentified as *Water Melody* (model unspecified).
- 🎬 **48-second phone keyboard audio with Backspace edits**. 程序员阿江-Relakkes ([Bilibili](https://www.bilibili.com/video/BV1juUGzvEvh/)), Dec 16. 48 seconds of typing audio where only "!!!" remained on screen at the end. Astra reportedly detected two rounds of Backspace deletions, with errors in punctuation and letter casing.
- ⚠️ **Mechanical keyboard audio and guardrail bypass**. 李楠 ([ITHome](https://www.ithome.com/1/043/143.htm)), Dec 16, and joint test with `@第欧根尼` (cited in [SMZDM](https://post.m.smzdm.com/p/arzlk3dz/)). Audio-only recording of typing on a mechanical keyboard: Astra missed two characters ("今天") in the first sentence and inserted missing punctuation. SMZDM reports that stating the side-channel principle triggered a safety refusal on the first run, while omitting attack framing and coaxing for ~6 minutes bypassed it.
- ⚠️ **Hinted vs. unhinted typing sentences**. 琪猫猫来了全秒了 ([Bilibili](https://www.bilibili.com/video/BV19pCQzhE14/)), Dec 14. Tested GPT-6.3 Astra Max on keyboard audio; the creator explicitly notes they gave content hints on the first two sentences and suspects the unhinted third sentence leaned on session context.
- 📊 **Open-source acoustic decoder distilled from Astra**. [rocketeee/acoustic-keystroke-decoder](https://github.com/rocketeee/acoustic-keystroke-decoder), Dec 2026. Portable agent skill and CLI benchmarking 15 DSP pipelines on a 106-key Chinese Pinyin recording (84.7% strict cross-block Top-1, 93.9% Top-3 with raw 20–20 kHz no-window transients vs. 40.8% for Log-Mel) and passing a 76-key blind anti-memorization trap test (86.1% Top-1, 100% character/punctuation recovery).

## Phone passcode

- 📊 **Five clips, screen fully covered**. Intelligence, formerly DesignArena ([@Intelligence_ai](https://x.com/Intelligence_ai/status/2132995321836052915), [John Fish](https://x.com/thejohnfish/status/2133030532489646195)), Dec 16. The right code was among Astra's first ten guesses in 4 of 5 clips (on guesses 1, 3, 4 and 8). Gemini 4 Neon managed 1 of 5. Claude Opus 5.5 refused all five. The sample is five clips, a hit anywhere in ten guesses counts, the method is unpublished, and it is unclear whether the clips had sound. Coverage: [Android Authority](https://www.androidauthority.com/viral-gpt-6-3-astra-type-guess-phone-password-3747103/) · [TokenPost](https://www.tokenpost.com/news/technology/76281) · [MLQ.ai](https://mlq.ai/news/openais-gpt-63-astra-guesses-4-of-5-obscured-phone-pins-from-video-in-small-test/) · [CyberSecurityNews](https://cybersecuritynews.com/gpt-6-3-astra-guess-your-phone-pin/) · [Clash Report](https://clashreport.com/world/articles/viral-tests-claim-openai-s-gpt-6-3-astra-can-guess-phone-pins-from-video-oydr88nkjd)

## Lip reading

Muted video.

- 📊 **Blind test on his own podcast clip**. Alex Volkov (ThursdAI), Dec 16. 52 seconds with the audio stripped, 184 words. With no tools the model got 15 words right, 8.2%. With tool access it ran four open-source lip-reading models and combined them, reaching 71.7%. Coverage: [TokenPost](https://www.tokenpost.com/news/technology/76517) · [MarsBit (中文)](https://news.marsbit.co/flash/20261216175115218873.html)
- 🎬 **40 of 90 characters**. 歸藏 ([@op7418](https://x.com/op7418/status/2132015279509328183)), Dec 13. His summary: it can read lips, the success rate is low, and it called tools to do it.
- ⚠️ **Pacers courtside couple**. Alex ([@alexmichael](https://x.com/alexmichael/status/2132910727107080670)), Dec 15. Says the model produced full conversations from silent footage. The couple had already described the conversation to the press, so the output can't be separated from what was online.
- ⚠️ **LeBron footage through a model-built tool**. Kris Kay ([@thekriskay](https://x.com/thekriskay/status/2132498722500083835)), Dec 14. He had Astra write a lip-reading tool and ran it on a well-known 2024 courtside clip. [ITavisen](https://itavisen.no/2026/12/16/ai-avslorer-pin-koder-passord-personvern/) and [Read My Lips AI](https://www.youtube.com/watch?v=6lnYL2c4Kb0) noted the clip was already widely transcribed online in 2024 and failed strictly blind tests without contextual hints.
- ⚠️ **100% silent lip-reading claim, later retracted**. Caleb Eom ([@calebfoundry](https://x.com/calebfoundry/status/2132211633027961219)), Dec 13. Initially claimed 100% accuracy on video with no audio. After a Community Note, he [clarified](https://x.com/calebfoundry/status/2132503593827627151) on Dec 14 that a separate transcription service produced the transcript and Astra only built the scaffold and edited it. Breakdown: [差生数码](https://www.youtube.com/watch?v=Vxv6zkmdtyc).
- 🎬 **Chinese dialect lip reading from muted movie scenes**. 梅干菜烧饼不加肉 ([Bilibili](https://www.bilibili.com/video/BV1zjUuzAE9D/)), Dec 15. Audio stripped from movie clips; reports accurate Chinese dialogue and dialect dubbing. Famous movie scenes carry strong memorization and context priors. Other Bilibili attempts: [沧溟客-](https://www.bilibili.com/video/BV1JLm2zvEm7/) (Dec 16) and [白毛钢板萝莉大王](https://www.bilibili.com/video/BV1MVUKzBEaa/) (Dec 15, disclaimed as subjective guessing).

Coverage: [gori.me (日本語)](https://gori.me/it/173913)

## Light, reflections and covered cameras

- 🎬 **A film identified from light on white paper**. 子时以后 ([Bilibili](https://www.bilibili.com/video/BV1tcUuz5Emt/)), Dec 15. 36 seconds of muted flicker on a sheet of paper. The answer shown is *A Chinese Odyssey Part One*. According to the creator, the model could search the web and write code, and worked from the Douban Top 250 as a shortlist.
- ⚠️ **Text from an eye reflection**. Yev Marusenko ([@DoctorYev](https://x.com/DoctorYev/status/2132540568379220366)), Dec 14. He filmed his face and laptop with an iPhone and asked the model to read the screen from his eye. He posted the [setup](https://x.com/DoctorYev/status/2132564544778305811) and, after people called it fake, a [follow-up with smaller fonts](https://x.com/DoctorYev/status/2132884162206220649). The demo displayed "SIMULATED GUESSES" at 3–11% confidence with no accuracy figure, and AI product lead Alexander Biryukov [failed to replicate](https://www.techtimes.co.uk/tests-challenge-gpt-63-astra-password-eye-reflections-1811161) it—even on high-resolution footage with enlarged text, Astra failed to recognize a single character.
- 🎬 **Webcam covered with paper**. Hanzhi Liu ([@trackoor](https://x.com/trackoor/status/2132669826766414203)), Dec 15. Reports a 2×2 reconstruction of his screen and the YouTube video on it identified in 78 seconds. Coverage: [RuntimeWire](https://runtimewire.com/article/researcher-says-gpt-6-3-astra-read-his-screen-through-a-paper-covered-webcam-in).

## Pixelation and obscured text

Models try to invert mosaic blocks by matching font metrics and candidate strings against the surviving pixel grids.

- 🎬 **Four-digit mosaic reversed in 3 minutes**. coolfan ([V2EX](https://www.v2ex.com/t/1264816)), Dec 15. Screenshot with a 4-digit number obscured by mosaic pixelation, alongside an unblurred "4" in the same font. Astra brute-forced candidate digits against the mosaic blocks in ~3 minutes. In the replies, user Haku reproduced the technique on another commenter's screenshot by testing 0000–9999 across 10 fonts against 44 mosaic blocks.
- ⚠️ **WeChat mosaic brute-force: 400k candidates vs. cold messages**. 手工川 ([BlockBeats](https://www.theblockbeats.info/flash/383098)), Dec 16. First test: 5 pixelated WeChat messages; Astra estimated character counts from bubble widths, re-pixelated system fonts, and enumerated nearly 400,000 combinations ("1"–"99,999" + spaces) in under 30 minutes to recover the dialogue including 「合同金额是 1000 万」. Follow-up on 3 obscure messages (>40 min): got 「你好 我是」 without the name, got the trading gist with 1 of 3 tickers wrong, and gave up on the third due to overlapping blocks.
- ⚠️ **Public ad copy vs. tiny gray blocks**. 小雨AI验货局 ([Bilibili](https://www.bilibili.com/video/BV1NTUuzgEcF/)), Dec 15. Two pixelated images: refused/missed on a small strip of gray blocks, but on a blurred X Premium promo with one visible character 「免」, took 6m56s to calibrate font size and match the public copy (24 characters recovered).
- ⚠️ **Pixelated WeChat chat: missed 7 of 30 lines**. 程序员阿江-Relakkes ([Bilibili](https://www.bilibili.com/video/BV1juUGzvEvh/)), Dec 16. On a pixelated WeChat screenshot, Astra inferred the project name (`VibeBar`) and matched bubble colors with minor phrasing swaps, but missed 7 of 30 lines.

## Sound alone

- ⚠️ **A die under a cup**. 动物园园长 ([@weiyux2021](https://x.com/weiyux2021/status/2132494564850282712)), Dec 14. The clip shows a guess of 3 and a roll of 3. One guess in six is right by luck, so a single hit says little. Misses: [TVBS](https://news.tvbs.com.tw/life/4065744) got 5 for a roll of 1; [Phoenix Tech](https://pingce.ifeng.com/c/8yu5mxaD3tH) (Dec 16) missed; [翼枫](https://www.zhihu.com/question/2115698343007593278/answer/2116109643785180154#comment-11636807334) guessed 1 for a roll of 5; 超侠NuCris ([Bilibili](https://www.bilibili.com/video/BV167UuzaEER/), Dec 15) missed even after 90,000 physics simulations; 15460690963_bili ([Bilibili](https://www.bilibili.com/video/BV1L8U3zAEkQ/), Dec 16) guessed 1, then 4, against an actual 3. Another test: [北荒孤鳩](https://www.bilibili.com/video/BV1eEUAzqEMJ/) (Bilibili, Dec 15). On the other side, Sliven 褚崇名 ([Whoops SEO](https://seo.whoops.com.tw/gpt-6-3-astra-multimodal-physics-verification/), Dec 16) reports a hit after 1,800 6-DoF rigid-body simulations matched to five impact peaks (64.2% weighted confidence), and 李莫游 ([Bilibili](https://www.bilibili.com/video/BV1WVUFz5Ey7/), Dec 15) posted a cup-motion test. 宝玉 ([@dotey](https://x.com/dotey/status/2132919690213441783), Dec 15) questioned whether the viral animation was generated after knowing the outcome.
- 🎬 **Water volume from pouring sound**. 北斗导航Compass ([Bilibili](https://www.bilibili.com/video/BV1cWUwzLEv5/)), Dec 15. Estimates of 200 and 240 mL against roughly 200 and 250 mL in the measuring cup.
- 🎬 **Hot water pouring test**. --圈圈-- ([Bilibili](https://www.bilibili.com/video/BV1E7UTzREje/)), Dec 15. Audio test asking Astra to distinguish hot water from pouring sound.
- 🎬 **A scene rebuilt from 56 seconds of sound**. 金子 ([@lawery_rolin](https://x.com/lawery_rolin/status/2131565952256930149)), Dec 12. Audio only, with no description of what happened. The model rebuilt the scene in code. The post is a side-by-side video with no scoring.
- 📊 **Car faults from engine audio**. [@atareh](https://x.com/atareh/status/2132229301802295714), Dec 13. Six audio-only clips of faulty cars, each in a fresh chat. The first guess was right in 5 of 6. Only two of the six faults were confirmed by a teardown. [Write-up](https://www.makenomistakes.com/guides/astra-car-mechanic-test) · [Clash Report](https://clashreport.com/world/articles/gpt-6-3-astra-diagnoses-cars-audio-68ny5yvityk) · Follow-up site: [carnoise.app](https://carnoise.app).
- 📊 **Blind acoustic echolocation maze**. Reddit user ([r/OpenAI](https://www.reddit.com/r/OpenAI/comments/1yjkq04/63astra_can_navigate_using_echolocation/)), Dec 13. First measured raw audio limits: no perfect pitch (~1 kHz clustering), mono listening (directional tests returned "both" or a fixed angle), and inability to separate click+echo below ~200 ms, tracking delays reliably from ~350 ms up (1–3% error at 5–10 s). Using echo delay clips alone, navigated a blind grid maze.
- 🎬 **Mahjong clacking detected during a phone call**. Ray Chui ([YouTube](https://www.youtube.com/watch?v=6p_uQrRhAF8)), Dec 12. Simulated phone call claiming to work late at the office while faint mahjong tile clacking played in the background. Astra identified mahjong in 28 seconds directly from audio tokens (compared alongside Claude Fable 5.2).
- 🎬 **Desk-tapping "piano" song and wrong note**. 数字生命卡兹克 ([NetEase Tech](https://c.m.163.com/news/a/LE9L1P2600097U7T.html)), Dec 16. Finger taps on an office desk with no instrument audio. Astra reportedly identified the melody and reproduced an accidental wrong note tapped near the end.

## Cards and hidden objects

Tracking obscured cards or objects through physical shuffles and manipulation.

- ❌ **Cutting a deck of cards**. 字母榜 ([Zhihu](https://www.zhihu.com/question/2079054472190469850/answer/2116322388166165958) · [36Kr](https://eu.36kr.com/zh/p/4113471639799298)), Dec 2026. Given the starting order of a deck and a video of the cut, asked which card ended up on top. Astra guessed the 16th card (eight of hearts) instead of the actual 11th card (ten of spades).
- 🎬 **23-round riffle shuffle tracking**. 这儿有料 ([Bilibili](https://www.bilibili.com/video/BV1i5UAzgExr/)), Dec 15. 23 rounds of shuffling without flipping cards face-up; tracked interleave order to deduce card positions. Single unverified clip.
- ⚠️ **Go nigiri (odd/even stones in closed fist)**. 弈客万里行 ([Bilibili](https://www.bilibili.com/video/BV1o6UMzoEea/)), Dec 16. Appears to model the Go bowl and closed fist to guess odd/even white stones, but the video description explicitly states it is an entertainment skit rather than an actual product test ("本片为趣味演绎，非产品实测").

## Same wave, not side channels

Tests that went viral alongside the ones above. The model sees the evidence directly here, so they are not side channels in the strict sense.

- **Shredded documents**. thijs ([@thijs](https://x.com/thijs/status/2132926162313920640)), Dec 15. Four documents through a [P-4 cross-cut shredder](https://x.com/thijs/status/2132945718017232942), reassembled from an overhead scan in 20 minutes. Thijs later noted the viral clip was an edited presentation rather than a raw continuous screen recording. In a [separate test](https://x.com/hardiksd/status/2132934369367269654) by Hardik Desai, a single photo did not reproduce the original text, and [close-ups got closer](https://x.com/hardiksd/status/2132939367463457262). Coverage: [RuntimeWire](https://runtimewire.com/article/gpt-6-3-astra-shredded-documents) · [IT之家](https://www.ithome.com/1/042/665.htm) · [Fstoppers](https://fstoppers.com/artificial-intelligence/stanford-student-says-ai-model-rebuilt-shredded-photo-and-three-documents-20-906019)
- **Shredded Sam Altman resume (41 minutes, swapped columns)**. 数字生命卡兹克 ([NetEase Tech](https://c.m.163.com/news/a/LE9L1P2600097U7T.html)), Dec 16. Spent 30 minutes laying shredded strips flat and face-up, and prohibited web search. Astra recovered the name and work history in 41 minutes, but swapped the bottom two sections (investments/teaching vs. education). Memorization of a public figure's resume cannot be ruled out.
- **16-strip homemade train ticket**. 差生数码 ([YouTube](https://www.youtube.com/watch?v=Vxv6zkmdtyc)), Dec 15. Cut a printed homemade ticket into 16 strips and ran local seam-matching (known orientation, no overlapping or missing pieces) to illustrate why clean flat scans succeed.
- **Torn paper puzzle (Gemini 3)**. Space Kangaroo ([YouTube](https://www.youtube.com/watch?v=yyZWQ8q6l4M)), reported by [Supercar Blondie](https://tech.supercarblondie.com/man-tests-if-gemini-3-ai-can-successfully-repair-torn-piece-of-paper-as-image-puzzle/). Read a sentence torn into four pieces, then missed twice on another sentence torn into six pieces.
- **Geolocating a drone clip**. [@Asia_Intel](https://x.com/Asia_Intel/status/2131853420709793890), Dec 12. A 19-second FPV clip and its Burmese caption, placed at a village in Myanmar with a stated margin of about 25 metres. Not independently verified, and critics say the caption narrowed it down. Coverage: [Clash Report](https://clashreport.com/world/articles/openai-astra-geolocation-myanmar-drone-video-r5vnkpp5y2).
- **Four unpublished photos**. matiksのあい ([Bilibili](https://www.bilibili.com/video/BV1GTUKzkE3R/)), Dec 15. The creator reports all four locations found.
- **Ferry photo geolocation**. 朝阳不吐不快 ([Bilibili](https://www.bilibili.com/video/BV1EbmDzGEpE/)), Dec 16. Reports geolocating a personal photo taken on a ferry between Finland and Sweden.
- **Dramatized geolocation & flight-ID disclaimers**. Two viral Bilibili clips—并非吉米 ([BV1Z1UgzwERV](https://www.bilibili.com/video/BV1Z1UgzwERV/), Dec 16, photo geolocation) and ChanticoC ([BV1pbUKztEFB](https://www.bilibili.com/video/BV1pbUKztEFB/), Dec 15, identifying a flight over open ocean)—carry creator disclaimers in their descriptions noting the visuals and reasoning screens are artistically dramatized rather than raw model capability.

## Coverage and fact-checks

- [What the Fact: the typing video claim](https://whatthefact.app/fact-checks/2026-12-13-gpt-6-3-astra-reads-keystrokes-from-phone-video-of-hands), rated misleading
- [Android Authority on the passcode test](https://www.androidauthority.com/viral-gpt-6-3-astra-type-guess-phone-password-3747103/), with its reasons for doubt
- [Tech Times UK on the eye-reflection claim](https://www.techtimes.co.uk/tests-challenge-gpt-63-astra-password-eye-reflections-1811161), including Alexander Biryukov's failed replication
- [Ievgen Kovalevskyi on defense against off-camera pen, keystroke and eye tracking](https://ikovalevskyi.com/en/blog/gpt-6-3-astra-privacy-keystrokes-pen-eye-protection)
- [ExplainX on the Reddit typing video (claimed vs. verified)](https://explainx.ai/blog/gpt-6-3-astra-reads-typing-from-phone-video-reddit-test-audio-claimed-vs-verified-december-2026)
- [Schneier on Security: AI Recovers Typing from Audio](https://www.schneier.com/blog/archives/2026/12/ai-recovers-typing-from-audio.html)
- [ITavisen (Norsk): passcodes, typing, and LeBron lip-reading caveats](https://itavisen.no/2026/12/16/ai-avslorer-pin-koder-passord-personvern/)
- [Chetan Pujari: what GPT-6.3 Astra can pick up from ordinary video](https://chetanpujari.substack.com/p/what-gpt-63-astra-can-pick-up-from)
- [BlockTempo (繁體中文) on the eye-reflection password claim](https://www.blocktempo.com/gpt-astra-eye-reflection-password-risk-crypto/)
- [ETtoday (繁體中文) on the shredded-documents test](https://ai.ettoday.net/news/3289903)
- [Sina (中文): OS/conferencing defenses against acoustic keystroke leaks](https://k.sina.cn/article_7879848900_1d5acf3c406803e1an.html)
- [Clash Report roundup](https://clashreport.com/world/articles/viral-tests-claim-openai-s-gpt-6-3-astra-can-guess-phone-pins-from-video-oydr88nkjd): passcodes, typing, lip reading
- [Tablet News on the handwriting tests](https://tablet-news.com/gpt-6-3-astra-tests-suggest-hand-movements-can-reveal-writing-outside-a-video-frame/)
- [KOCPC breakdown](https://en.kocpc.com.tw/archives/29371): pen, dice, pupil reflections ([中文后续拆解](https://www.kocpc.com.tw/archives/707409))
- [BlockBeats on WeChat mosaic brute-forcing](https://www.theblockbeats.info/flash/383098)
- [Yicai firsthand pen-shaft test and 3D roundup (中文)](https://www.yicai.com/news/103484142.html)
- [SMZDM roundup of pen-shaft tests and "gacha" caveats (中文)](https://post.m.smzdm.com/p/am9o23gv/) · [Acoustic limits](https://post.m.smzdm.com/p/arzlk3dz/) · [Mechanism breakdown](https://post.m.smzdm.com/p/a4q68x77/) · [Handwriting verification](https://post.m.smzdm.com/p/ae6o6053/)
- [癫の仁 video audit of viral Astra claims (Bilibili)](https://www.bilibili.com/video/BV14Fm2z1E83/)
- [Wisely Chen (繁體中文)](https://ai-coding.wiselychen.com/gpt-6-3-astra-multimodal-side-channel-enterprise-opsec/): what this means for office security
- [EconoTimes on the lip-reading blind test](https://econotimes.com/GPT-6-3-Astra-Accuracy-Rises-From-8-2-to-71-7-After-Tool-Access-1787278)
- [Qiita (日本語): benchmark and System Card caveats](https://qiita.com/akira_papa_AI/items/8b3e3e0161342c0ac272) · [note.com 17 X cases](https://note.com/renkon40/n/n1e171208e27c)
- [Wikitree (한국어) on the car-audio test](https://www.wikitree.co.kr/articles/1183513)
- [OpenAI GPT-6.3 Astra System Card](https://deploymentsafety.openai.com/gpt-6-3-astra/)

## Background

These attacks have been in the security literature for years, each built on a purpose-trained system. What is new is a general-purpose model attempting them from a prompt.

- [A Practical Deep Learning-Based Acoustic Side Channel Attack on Keyboards](https://arxiv.org/abs/2308.01074). Harrison, Toreini and Mehrnezhad, 2023. Keystrokes classified from a phone recording.
- [Towards a General Video-based Keystroke Inference Attack](https://www.usenix.org/conference/usenixsecurity23/presentation/yang-zhuolin). Yang et al., USENIX Security 2023. Typing inferred from video of hand movement.
- [HW-Spy: Handwriting Inference by Tracing Pen-Tail Movements](https://rtcl.eecs.umich.edu/rtclweb/publications/). Huang and Shin, ACM CCS 2025. Handwriting inferred from out-of-frame pen-tail motion (79.5%–84.2% uppercase accuracy).
- [WritingHacker: Audio-based Eavesdropping of Handwriting via Mobile Devices](https://dl.acm.org/doi/10.1145/2971648.2971681). Yu, Jin and Nahrstedt, ACM UbiComp 2016. Handwriting inferred from pen-on-paper acoustics.
- [Beware, Your Hands Reveal Your Secrets!](https://dl.acm.org/doi/10.1145/2660267.2660360). Shukla et al., ACM CCS 2014. PIN inference from hand kinematics when typing on mobile devices.
- [iSpy: Automatic Reconstruction of Typed Input from Compromising Reflections](https://dl.acm.org/doi/10.1145/2046707.2046769). Raguram et al., ACM CCS 2011. Screen reflections captured in glasses and eyes.
- [Tempest in a Teapot: Compromising Reflections Revisited](https://doi.org/10.1109/SP.2009.20). Backes et al., IEEE S&P 2009. Recovering text from reflections on everyday objects.
- [Side Eye](https://arxiv.org/abs/2301.10056). Long et al., IEEE S&P 2023. Sound recovered from a smartphone camera's image stream.
- [The Visual Microphone](https://people.csail.mit.edu/mrub/VisualMic/). Davis et al., ACM SIGGRAPH 2014. Passive sound recovery from high-speed video of object vibrations.
- [EyeQ: Exploring Corneal Reflection for Mobile Context Sensing](https://arxiv.org/abs/2611.13640). 2026. Environmental context inferred from corneal reflections using VLMs.
- [LipNet: End-to-End Sentence-level Lipreading](https://arxiv.org/abs/1611.01599). Assael et al., 2016. End-to-end visual speech recognition.
- [VisiSploit: An Optical Covert-Channel to Leak Data through an Air-Gap](https://arxiv.org/abs/1607.03946). Guri, Zadov and Elovici, 2016. Optical data exfiltration from displays.
- [Listen to Your Key: Towards Acoustics-based Physical Key Inference (SpiKey)](https://dl.acm.org/doi/10.1145/3376897.3377853). Ramesh, Ramprasad and Han, ACM HotMobile 2020. Physical key bitting inferred from insertion acoustics.
- [My Smartphone Knows What You Print: Exploring Smartphone-based Side-channel Attacks Against 3D Printers](https://dl.acm.org/doi/10.1145/2976749.2978300). Song et al., ACM CCS 2016. 3D-printed geometry recovered from acoustic/sensor leaks.
- [Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/). OpenAI's launch post.

## Related lists

- [cyanseek/awesome-ai-in-the-wild](https://github.com/cyanseek/awesome-ai-in-the-wild). A broader list of real-world multimodal tests across Astra, Claude and Gemini, including robots. Several entries here were first spotted there.
- [dpaleka/awesome-side-channels](https://github.com/dpaleka/awesome-side-channels). The opposite direction: side-channel attacks on LLM APIs.

## Contributing

Seen a test that isn't here? [Open an issue](../../issues/new/choose) or send a pull request. One entry needs:

- a link to the original post, video or page
- who ran it and when
- what the model was given and what was hidden from it
- the reported result
- anything known about replication: reruns, misses, corrections from the author

Failed attempts and corrections are as welcome as hits. So are tests on other models, if they are of the same kind.

Three rules:

1. Link to the original. Don't re-upload other people's clips.
2. Don't submit tests aimed at a person who didn't agree to it. Most tests here were run by people on themselves.
3. No instructions for targeting a specific person or account.

## License

[CC0 1.0](LICENSE). The linked posts and videos belong to their authors.
