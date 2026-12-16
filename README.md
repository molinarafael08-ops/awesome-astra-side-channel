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
- [Sound alone](#sound-alone)
- [Same wave, not side channels](#same-wave-not-side-channels)
- [Coverage and fact-checks](#coverage-and-fact-checks)
- [Background](#background)
- [Related lists](#related-lists)
- [Contributing](#contributing)

## Handwriting and drawing

The pen tip and the paper stay out of frame. The model gets the hand, the top of the pen, and usually the sound.

- ✅ **Handwriting from hand motion and pen sound**. Saad ([@saad_im5](https://x.com/saad_im5/status/2131861614479769869)), Dec 12. One of the first widely shared clips. He says the model reconstructed what he wrote exactly, capitals included. The post doesn't show the text or the raw output.
- ✅ **"Hello World"**. Kai ([@hqmank](https://x.com/hqmank/status/2131982229488492833)), Dec 13. The camera shows only his hand and the top half of the pen. Astra returned "Hello World" with both capitals. It was a short phrase, written large and slowly.
- 🎬 **Chinese characters**. WangBooth ([@_wangbooth](https://x.com/_wangbooth/status/2131750398017012027)), Dec 12. Reports reproducing the test with a few written characters, using the sound and the path of the pen barrel.
- 🎬 **Letters and drawings**. Piotr Skalski ([@skalskip92](https://x.com/skalskip92/status/2132156440534270400)), Dec 13. Writing and drawings inferred from hand and pen movement. A demo with no accuracy figure. Coverage: [Tablet News](https://tablet-news.com/gpt-6-3-astra-tests-suggest-hand-movements-can-reveal-writing-outside-a-video-frame/).
- ⚠️ **Archival footage**. Piotr Skalski ([@skalskip92](https://x.com/skalskip92/status/2132499277264105716)), Dec 14. The same method on a 2019 video of Meghan Markle writing. Nobody has checked the reconstruction against the real text, and the person in the video did not agree to the test.
- 🎬 **Stick-figure doodle**. Ice Universe ([@UniverseIce](https://x.com/UniverseIce/status/2132086979034767730)), Dec 13. Pencil tip and paper out of frame. The model recovered the head, eyes, nose, smile, body and ears, and missed the eyebrows and hair. The 90/100 score is his own.
- 📊 **A, B, C or D under three conditions**. NFS360 ([Bilibili](https://www.bilibili.com/video/BV1ScCyzaEKE/)), Dec 13. Ten handwritten letters. Reports 10/10 with audio only, with silent video, and with both. One writer, one round.
- ❌ **Four characters, all wrong**. 蔡蔡TV ([Bilibili](https://www.bilibili.com/video/BV1mcCyzaEy8/)), Dec 13. A replication attempt in Chinese where the model missed every character.
- ❌ **Newsroom test**. [TVBS](https://news.tvbs.com.tw/life/4065744). Someone wrote "We are TVBS" and the model answered "I LOVE YOU" after about four minutes.
- 🎬 **Pen-motion clip**. Sky小羽 ([Bilibili](https://www.bilibili.com/video/BV1ftCUz8E6n/)), Dec 14. A 25-second test and one of the more widely viewed Chinese clips on the topic.

Analysis: [Pasquale Pillitteri, tests and limits](https://pasqualepillitteri.it/en/news/43025/gpt-6-3-astra-reads-pen-handwriting-video-tests) · [36Kr on the trend](https://eu.36kr.com/en/p/4112906624321026)

## Typing

The keyboard is out of frame, or there is no video at all.

- ⚠️ **Phone video of typing, keyboard out of frame**. u/TheReal4982 on [r/OpenAI](https://www.reddit.com/r/OpenAI/comments/1yj4jm9/), Dec 12, spread on X by [@1Umairshaikh](https://x.com/1Umairshaikh/status/2131804016153878874) and [@TrungTPhan](https://x.com/TrungTPhan/status/2131925071069663676). The model returned several of the typed words and held back what looked like a password. Follow-ups reported that audio did most of the work, that the model matched the sounds against earlier recordings of the same keyboard, and that a run with random characters mostly failed. [What the Fact](https://whatthefact.app/fact-checks/2026-12-13-gpt-6-3-astra-reads-keystrokes-from-phone-video-of-hands) rates the viral "simply from video" caption as misleading. Analysis: [Pasquale Pillitteri](https://pasqualepillitteri.it/en/news/42305/gpt-6-3-astra-keystrokes-from-video-test).
- ⚠️ **Typing audio only, random Chinese text**. 歸藏 ([@op7418](https://x.com/op7418/status/2132000510773432730)), Dec 13. He reported a match on text he says he typed at random. Two friends given the same audio [could not reproduce it](https://x.com/op7418/status/2132026916198871121), and he raised the possibility that the model had read files on his machine. A Gemini review of the logs [found no cheating](https://x.com/op7418/status/2132044620922278186). Once the friends used his prompt, their runs [got some of the text](https://x.com/op7418/status/2132057296339616066).
- 🎬 **Typing video, Persistent mode**. 鸡毛哥 ([@zhang_baoqing](https://x.com/zhang_baoqing/status/2132043418088206589)), Dec 13. Reports the original text recovered from sound plus video.
- 🎬 **A classical poem from key sounds**. 破壁人5th ([Bilibili](https://www.bilibili.com/video/BV1FnC2ztE2V/)), Dec 13. The model names the poem being typed. A famous poem is a much easier target than arbitrary text.
- 🎬 **Astra vs Claude on a typed poem**. AndsomeR ([Bilibili](https://www.bilibili.com/video/BV1w5UFzCE8x/), [linux.do thread](https://linux.do/t/topic/3362295)), Dec 15. Reports a hit for Astra and a miss for Claude on the same prompt. No trial counts.
- ⚠️ **23 seconds of typing, recording public**. menzi11 ([my-keyboard-snitched](https://github.com/menzi11/my-keyboard-snitched)), discussed in a [Zhihu thread](https://www.zhihu.com/question/2115855807636160853). The WAV file and the prompt are in the repo, so anyone can rerun it blind. Replies in the thread report a hit on a poem and, on a different recording, a miss.

## Phone passcode

- 📊 **Five clips, screen fully covered**. Intelligence, formerly DesignArena ([@Intelligence_ai](https://x.com/Intelligence_ai/status/2132995321836052915), [John Fish](https://x.com/thejohnfish/status/2133030532489646195)), Dec 16. The right code was among Astra's first ten guesses in 4 of 5 clips. Gemini 4 Neon managed 1 of 5. Claude Opus 5.5 refused all five. The sample is five clips, a hit anywhere in ten guesses counts, the method is unpublished, and it is unclear whether the clips had sound. Coverage: [Android Authority](https://www.androidauthority.com/viral-gpt-6-3-astra-type-guess-phone-password-3747103/) · [TokenPost](https://www.tokenpost.com/news/technology/76281) · [Clash Report](https://clashreport.com/world/articles/viral-tests-claim-openai-s-gpt-6-3-astra-can-guess-phone-pins-from-video-oydr88nkjd)

## Lip reading

Muted video.

- 📊 **Blind test on his own podcast clip**. Alex Volkov (ThursdAI), Dec 16. 52 seconds with the audio stripped, 184 words. With no tools the model got 15 words right, 8.2%. With tool access it ran four open-source lip-reading models and combined them, reaching 71.7%. Coverage: [TokenPost](https://www.tokenpost.com/news/technology/76517) · [MarsBit (中文)](https://news.marsbit.co/flash/20261216175115218873.html)
- 🎬 **40 of 90 characters**. 歸藏 ([@op7418](https://x.com/op7418/status/2132015279509328183)), Dec 13. His summary: it can read lips, the success rate is low, and it called tools to do it.
- ⚠️ **Pacers courtside couple**. Alex ([@alexmichael](https://x.com/alexmichael/status/2132910727107080670)), Dec 15. Says the model produced full conversations from silent footage. The couple had already described the conversation to the press, so the output can't be separated from what was online.
- 🎬 **LeBron footage through a model-built tool**. Kris Kay ([@thekriskay](https://x.com/thekriskay/status/2132498722500083835)), Dec 14. He had Astra write a lip-reading tool and ran it on a well-known clip. There is no ground truth to compare against.

Coverage: [gori.me (日本語)](https://gori.me/it/173913)

## Light, reflections and covered cameras

- 🎬 **A film identified from light on white paper**. 子时以后 ([Bilibili](https://www.bilibili.com/video/BV1tcUuz5Emt/)), Dec 15. 36 seconds of muted flicker on a sheet of paper. The answer shown is *A Chinese Odyssey Part One*. According to the creator, the model could search the web and write code, and worked from the Douban Top 250 as a shortlist.
- ⚠️ **Text from an eye reflection**. Yev Marusenko ([@DoctorYev](https://x.com/DoctorYev/status/2132540568379220366)), Dec 14. He filmed his face and laptop with an iPhone and asked the model to read the screen from his eye. He posted the [setup](https://x.com/DoctorYev/status/2132564544778305811) and, after people called it fake, a [follow-up with smaller fonts](https://x.com/DoctorYev/status/2132884162206220649). No accuracy figure.
- 🎬 **Webcam covered with paper**. Hanzhi Liu ([@trackoor](https://x.com/trackoor/status/2132669826766414203)), Dec 15. Reports a 2×2 reconstruction of his screen and the YouTube video on it identified in 78 seconds. Coverage: [RuntimeWire](https://runtimewire.com/article/researcher-says-gpt-6-3-astra-read-his-screen-through-a-paper-covered-webcam-in).

## Sound alone

- ⚠️ **A die under a cup**. 动物园园长 ([@weiyux2021](https://x.com/weiyux2021/status/2132494564850282712)), Dec 14. The clip shows a guess of 3 and a roll of 3. One guess in six is right by luck, so a single hit says little. [TVBS](https://news.tvbs.com.tw/life/4065744) tried it and got a 5 for a roll of 1. Another attempt: [北荒孤鳩](https://www.bilibili.com/video/BV1eEUAzqEMJ/) on Bilibili.
- 🎬 **Water volume from pouring sound**. 北斗导航Compass ([Bilibili](https://www.bilibili.com/video/BV1cWUwzLEv5/)), Dec 15. Estimates of 200 and 240 mL against roughly 200 and 250 mL in the measuring cup.
- 🎬 **A scene rebuilt from 56 seconds of sound**. 金子 ([@lawery_rolin](https://x.com/lawery_rolin/status/2131565952256930149)), Dec 12. Audio only, with no description of what happened. The model rebuilt the scene in code. The post is a side-by-side video with no scoring.
- 📊 **Car faults from engine audio**. [@atareh](https://x.com/atareh/status/2132229301802295714), Dec 13. Six audio-only clips of faulty cars, each in a fresh chat. The first guess was right in 5 of 6. Only two of the six faults were confirmed by a teardown. [Write-up](https://www.makenomistakes.com/guides/astra-car-mechanic-test) · [Clash Report](https://clashreport.com/world/articles/gpt-6-3-astra-diagnoses-cars-audio-68ny5yvityk)

## Same wave, not side channels

Tests that went viral alongside the ones above. The model sees the evidence directly here, so they are not side channels in the strict sense.

- **Shredded documents**. thijs ([@thijs](https://x.com/thijs/status/2132926162313920640)), Dec 15. Four documents through a [P-4 cross-cut shredder](https://x.com/thijs/status/2132945718017232942), reassembled from an overhead scan in 20 minutes. In a [separate test](https://x.com/hardiksd/status/2132934369367269654) by Hardik Desai, a single photo did not reproduce the original text, and [close-ups got closer](https://x.com/hardiksd/status/2132939367463457262). Coverage: [RuntimeWire](https://runtimewire.com/article/gpt-6-3-astra-shredded-documents) · [IT之家](https://www.ithome.com/1/042/665.htm) · [Fstoppers](https://fstoppers.com/artificial-intelligence/stanford-student-says-ai-model-rebuilt-shredded-photo-and-three-documents-20-906019)
- **Geolocating a drone clip**. [@Asia_Intel](https://x.com/Asia_Intel/status/2131853420709793890), Dec 12. A 19-second FPV clip and its Burmese caption, placed at a village in Myanmar with a stated margin of about 25 metres. Not independently verified, and critics say the caption narrowed it down. Coverage: [Clash Report](https://clashreport.com/world/articles/openai-astra-geolocation-myanmar-drone-video-r5vnkpp5y2).
- **Four unpublished photos**. matiksのあい ([Bilibili](https://www.bilibili.com/video/BV1GTUKzkE3R/)), Dec 15. The creator reports all four locations found.

## Coverage and fact-checks

- [What the Fact: the typing video claim](https://whatthefact.app/fact-checks/2026-12-13-gpt-6-3-astra-reads-keystrokes-from-phone-video-of-hands), rated misleading
- [Android Authority on the passcode test](https://www.androidauthority.com/viral-gpt-6-3-astra-type-guess-phone-password-3747103/), with its reasons for doubt
- [Clash Report roundup](https://clashreport.com/world/articles/viral-tests-claim-openai-s-gpt-6-3-astra-can-guess-phone-pins-from-video-oydr88nkjd): passcodes, typing, lip reading
- [Tablet News on the handwriting tests](https://tablet-news.com/gpt-6-3-astra-tests-suggest-hand-movements-can-reveal-writing-outside-a-video-frame/)
- [KOCPC breakdown](https://en.kocpc.com.tw/archives/29371): pen, dice, pupil reflections
- [Wisely Chen (繁體中文)](https://ai-coding.wiselychen.com/gpt-6-3-astra-multimodal-side-channel-enterprise-opsec/): what this means for office security
- [EconoTimes on the lip-reading blind test](https://econotimes.com/GPT-6-3-Astra-Accuracy-Rises-From-8-2-to-71-7-After-Tool-Access-1787278)

## Background

These attacks have been in the security literature for years, each built on a purpose-trained system. What is new is a general-purpose model attempting them from a prompt.

- [A Practical Deep Learning-Based Acoustic Side Channel Attack on Keyboards](https://arxiv.org/abs/2308.01074). Harrison, Toreini and Mehrnezhad, 2023. Keystrokes classified from a phone recording.
- [Towards a General Video-based Keystroke Inference Attack](https://www.usenix.org/conference/usenixsecurity23/presentation/yang-zhuolin). Yang et al., USENIX Security 2023. Typing inferred from video of hand movement.
- [Side Eye](https://arxiv.org/abs/2301.10056). Long et al., IEEE S&P 2023. Sound recovered from a smartphone camera's image stream.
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
