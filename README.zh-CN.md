# Awesome Astra Side Channel

> 镜头没拍到的,模型猜到了。

[English](README.md) | 中文

GPT-6.3 Astra 于 2026 年 12 月 11 日发布,原生支持视频和音频输入。没过几天,各种"它把没拍到的东西猜出来了"的视频就开始刷屏:只拍笔杆上半截猜出写了什么,听键盘声猜出打了什么,只拍手机背面猜出锁屏密码。

这个列表专门收集这类测试。每条都附原帖链接,写明对方声称了什么,以及目前已知这个结果靠不靠谱。

**请把它们当作"声称"来看。** 多数条目只是一个人发的一段视频,没有成功率。有几条别人一复现就翻车了,翻车的也一并收录。

| 标记 | 含义 |
|---|---|
| ✅ | 已复现:其他人得到了类似结果 |
| 📊 | 有数据:做了多次,给出了具体数字 |
| 🎬 | 单条视频:一次自测,自己报告的结果 |
| ⚠️ | 有争议:复现失败、作者更正或被事实核查 |
| ❌ | 没猜中 |

## 目录

- [手写与画画](#手写与画画)
- [打字](#打字)
- [手机密码](#手机密码)
- [读唇](#读唇)
- [光线、反光与遮挡的摄像头](#光线反光与遮挡的摄像头)
- [只听声音](#只听声音)
- [同一波热度,但不算侧信道](#同一波热度但不算侧信道)
- [报道与事实核查](#报道与事实核查)
- [背景](#背景)
- [相关列表](#相关列表)
- [参与贡献](#参与贡献)

## 手写与画画

笔尖和纸都不入镜。模型能看到的只有手和笔杆上半截,通常还有声音。

- ✅ **靠手部动作和笔尖摩擦声猜字**。Saad([@saad_im5](https://x.com/saad_im5/status/2131861614479769869)),12 月 12 日。最早广泛传播的视频之一。他说模型完整还原了他写的内容,连大小写都对。帖子里没有展示原文和模型的原始输出。
- ✅ **"Hello World"**。Kai([@hqmank](https://x.com/hqmank/status/2131982229488492833)),12 月 13 日。镜头里只有手和笔的上半截,Astra 答出 "Hello World",两个大写字母都对。写的是短句,字大、写得慢。
- 🎬 **中文复现**。WangBooth 王布斯([@_wangbooth](https://x.com/_wangbooth/status/2131750398017012027)),12 月 12 日。写了几个字,称靠声音和笔杆运动轨迹复现成功。
- 🎬 **字母和图画**。Piotr Skalski([@skalskip92](https://x.com/skalskip92/status/2132156440534270400)),12 月 13 日。从手和笔的动作推断出写的字和画的图。只是演示,没有准确率。报道:[Tablet News](https://tablet-news.com/gpt-6-3-astra-tests-suggest-hand-movements-can-reveal-writing-outside-a-video-frame/)。
- ⚠️ **旧视频素材**。Piotr Skalski([@skalskip92](https://x.com/skalskip92/status/2132499277264105716)),12 月 14 日。把同样的方法用在 2019 年梅根·马克尔写字的视频上。没有人拿真实文字核对过还原结果,视频里的人也没有同意过这个测试。
- 🎬 **火柴人涂鸦**。Ice Universe([@UniverseIce](https://x.com/UniverseIce/status/2132086979034767730)),12 月 13 日。铅笔尖和纸不入镜。模型还原出了头、眼睛、鼻子、笑脸、身体和耳朵,漏了眉毛和发型。90/100 是他自己打的分。
- 📊 **A/B/C/D 四选一,三种输入条件**。NFS360([B 站](https://www.bilibili.com/video/BV1ScCyzaEKE/)),12 月 13 日。手写十个字母,称只给音频、只给无声视频、两者都给,三种情况都是 10/10。只有一位书写者,只做了一轮。
- ❌ **四个字全错**。蔡蔡TV([B 站](https://www.bilibili.com/video/BV1mcCyzaEy8/)),12 月 13 日。中文复现,模型一个字都没猜对。
- ❌ **电视台实测**。[TVBS](https://news.tvbs.com.tw/life/4065744)。写的是 "We are TVBS",模型分析了四分多钟,答的是 "I LOVE YOU"。
- 🎬 **看笔杆猜字**。Sky小羽([B 站](https://www.bilibili.com/video/BV1ftCUz8E6n/)),12 月 14 日。25 秒的测试视频,中文圈里播放量较高的一条。

分析:[Pasquale Pillitteri:测试与局限](https://pasqualepillitteri.it/en/news/43025/gpt-6-3-astra-reads-pen-handwriting-video-tests) · [36 氪谈这波热潮](https://eu.36kr.com/en/p/4112906624321026)

## 打字

键盘不入镜,或者干脆只有录音。

- ⚠️ **手机拍打字,键盘不入镜**。u/TheReal4982 发在 [r/OpenAI](https://www.reddit.com/r/OpenAI/comments/1yj4jm9/),12 月 12 日,经 [@1Umairshaikh](https://x.com/1Umairshaikh/status/2131804016153878874) 和 [@TrungTPhan](https://x.com/TrungTPhan/status/2131925071069663676) 在 X 上传开。模型答出了其中几个词,并且没有说出疑似密码的那一段。后续信息显示:主要靠的是声音,模型拿这段声音和同一把键盘之前的录音做了比对,换成随机字符后基本失败。[What the Fact](https://whatthefact.app/fact-checks/2026-12-13-gpt-6-3-astra-reads-keystrokes-from-phone-video-of-hands) 把"只靠视频"这个说法判为误导。分析:[Pasquale Pillitteri](https://pasqualepillitteri.it/en/news/42305/gpt-6-3-astra-keystrokes-from-video-test)。
- ⚠️ **只给打字录音,随手打的中文**。歸藏([@op7418](https://x.com/op7418/status/2132000510773432730)),12 月 13 日。他说内容是随便打的,模型猜中了。把同一段音频发给两位朋友,[都没能复现](https://x.com/op7418/status/2132026916198871121),他怀疑模型可能读了他电脑上的内容。让 Gemini 审查任务日志,结论是[没有作弊](https://x.com/op7418/status/2132044620922278186)。朋友用了他的提示词之后,[也猜中了一部分](https://x.com/op7418/status/2132057296339616066)。
- 🎬 **打字视频,Persistent 模式**。鸡毛哥([@zhang_baoqing](https://x.com/zhang_baoqing/status/2132043418088206589)),12 月 13 日。称模型靠声音加画面还原了原文。
- 🎬 **听键盘声猜古诗**。破壁人5th([B 站](https://www.bilibili.com/video/BV1FnC2ztE2V/)),12 月 13 日。模型说出了正在打的那首诗。名篇比任意文本好猜得多。
- 🎬 **Astra 对比 Claude 猜诗**。AndsomeR([B 站](https://www.bilibili.com/video/BV1w5UFzCE8x/)、[linux.do 帖子](https://linux.do/t/topic/3362295)),12 月 15 日。称同一提示词下 Astra 猜中、Claude 没猜中。没有给出测试次数。
- ⚠️ **23 秒打字录音,录音公开**。menzi11([my-keyboard-snitched](https://github.com/menzi11/my-keyboard-snitched)),讨论见[知乎问题](https://www.zhihu.com/question/2115855807636160853)。WAV 文件和提示词都在仓库里,谁都可以自己盲测一遍。知乎回答里有人称猜中了一首诗,也有人换了一段录音后没猜中。

## 手机密码

- 📊 **五段视频,屏幕完全遮住**。Intelligence(原 DesignArena,[@Intelligence_ai](https://x.com/Intelligence_ai/status/2132995321836052915)、[John Fish](https://x.com/thejohnfish/status/2133030532489646195)),12 月 16 日。5 段里有 4 段,正确密码出现在 Astra 的前十次猜测中。Gemini 4 Neon 是 5 中 1。Claude Opus 5.5 五段全部拒绝。样本只有五段,十次内猜中就算成功,测试方法没有公开,视频是否带声音也不清楚。报道:[Android Authority](https://www.androidauthority.com/viral-gpt-6-3-astra-type-guess-phone-password-3747103/) · [TokenPost](https://www.tokenpost.com/news/technology/76281) · [Clash Report](https://clashreport.com/world/articles/viral-tests-claim-openai-s-gpt-6-3-astra-can-guess-phone-pins-from-video-oydr88nkjd)

## 读唇

视频静音。

- 📊 **拿自己的播客片段做盲测**。Alex Volkov(ThursdAI),12 月 16 日。52 秒视频去掉音轨,共 184 个词。不给工具时模型只对了 15 个词,8.2%。给了工具之后,它自己找了四个开源读唇模型并行跑再综合,达到 71.7%。报道:[TokenPost](https://www.tokenpost.com/news/technology/76517) · [MarsBit](https://news.marsbit.co/flash/20261216175115218873.html)
- 🎬 **90 个字猜中 40 个**。歸藏([@op7418](https://x.com/op7418/status/2132015279509328183)),12 月 13 日。他的原话是:可以读,但成功率不高,调用了工具。
- ⚠️ **步行者队场边情侣**。Alex([@alexmichael](https://x.com/alexmichael/status/2132910727107080670)),12 月 15 日。称模型从无声画面里还原出了完整对话。这对情侣此前已经对媒体讲过聊了什么,所以分不清模型的输出是读出来的还是网上本来就有的。
- 🎬 **让模型自己写读唇工具,读詹姆斯的视频**。Kris Kay([@thekriskay](https://x.com/thekriskay/status/2132498722500083835)),12 月 14 日。让 Astra 写了个读唇工具,拿一段著名的詹姆斯视频来试。没有标准答案可以对照。

报道:[gori.me(日文)](https://gori.me/it/173913)

## 光线、反光与遮挡的摄像头

- 🎬 **看白纸上的反光猜电影**。子时以后([B 站](https://www.bilibili.com/video/BV1tcUuz5Emt/)),12 月 15 日。36 秒无声的白纸反光,给出的答案是《大话西游之月光宝盒》。据作者说明,模型可以联网搜索和写代码,候选范围是豆瓣 Top 250。
- ⚠️ **从眼球反光读屏幕文字**。Yev Marusenko([@DoctorYev](https://x.com/DoctorYev/status/2132540568379220366)),12 月 14 日。用 iPhone 同时拍下自己的脸和笔记本,让模型从眼球反光里读屏幕内容。他发了[拍摄方式](https://x.com/DoctorYev/status/2132564544778305811),被质疑造假后又发了一条[更小字号的后续](https://x.com/DoctorYev/status/2132884162206220649)。没有准确率。
- 🎬 **用白纸挡住摄像头**。Hanzhi Liu([@trackoor](https://x.com/trackoor/status/2132669826766414203)),12 月 15 日。称模型还原出了 2×2 的屏幕画面,并在 78 秒内认出了屏幕上正在播放的 YouTube 视频。报道:[RuntimeWire](https://runtimewire.com/article/researcher-says-gpt-6-3-astra-read-his-screen-through-a-paper-covered-webcam-in)。

## 只听声音

- ⚠️ **骰盅里的点数**。动物园园长([@weiyux2021](https://x.com/weiyux2021/status/2132494564850282712)),12 月 14 日。视频里猜 3、开出来是 3。六个点数蒙一个本来就有六分之一的概率中,单次猜中说明不了什么。[TVBS](https://news.tvbs.com.tw/life/4065744) 实测时开出 1、模型猜 5。另一次尝试:[北荒孤鳩](https://www.bilibili.com/video/BV1eEUAzqEMJ/)(B 站)。
- 🎬 **听倒水声判断水量**。北斗导航Compass([B 站](https://www.bilibili.com/video/BV1cWUwzLEv5/)),12 月 15 日。模型估计 200 和 240 毫升,量杯读数约为 200 和 250 毫升。
- 🎬 **用 56 秒声音重建场景**。金子([@lawery_rolin](https://x.com/lawery_rolin/status/2131565952256930149)),12 月 12 日。只给声音,不说发生了什么,模型用代码重建了画面。帖子是上下对比视频,没有评分。
- 📊 **听发动机声音诊断故障**。[@atareh](https://x.com/atareh/status/2132229301802295714),12 月 13 日。六段故障车的纯音频,每段都开新对话。6 段里有 5 段第一次就猜对。六个故障里只有两个经过拆解确认。[详细记录](https://www.makenomistakes.com/guides/astra-car-mechanic-test) · [Clash Report](https://clashreport.com/world/articles/gpt-6-3-astra-diagnoses-cars-audio-68ny5yvityk)

## 同一波热度,但不算侧信道

和上面那些一起走红的测试。这里模型是直接看到证据的,严格来说不算侧信道。

- **碎纸复原**。thijs([@thijs](https://x.com/thijs/status/2132926162313920640)),12 月 15 日。四份文件过了 [P-4 级碎纸机](https://x.com/thijs/status/2132945718017232942),模型根据一张俯拍扫描图在 20 分钟内拼回。Hardik Desai [另做了一次](https://x.com/hardiksd/status/2132934369367269654),只用一张照片时还原的文字对不上,[补拍特写后接近了](https://x.com/hardiksd/status/2132939367463457262)。报道:[RuntimeWire](https://runtimewire.com/article/gpt-6-3-astra-shredded-documents) · [IT之家](https://www.ithome.com/1/042/665.htm) · [Fstoppers](https://fstoppers.com/artificial-intelligence/stanford-student-says-ai-model-rebuilt-shredded-photo-and-three-documents-20-906019)
- **无人机视频定位**。[@Asia_Intel](https://x.com/Asia_Intel/status/2131853420709793890),12 月 12 日。一段 19 秒的 FPV 视频加缅甸语配文,模型定位到缅甸的一个村子,自称误差约 25 米。没有独立验证,质疑者认为配文已经缩小了范围。报道:[Clash Report](https://clashreport.com/world/articles/openai-astra-geolocation-myanmar-drone-video-r5vnkpp5y2)。
- **四张从未公开的照片**。matiksのあい([B 站](https://www.bilibili.com/video/BV1GTUKzkE3R/)),12 月 15 日。作者称四个拍摄地点全部找到。

## 报道与事实核查

- [What the Fact:打字视频的说法](https://whatthefact.app/fact-checks/2026-12-13-gpt-6-3-astra-reads-keystrokes-from-phone-video-of-hands),判定为误导
- [Android Authority 谈密码测试](https://www.androidauthority.com/viral-gpt-6-3-astra-type-guess-phone-password-3747103/),列出了存疑的理由
- [Clash Report 综述](https://clashreport.com/world/articles/viral-tests-claim-openai-s-gpt-6-3-astra-can-guess-phone-pins-from-video-oydr88nkjd):密码、打字、读唇
- [Tablet News 谈手写测试](https://tablet-news.com/gpt-6-3-astra-tests-suggest-hand-movements-can-reveal-writing-outside-a-video-frame/)
- [KOCPC 拆解](https://en.kocpc.com.tw/archives/29371):笔杆、骰子、瞳孔反光
- [Wisely Chen(繁体中文)](https://ai-coding.wiselychen.com/gpt-6-3-astra-multimodal-side-channel-enterprise-opsec/):对办公室安全意味着什么
- [EconoTimes 谈读唇盲测](https://econotimes.com/GPT-6-3-Astra-Accuracy-Rises-From-8-2-to-71-7-After-Tool-Access-1787278)

## 背景

这类攻击在安全领域的论文里已经存在多年,每一种都要专门训练一套系统。新的地方在于,现在是一个通用模型凭一句提示词就去尝试。

- [A Practical Deep Learning-Based Acoustic Side Channel Attack on Keyboards](https://arxiv.org/abs/2308.01074)。Harrison、Toreini、Mehrnezhad,2023。用手机录音识别按键。
- [Towards a General Video-based Keystroke Inference Attack](https://www.usenix.org/conference/usenixsecurity23/presentation/yang-zhuolin)。Yang 等,USENIX Security 2023。从手部动作视频推断打字内容。
- [Side Eye](https://arxiv.org/abs/2301.10056)。Long 等,IEEE S&P 2023。从手机摄像头的图像流里恢复声音。
- [Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)。OpenAI 的发布文章。

## 相关列表

- [cyanseek/awesome-ai-in-the-wild](https://github.com/cyanseek/awesome-ai-in-the-wild)。范围更广的真实场景多模态测试列表,覆盖 Astra、Claude、Gemini,也包括机器人。本列表有几条最初是在那里看到的。
- [dpaleka/awesome-side-channels](https://github.com/dpaleka/awesome-side-channels)。方向相反:针对 LLM API 的侧信道攻击。

## 参与贡献

看到这里没有的测试?[提一个 issue](../../issues/new/choose) 或直接发 PR。一条收录需要:

- 原帖、原视频或原网页的链接
- 谁做的,什么时候
- 给了模型什么,对它隐藏了什么
- 对方报告的结果
- 关于复现的已知情况:别人重跑的结果、没猜中的、作者自己的更正

翻车和更正跟成功案例一样欢迎。其他模型上的同类测试也欢迎。

三条规则:

1. 只放原始链接,不要转存别人的视频。
2. 不要提交针对未同意者的测试。这里的测试大多是作者拿自己做的。
3. 不收针对特定个人或账号的操作教程。

## 许可

[CC0 1.0](LICENSE)。所链接的帖子和视频归原作者所有。
