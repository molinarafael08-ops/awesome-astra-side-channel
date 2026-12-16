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
- [马赛克与遮挡文字](#马赛克与遮挡文字)
- [只听声音](#只听声音)
- [牌局与遮挡物](#牌局与遮挡物)
- [同一波热度,但不算侧信道](#同一波热度但不算侧信道)
- [报道与事实核查](#报道与事实核查)
- [背景](#背景)
- [相关列表](#相关列表)
- [参与贡献](#参与贡献)

## 手写与画画

笔尖和纸都不入镜。模型能看到的只有手和笔杆上半截,通常还有声音。

- ⚠️ **靠手部动作和笔尖摩擦声猜字**。Saad([@saad_im5](https://x.com/saad_im5/status/2131861614479769869)),12 月 12 日。最早广泛传播的视频之一。他说模型完整还原了他写的内容,连大小写都对。帖子里没有展示原文和模型的原始输出,据[什么值得买](https://post.m.smzdm.com/p/arzlk3dz/)后续报道,他在同段视频上做过消声对照:有声音时 5 个词全对,去掉声音后只对 1 个,而原帖后来删去了这段说明。
- ✅ **"Hello World"**。Kai([@hqmank](https://x.com/hqmank/status/2131982229488492833)),12 月 13 日。镜头里只有手和笔的上半截,Astra 答出 "Hello World",两个大写字母都对。写的是短句,字大、写得慢。
- 🎬 **中文复现**。WangBooth 王布斯([@_wangbooth](https://x.com/_wangbooth/status/2131750398017012027)),12 月 12 日。写了几个字,称靠声音和笔杆运动轨迹复现成功。
- 🎬 **字母和图画**。Piotr Skalski([@skalskip92](https://x.com/skalskip92/status/2132156440534270400)),12 月 13 日。从手和笔的动作推断出写的字和画的图。只是演示,没有准确率。报道:[Tablet News](https://tablet-news.com/gpt-6-3-astra-tests-suggest-hand-movements-can-reveal-writing-outside-a-video-frame/)。
- ⚠️ **旧视频素材**。Piotr Skalski([@skalskip92](https://x.com/skalskip92/status/2132499277264105716)),12 月 14 日。把同样的方法用在 2019 年梅根·马克尔写字的视频上。没有人拿真实文字核对过还原结果,视频里的人也没有同意过这个测试。
- 🎬 **火柴人涂鸦**。Ice Universe([@UniverseIce](https://x.com/UniverseIce/status/2132086979034767730)),12 月 13 日。铅笔尖和纸不入镜。模型还原出了头、眼睛、鼻子、笑脸、身体和耳朵,漏了眉毛和发型。90/100 是他自己打的分。
- 📊 **A/B/C/D 四选一,三种输入条件**。NFS360([B 站](https://www.bilibili.com/video/BV1ScCyzaEKE/)),12 月 13 日。手写十个字母,称只给音频、只给无声视频、两者都给,三种情况都是 10/10。只有一位书写者,只做了一轮。
- ❌ **四个字全错**。蔡蔡TV([B 站](https://www.bilibili.com/video/BV1mcCyzaEy8/)),12 月 13 日。中文复现,模型一个字都没猜对。
- ❌ **电视台实测**。[TVBS](https://news.tvbs.com.tw/life/4065744)。写的是 "We are TVBS",模型分析了四分多钟,答的是 "I LOVE YOU"。
- 🎬 **看笔杆猜字**。Sky小羽([B 站](https://www.bilibili.com/video/BV1ftCUz8E6n/)),12 月 14 日。25 秒的测试视频,中文圈里播放量较高的一条。
- 🎬 **"I'm better than Claude"**。Techguyver([@techguyver](https://x.com/techguyver/status/2131599554143510807)),12 月 12 日。笔尖和纸不入镜,有声音。称模型还原了手写英文短句并重绘了笔迹。报道:[The Code](https://thecode.media/gpt-63-astra-prochitala-rukopisnyj-tekst-ne-vidya-samu-nadpis/)。
- 🎬 **记者实测:31 分钟猜出"第一财经"**。刘晓洁([第一财经](https://www.yicai.com/news/103484142.html) · [安全内参](https://www.secrss.com/articles/96620)),12 月 16 日。10 秒视频(299 帧),笔尖和纸都在画面外,有声音,最高推理档位、单句提示词。模型重建轨迹并猜出四个字。报道指出嘈杂环境下准确率会下降。
- 📊 **九个汉字,对六个**。毛三说([知乎](https://zhuanlan.zhihu.com/p/2116216345616504767)),12 月。34 秒视频,握拳挡住笔尖,不给选项和字数。写了「你能给人拍宣传片吗」,Astra 猜成「你能给人物写传记吗」:按位置对六字,整句意思变了。
- 🎬 **画面外写下 "Do not study hard"**。卜寒兮([知乎](https://www.zhihu.com/question/2115698343007593278/answer/2115961480625628257)),12 月。笔尖和字迹全程在画面下沿之外,有声,只露部分笔杆。称 Codex 里的 Astra 猜对了整句。
- 🎬 **12 分钟猜出"南昌大学"**。Yuumi([网易智能](https://c.m.163.com/news/a/LE9L1P2600097U7T.html) · [C114](https://www.c114.net.cn/industry/159136.html)),12 月 13 日。10.4 秒抖音竖屏视频,笔尖和纸不入镜,保留摩擦声,在 Codex 中运行,耗时 12 分 19 秒答出四个字。
- ⚠️ **36 氪实测:唐诗猜中,英文连笔失手**。APPSO / 36 氪(转引自 [KOCPC](https://www.kocpc.com.tw/archives/707409)),12 月。仅提示"已知为中文",Astra 用近 10 分钟对齐声轨摩擦声与两个三点水偏旁,猜出名句「桃花潭水深千尺」。同一作者改写连笔英文 "Stay weird, be different",前半句没认出,只答出 "be different"。
- 🎬 **只听写字声(无视频)**。香草豐川祥([B 站](https://www.bilibili.com/video/BV1hQCXz8ENS/)),12 月 14 日,只给 44 秒抄诗录音外加"简体中文、七言绝句"两个提示,称猜出整首诗。史大队长([B 站](https://www.bilibili.com/video/BV1gqUFzZEdF/)),12 月 14 日,也称只靠写字声反推成功。
- 🎬 **更多中文圈笔杆复现(单条视频)**。傅盛([B 站](https://www.bilibili.com/video/BV1vrCDzbEjd/),12 月 14 日,复杂英文单词);超侠NuCris([B 站](https://www.bilibili.com/video/BV153C1zyEDR/),12 月 13 日,19 秒视频分析约 27 分钟,还原 9 个字母);HHR小胡([B 站](https://www.bilibili.com/video/BV1RZCSzZE4E/),12 月 14 日,给了 13 个字的字数提示,提醒常见短语比随机内容容易得多);一个话剧爱好者([B 站](https://www.bilibili.com/video/BV1BHCkzgEPy/),12 月 13 日,6 字全中);TRIPFZ([B 站](https://www.bilibili.com/video/BV1aqC2z1EbC/),12 月 13 日,耗时 6 分钟);欢乐时光就要来啦([B 站](https://www.bilibili.com/video/BV1UNC2zqE7H/),12 月 13 日,指出模型依赖上下文并中途修正追踪点)。
- ⚠️ **跨模型手写对比与质疑**。dycsrl([B 站](https://www.bilibili.com/video/BV1r5CyzXEH4/)),12 月 13 日。用潦草手写体写「我爱中国」做极限测试。称 Astra 在最高档位花了 1.5 小时才认出第一行,而 Gemini 也能复现,本地 Qwen4 35B 只错一个字。
- ❌ **又一次完整失手**。七际_Sun([B 站](https://www.bilibili.com/video/BV1cQCQzrEsD/)),12 月 14 日。遮挡笔尖和字迹后,Astra 没能猜出所写内容。
- ⚠️ **V2EX 网友跨模型实测备注**。idigger([V2EX](https://www.v2ex.com/t/1264589)),12 月 14 日。在讨论笔尖识别的帖子里留言称自己实测 Claude Opus 5.5 做到了而 GPT-6.3 Astra 没做到,未附原视频和提示词日志。
- 🎬 **8 秒英文写字视频**。曹一凡同学([B 站](https://www.bilibili.com/video/BV15DCCzgEzA/)),12 月 13 日。纸面和笔尖都在镜头外,只给 8 秒视频、半截笔杆和摩擦声。
- 🎬 **看笔帽轨迹猜孩子手写字(13 分钟)**。木妈([小红书](https://www.xiaohongshu.com/explore/6b2002d6000000000901985d),见[什么值得买](https://post.m.smzdm.com/p/ae6o6053/)),12 月。拍孩子写字,只露笔帽轨迹和声音,Astra 推理 13 分钟后给出答案。
- ⚠️ **笔杆黑线充当追踪锚点**。小红书博主([小红书](https://www.xiaohongshu.com/explore/6b215172000000001402385b),见[什么值得买](https://post.m.smzdm.com/p/a4q68x77/)),12 月。手挡住了笔尖,但作者复盘时发现笔杆上的两条黑线没遮住,相当于给模型留了参照物。

分析:[Pasquale Pillitteri:测试与局限](https://pasqualepillitteri.it/en/news/43025/gpt-6-3-astra-reads-pen-handwriting-video-tests) · [36 氪谈这波热潮](https://eu.36kr.com/en/p/4112906624321026)

## 打字

键盘不入镜,或者干脆只有录音。

- ⚠️ **手机拍打字,键盘不入镜**。u/TheReal4982 发在 [r/OpenAI](https://www.reddit.com/r/OpenAI/comments/1yj4jm9/),12 月 12 日,经 [@1Umairshaikh](https://x.com/1Umairshaikh/status/2131804016153878874) 和 [@TrungTPhan](https://x.com/TrungTPhan/status/2131925071069663676) 在 X 上传开。模型答出了其中几个词,并且没有说出疑似密码的那一段。后续信息显示:主要靠的是声音,模型拿这段声音和同一把键盘之前的录音做了比对,换成随机字符后基本失败。[What the Fact](https://whatthefact.app/fact-checks/2026-12-13-gpt-6-3-astra-reads-keystrokes-from-phone-video-of-hands) 把"只靠视频"这个说法判为误导。分析:[Pasquale Pillitteri](https://pasqualepillitteri.it/en/news/42305/gpt-6-3-astra-keystrokes-from-video-test)。
- ⚠️ **只给打字录音,随手打的中文**。歸藏([@op7418](https://x.com/op7418/status/2132000510773432730)),12 月 13 日。他说内容是随便打的,模型猜中了。把同一段音频发给两位朋友,[都没能复现](https://x.com/op7418/status/2132026916198871121),他怀疑模型可能读了他电脑上的内容。让 Gemini 审查任务日志,结论是[没有作弊](https://x.com/op7418/status/2132044620922278186)。朋友用了他的提示词之后,[也猜中了一部分](https://x.com/op7418/status/2132057296339616066)。
- 🎬 **打字视频,Persistent 模式**。鸡毛哥([@zhang_baoqing](https://x.com/zhang_baoqing/status/2132043418088206589)),12 月 13 日。称模型靠声音加画面还原了原文。
- 🎬 **听键盘声猜古诗**。破壁人5th([B 站](https://www.bilibili.com/video/BV1FnC2ztE2V/)),12 月 13 日。模型说出了正在打的那首诗。名篇比任意文本好猜得多。
- 🎬 **Astra 对比 Claude 猜诗**。AndsomeR([B 站](https://www.bilibili.com/video/BV1w5UFzCE8x/)、[linux.do 帖子](https://linux.do/t/topic/3362295)),12 月 15 日。称同一提示词下 Astra 猜中、Claude 没猜中。没有给出测试次数。
- ⚠️ **23 秒打字录音,录音公开**。menzi11([my-keyboard-snitched](https://github.com/menzi11/my-keyboard-snitched)),讨论见[知乎问题](https://www.zhihu.com/question/2115855807636160853)。WAV 文件和提示词都在仓库里,谁都可以自己盲测一遍。知乎回答里[有人称](https://www.zhihu.com/question/2115855807636160853/answer/2116114462168069257) Astra 猜出了古诗而 GLM 5.4 Max 跑了 47 分钟没猜中(后来的 DeepSeek 回答引用了网上讨论,不算盲测),也有[另一位答主](https://www.zhihu.com/question/2115855807636160853/answer/2116341137623495608)用自己的非古诗录音在 Ultra 模式下连字数都没猜对。
- ⚠️ **换首诗听键声**。马娟([linux.do](https://linux.do/t/topic/3365373)),12 月,称 Astra 猜中了《静夜思》,而一位[读者](https://linux.do/t/topic/3365373/9)反馈《定风波》被错认成《水调歌头》(未指明型号)。
- 🎬 **48 秒手机录键盘声,包含两次删除**。程序员阿江-Relakkes([B 站](https://www.bilibili.com/video/BV1juUGzvEvh/)),12 月 16 日。48 秒打字录音,最后屏幕上只剩三个感叹号。模型猜出了中间两轮退格删除,但标点和大小写有误差。
- ⚠️ **机械键盘录音与绕过安全护栏**。李楠([IT之家](https://www.ithome.com/1/043/143.htm)),12 月 16 日,及与`@第欧根尼`的联合复测(见[什么值得买](https://post.m.smzdm.com/p/arzlk3dz/))。纯机械键盘打字录音测试中,Astra 仅在第一句漏了"今天"二字并补了缺失标点。据报道,第一轮在提示词里直接说明侧信道原理时触发护栏被拒,第二轮不提攻击原理、连续沟通约 6 分钟后绕过限制并高准确率还原。
- ⚠️ **给提示词与不给提示词的打字对比**。琪猫猫来了全秒了([B 站](https://www.bilibili.com/video/BV19pCQzhE14/)),12 月 14 日。用 GPT-6.3 Astra Max 测键盘录音;作者坦白前两句给了输入内容提示,第三句没给提示但可能沿用了上下文惯性。
- 📊 **从 Astra 蒸馏出的开源声学解码工具**。[rocketeee/acoustic-keystroke-decoder](https://github.com/rocketeee/acoustic-keystroke-decoder),12 月。可移植 Agent 技能包与 CLI,在 106 键中文拼音录音上对比了 15 种信号特征(原始 20–20 kHz 无窗瞬态波形严格跨块 Top-1 达 84.7%、Top-3 93.9%,而 Log-Mel 仅 40.8%),并通过了 76 键防背诵陷阱盲测(Top-1 86.1%,整句汉字与标点 100% 还原)。

## 手机密码

- 📊 **五段视频,屏幕完全遮住**。Intelligence(原 DesignArena,[@Intelligence_ai](https://x.com/Intelligence_ai/status/2132995321836052915)、[John Fish](https://x.com/thejohnfish/status/2133030532489646195)),12 月 16 日。5 段里有 4 段,正确密码出现在 Astra 的前十次猜测中(分别在第 1、3、4、8 次猜中)。Gemini 4 Neon 是 5 中 1。Claude Opus 5.5 五段全部拒绝。样本只有五段,十次内猜中就算成功,测试方法没有公开,视频是否带声音也不清楚。报道:[Android Authority](https://www.androidauthority.com/viral-gpt-6-3-astra-type-guess-phone-password-3747103/) · [TokenPost](https://www.tokenpost.com/news/technology/76281) · [MLQ.ai](https://mlq.ai/news/openais-gpt-63-astra-guesses-4-of-5-obscured-phone-pins-from-video-in-small-test/) · [CyberSecurityNews](https://cybersecuritynews.com/gpt-6-3-astra-guess-your-phone-pin/) · [Clash Report](https://clashreport.com/world/articles/viral-tests-claim-openai-s-gpt-6-3-astra-can-guess-phone-pins-from-video-oydr88nkjd)

## 读唇

视频静音。

- 📊 **拿自己的播客片段做盲测**。Alex Volkov(ThursdAI),12 月 16 日。52 秒视频去掉音轨,共 184 个词。不给工具时模型只对了 15 个词,8.2%。给了工具之后,它自己找了四个开源读唇模型并行跑再综合,达到 71.7%。报道:[TokenPost](https://www.tokenpost.com/news/technology/76517) · [MarsBit](https://news.marsbit.co/flash/20261216175115218873.html)
- 🎬 **90 个字猜中 40 个**。歸藏([@op7418](https://x.com/op7418/status/2132015279509328183)),12 月 13 日。他的原话是:可以读,但成功率不高,调用了工具。
- ⚠️ **步行者队场边情侣**。Alex([@alexmichael](https://x.com/alexmichael/status/2132910727107080670)),12 月 15 日。称模型从无声画面里还原出了完整对话。这对情侣此前已经对媒体讲过聊了什么,所以分不清模型的输出是读出来的还是网上本来就有的。
- ⚠️ **让模型自己写读唇工具,读詹姆斯的视频**。Kris Kay([@thekriskay](https://x.com/thekriskay/status/2132498722500083835)),12 月 14 日。让 Astra 写了个读唇工具,拿一段 2024 年著名的詹姆斯场边视频来试。[ITavisen](https://itavisen.no/2026/12/16/ai-avslorer-pin-koder-passord-personvern/) 和 [Read My Lips AI](https://www.youtube.com/watch?v=6lnYL2c4Kb0) 指出该片段早在 2024 年就被全网唇语解读并广为传播,不给上下文提示做严格盲测时几乎无效。
- ⚠️ **自称无声读唇 100% 准确,后撤回**。Caleb Eom([@calebfoundry](https://x.com/calebfoundry/status/2132211633027961219)),12 月 13 日。最初声称无声视频读唇准确率 100%。被加社区注释后,他在 12 月 14 日[澄清](https://x.com/calebfoundry/status/2132503593827627151)转录文本其实来自另一套语音转录服务,Astra 只负责搭建脚手架和后期润色。解析:[差生数码](https://www.youtube.com/watch?v=Vxv6zkmdtyc)。
- 🎬 **静音电影片段的中文方言读唇**。梅干菜烧饼不加肉([B 站](https://www.bilibili.com/video/BV1zjUuzAE9D/)),12 月 15 日。去掉电影名场面音轨,称还原了中文台词并合成了方言配音。经典影视桥段存在较强的记忆与语境先验。其他 B 站尝试:[沧溟客-](https://www.bilibili.com/video/BV1JLm2zvEm7/)(12 月 16 日)、[白毛钢板萝莉大王](https://www.bilibili.com/video/BV1MVUKzBEaa/)(12 月 15 日,作者注明属于主观推算)。

报道:[gori.me(日文)](https://gori.me/it/173913)

## 光线、反光与遮挡的摄像头

- 🎬 **看白纸上的反光猜电影**。子时以后([B 站](https://www.bilibili.com/video/BV1tcUuz5Emt/)),12 月 15 日。36 秒无声的白纸反光,给出的答案是《大话西游之月光宝盒》。据作者说明,模型可以联网搜索和写代码,候选范围是豆瓣 Top 250。
- ⚠️ **从眼球反光读屏幕文字**。Yev Marusenko([@DoctorYev](https://x.com/DoctorYev/status/2132540568379220366)),12 月 14 日。用 iPhone 同时拍下自己的脸和笔记本,让模型从眼球反光里读屏幕内容。他发了[拍摄方式](https://x.com/DoctorYev/status/2132564544778305811),被质疑造假后又发了一条[更小字号的后续](https://x.com/DoctorYev/status/2132884162206220649)。原演示画面标注了置信度仅 3–11% 的 "SIMULATED GUESSES",未提供准确率;AI 产品负责人 Alexander Biryukov 用高清画面和放大文字[实测复现失败](https://www.techtimes.co.uk/tests-challenge-gpt-63-astra-password-eye-reflections-1811161),一个字符都没认出。
- 🎬 **用白纸挡住摄像头**。Hanzhi Liu([@trackoor](https://x.com/trackoor/status/2132669826766414203)),12 月 15 日。称模型还原出了 2×2 的屏幕画面,并在 78 秒内认出了屏幕上正在播放的 YouTube 视频。报道:[RuntimeWire](https://runtimewire.com/article/researcher-says-gpt-6-3-astra-read-his-screen-through-a-paper-covered-webcam-in)。

## 马赛克与遮挡文字

模型把字体参数和候选文本重新打码,再去比对残留的像素色块。

- 🎬 **3 分钟还原 4 位数字马赛克**。coolfan([V2EX](https://www.v2ex.com/t/1264816)),12 月 15 日。截图里的 4 位数字被打了马赛克,图上另有未打码的数字 "4" 可做字体参照。Astra 在约 3 分钟内枚举候选数字反推出原值。回复区里用户 Haku 在另一位网友的图上复现了同样手法,用 10 种字体把 0000–9999 模拟打码后比对 44 个色块。
- ⚠️ **微信马赛克穷举 40 万种写法 vs. 冷门消息**。手工川([BlockBeats](https://www.theblockbeats.info/flash/383098)),12 月 16 日。第一轮测了 5 条打码微信聊天记录:Astra 按气泡宽度估字数、调用系统字体重新打码比对,半小时内枚举 "1"–"99,999" 加空格近 40 万种组合,还原出包括「合同金额是 1000 万」在内的对话。后续加测 3 条冷门消息(跑了 40 多分钟):第一条只猜出「你好 我是」但确定不了名字,第二条大意接近但三个交易代码错了一个,第三条因色块重合放弃。
- ⚠️ **公开宣传文案 vs. 一小排灰格子**。小雨AI验货局([B 站](https://www.bilibili.com/video/BV1NTUuzgEcF/)),12 月 15 日。测了两张打码图:第一张只有一小排灰格子,模型直接表示识别不出来;第二张露出一个「免」字,耗时 6 分 56 秒校准字号并匹配 X Premium 的公开文案,还原出 24 个字。
- ⚠️ **微信打码截图:30 行漏了 7 行**。程序员阿江-Relakkes([B 站](https://www.bilibili.com/video/BV1juUGzvEvh/)),12 月 16 日。在一张打码微信聊天截图上,模型猜中了项目名 `VibeBar`,色块匹配接近但有轻微替词,30 行里漏了 7 行。

## 只听声音

- ⚠️ **骰盅里的点数**。动物园园长([@weiyux2021](https://x.com/weiyux2021/status/2132494564850282712)),12 月 14 日。视频里猜 3、开出来是 3。六个点数蒙一个本来就有六分之一的概率中,单次猜中说明不了什么。翻车案例:[TVBS](https://news.tvbs.com.tw/life/4065744) 实测开出 1、模型猜 5;[凰家评测](https://pingce.ifeng.com/c/8yu5mxaD3tH)(12 月 16 日)实测翻车;[翼枫](https://www.zhihu.com/question/2115698343007593278/answer/2116109643785180154#comment-11636807334)首猜 1、实际是 5;超侠NuCris([B 站](https://www.bilibili.com/video/BV167UuzaEER/),12 月 15 日)做完 9 万次物理模拟仍然猜错;15460690963_bili([B 站](https://www.bilibili.com/video/BV1L8U3zAEkQ/),12 月 16 日)先猜 1 后改猜 4,实际为 3。另一次尝试:[北荒孤鳩](https://www.bilibili.com/video/BV1eEUAzqEMJ/)(B 站,12 月 15 日)。另一边,台湾测试者 Sliven 褚崇名([Whoops SEO](https://seo.whoops.com.tw/gpt-6-3-astra-multimodal-physics-verification/),12 月 16 日)称用 1,800 次六自由度刚体模拟对齐 5 个撞击声峰后猜中(加权胜率 64.2%),李莫游([B 站](https://www.bilibili.com/video/BV1WVUFz5Ey7/),12 月 15 日)发了追踪摇盅运动的视频。宝玉([@dotey](https://x.com/dotey/status/2132919690213441783),12 月 15 日)质疑爆款视频里的模拟画面是否知道结果后反向生成。
- 🎬 **听倒水声判断水量**。北斗导航Compass([B 站](https://www.bilibili.com/video/BV1cWUwzLEv5/)),12 月 15 日。模型估计 200 和 240 毫升,量杯读数约为 200 和 250 毫升。
- 🎬 **听声辨热水**。--圈圈--([B 站](https://www.bilibili.com/video/BV1E7UTzREje/)),12 月 15 日。纯音频测试,让 Astra 从倒水声判断是不是热水。
- 🎬 **用 56 秒声音重建场景**。金子([@lawery_rolin](https://x.com/lawery_rolin/status/2131565952256930149)),12 月 12 日。只给声音,不说发生了什么,模型用代码重建了画面。帖子是上下对比视频,没有评分。
- 📊 **听发动机声音诊断故障**。[@atareh](https://x.com/atareh/status/2132229301802295714),12 月 13 日。六段故障车的纯音频,每段都开新对话。6 段里有 5 段第一次就猜对。六个故障里只有两个经过拆解确认。[详细记录](https://www.makenomistakes.com/guides/astra-car-mechanic-test) · [Clash Report](https://clashreport.com/world/articles/gpt-6-3-astra-diagnoses-cars-audio-68ny5yvityk) · 后续独立站点:[carnoise.app](https://carnoise.app)。
- 📊 **纯音频回声定位走迷宫**。Reddit 用户([r/OpenAI](https://www.reddit.com/r/OpenAI/comments/1yjkq04/63astra_can_navigate_using_echolocation/)),12 月 13 日。先测原始音频下限:没有绝对音高(集中在 ~1 kHz)、只能单声道听音(方向测试返回 "both" 或固定角度),低于 ~200 毫秒分不开滴答声与回声,从 ~350 毫秒起能稳定跟踪延迟(5–10 秒误差 1–3%),随后仅凭回声延迟音频走出盲走网格迷宫。
- 🎬 **通话背景里听出麻将声**。Ray Chui([YouTube](https://www.youtube.com/watch?v=6p_uQrRhAF8)),12 月 12 日。模拟一通"在办公室加班"的电话,背景混入微弱麻将牌声,Astra 在 28 秒内直接从音频 token 认出在打麻将(同场对比 Claude Fable 5.2)。
- 🎬 **敲桌面"弹琴"识别曲目与错音**。数字生命卡兹克([网易智能](https://c.m.163.com/news/a/LE9L1P2600097U7T.html)),12 月 16 日。只在办公桌上用手指敲出节奏、没有乐器声,称模型猜出曲目并还原了末尾故意敲错的一个音。

## 牌局与遮挡物

在洗牌或动作遮挡过程中追踪不可见物体的状态。

- ❌ **切牌猜顶牌**。字母榜([知乎](https://www.zhihu.com/question/2079054472190469850/answer/2116322388166165958) · [36 氪](https://eu.36kr.com/zh/p/4113471639799298)),12 月。先给出整副牌的初始顺序,再给切牌视频,问最上面是哪张牌。Astra 猜原来第 16 张的红桃 8,实际是第 11 张的黑桃 10。
- 🎬 **洗牌 23 轮追踪牌序**。这儿有料([B 站](https://www.bilibili.com/video/BV1i5UAzgExr/)),12 月 15 日。全程不翻牌连续洗牌 23 轮,称模型从穿插顺序中倒推出牌位置。单条视频,未独立核实。
- ⚠️ **围棋猜先(单双数演绎视频)**。弈客万里行([B 站](https://www.bilibili.com/video/BV1o6UMzoEea/)),12 月 16 日。画面看似对棋罐和握拳做三维建模来猜白子单双,但视频简介明确注明「本片为趣味演绎,非产品实测」。

## 同一波热度,但不算侧信道

和上面那些一起走红的测试。这里模型是直接看到证据的,严格来说不算侧信道。

- **碎纸复原**。thijs([@thijs](https://x.com/thijs/status/2132926162313920640)),12 月 15 日。四份文件过了 [P-4 级碎纸机](https://x.com/thijs/status/2132945718017232942),模型根据一张俯拍扫描图在 20 分钟内拼回。thijs 随后说明这条演示视频是剪辑包装后的成品,并非未剪辑的原始录屏。Hardik Desai [另做了一次](https://x.com/hardiksd/status/2132934369367269654),只用一张照片时还原的文字对不上,[补拍特写后接近了](https://x.com/hardiksd/status/2132939367463457262)。报道:[RuntimeWire](https://runtimewire.com/article/gpt-6-3-astra-shredded-documents) · [IT之家](https://www.ithome.com/1/042/665.htm) · [Fstoppers](https://fstoppers.com/artificial-intelligence/stanford-student-says-ai-model-rebuilt-shredded-photo-and-three-documents-20-906019)
- **萨姆·奥尔特曼碎纸简历(41 分钟,底栏拼反)**。数字生命卡兹克([网易智能](https://c.m.163.com/news/a/LE9L1P2600097U7T.html)),12 月 16 日。团队先花 30 分钟把碎纸逐片摊平且字面朝上,并禁止联网搜索。模型在 41 分钟内拼出了姓名和工作经历,但把最下面「投资与教学」和「教育背景」两栏的顺序拼反了;且名人简历本身不能排除训练记忆。
- **16 条自制火车票碎纸拼图**。差生数码([YouTube](https://www.youtube.com/watch?v=Vxv6zkmdtyc)),12 月 15 日。把自制车票切成 16 条,在已知朝向、无重叠缺损的情况下演示本地像素接缝拼接,说明干净平铺扫描件为什么能拼出。
- **撕碎的纸条拼图(Gemini 3)**。Space Kangaroo([YouTube](https://www.youtube.com/watch?v=yyZWQ8q6l4M)),见 [Supercar Blondie 报道](https://tech.supercarblondie.com/man-tests-if-gemini-3-ai-can-successfully-repair-torn-piece-of-paper-as-image-puzzle/)。四片拼对了句子,换成另一句撕成六片后两次都没读对。
- **无人机视频定位**。[@Asia_Intel](https://x.com/Asia_Intel/status/2131853420709793890),12 月 12 日。一段 19 秒的 FPV 视频加缅甸语配文,模型定位到缅甸的一个村子,自称误差约 25 米。没有独立验证,质疑者认为配文已经缩小了范围。报道:[Clash Report](https://clashreport.com/world/articles/openai-astra-geolocation-myanmar-drone-video-r5vnkpp5y2)。
- **四张从未公开的照片**。matiksのあい([B 站](https://www.bilibili.com/video/BV1GTUKzkE3R/)),12 月 15 日。作者称四个拍摄地点全部找到。
- **轮渡照片定位**。朝阳不吐不快([B 站](https://www.bilibili.com/video/BV1EbmDzGEpE/)),12 月 16 日。称定位了一张芬兰往返瑞典轮渡上的实拍照片。
- **经艺术演绎的定位与航班视频免责声明**。两条热传 B 站视频——并非吉米([BV1Z1UgzwERV](https://www.bilibili.com/video/BV1Z1UgzwERV/),12 月 16 日,照片定位)和 ChanticoC([BV1pbUKztEFB](https://www.bilibili.com/video/BV1pbUKztEFB/),12 月 15 日,无陆地照片找航班)——均在简介中注明推理画面或视频经过艺术化演绎或由模型生成,不代表真实能力展示。

## 报道与事实核查

- [What the Fact:打字视频的说法](https://whatthefact.app/fact-checks/2026-12-13-gpt-6-3-astra-reads-keystrokes-from-phone-video-of-hands),判定为误导
- [Android Authority 谈密码测试](https://www.androidauthority.com/viral-gpt-6-3-astra-type-guess-phone-password-3747103/),列出了存疑的理由
- [Tech Times UK 谈眼球反光测试](https://www.techtimes.co.uk/tests-challenge-gpt-63-astra-password-eye-reflections-1811161),含 Alexander Biryukov 复现失败的记录
- [Ievgen Kovalevskyi:防备镜头外笔杆、键声与眼球追踪](https://ikovalevskyi.com/en/blog/gpt-6-3-astra-privacy-keystrokes-pen-eye-protection)
- [ExplainX 核查 Reddit 打字视频(声称 vs. 核实)](https://explainx.ai/blog/gpt-6-3-astra-reads-typing-from-phone-video-reddit-test-audio-claimed-vs-verified-december-2026)
- [Schneier on Security: AI 从音频恢复打字内容](https://www.schneier.com/blog/archives/2026/12/ai-recovers-typing-from-audio.html)
- [ITavisen(挪威文):密码、打字与詹姆斯读唇测试的局限](https://itavisen.no/2026/12/16/ai-avslorer-pin-koder-passord-personvern/)
- [Chetan Pujari:GPT-6.3 Astra 能从普通视频里挖出什么](https://chetanpujari.substack.com/p/what-gpt-63-astra-can-pick-up-from)
- [动区动趋 BlockTempo(繁体中文)谈眼球反光读密码争议](https://www.blocktempo.com/gpt-astra-eye-reflection-password-risk-crypto/)
- [ETtoday(繁体中文)报道碎纸复原实测](https://ai.ettoday.net/news/3289903)
- [新浪新闻:会议软件与操作系统会针对听音辨字推出防护吗](https://k.sina.cn/article_7879848900_1d5acf3c406803e1an.html)
- [Clash Report 综述](https://clashreport.com/world/articles/viral-tests-claim-openai-s-gpt-6-3-astra-can-guess-phone-pins-from-video-oydr88nkjd):密码、打字、读唇
- [Tablet News 谈手写测试](https://tablet-news.com/gpt-6-3-astra-tests-suggest-hand-movements-can-reveal-writing-outside-a-video-frame/)
- [KOCPC 拆解](https://en.kocpc.com.tw/archives/29371):笔杆、骰子、瞳孔反光([中文后续拆解](https://www.kocpc.com.tw/archives/707409))
- [BlockBeats 谈微信马赛克穷举还原](https://www.theblockbeats.info/flash/383098)
- [第一财经记者笔杆实测与 3D 案例盘点](https://www.yicai.com/news/103484142.html)
- [什么值得买:笔杆猜字热潮与"抽卡"质疑](https://post.m.smzdm.com/p/am9o23gv/) · [哪些情况真不准](https://post.m.smzdm.com/p/arzlk3dz/) · [技术拆解](https://post.m.smzdm.com/p/a4q68x77/) · [真假核验](https://post.m.smzdm.com/p/ae6o6053/)
- [癫の仁视频核查:拆解 Astra 爆款"神迹"(B 站)](https://www.bilibili.com/video/BV14Fm2z1E83/)
- [Wisely Chen(繁体中文)](https://ai-coding.wiselychen.com/gpt-6-3-astra-multimodal-side-channel-enterprise-opsec/):对办公室安全意味着什么
- [EconoTimes 谈读唇盲测](https://econotimes.com/GPT-6-3-Astra-Accuracy-Rises-From-8-2-to-71-7-After-Tool-Access-1787278)
- [Qiita(日文):基准测试与系统卡注意事项](https://qiita.com/akira_papa_AI/items/8b3e3e0161342c0ac272) · [note.com 17 条 X 实测汇总](https://note.com/renkon40/n/n1e171208e27c)
- [Wikitree(韩文)报道听发动机声诊断故障](https://www.wikitree.co.kr/articles/1183513)
- [OpenAI GPT-6.3 Astra System Card](https://deploymentsafety.openai.com/gpt-6-3-astra/)

## 背景

这类攻击在安全领域的论文里已经存在多年,每一种都要专门训练一套系统。新的地方在于,现在是一个通用模型凭一句提示词就去尝试。

- [A Practical Deep Learning-Based Acoustic Side Channel Attack on Keyboards](https://arxiv.org/abs/2308.01074)。Harrison、Toreini、Mehrnezhad,2023。用手机录音识别按键。
- [Towards a General Video-based Keystroke Inference Attack](https://www.usenix.org/conference/usenixsecurity23/presentation/yang-zhuolin)。Yang 等,USENIX Security 2023。从手部动作视频推断打字内容。
- [HW-Spy: Handwriting Inference by Tracing Pen-Tail Movements](https://rtcl.eecs.umich.edu/rtclweb/publications/)。Huang、Shin,ACM CCS 2025。从镜头外笔尾运动推断手写内容(英文大写字母准确率 79.5%–84.2%)。
- [WritingHacker: Audio-based Eavesdropping of Handwriting via Mobile Devices](https://dl.acm.org/doi/10.1145/2971648.2971681)。Yu、Jin、Nahrstedt,ACM UbiComp 2016。通过手机录音里的纸笔摩擦声窃听手写内容。
- [Beware, Your Hands Reveal Your Secrets!](https://dl.acm.org/doi/10.1145/2660267.2660360)。Shukla 等,ACM CCS 2014。从移动设备输入时的手部运动学推断 PIN 码。
- [iSpy: Automatic Reconstruction of Typed Input from Compromising Reflections](https://dl.acm.org/doi/10.1145/2046707.2046769)。Raguram 等,ACM CCS 2011。从眼镜与眼球反光中还原屏幕输入内容。
- [Tempest in a Teapot: Compromising Reflections Revisited](https://doi.org/10.1109/SP.2009.20)。Backes 等,IEEE S&P 2009。从日常物体表面的反光中恢复文字。
- [Side Eye](https://arxiv.org/abs/2301.10056)。Long 等,IEEE S&P 2023。从手机摄像头的图像流里恢复声音。
- [The Visual Microphone](https://people.csail.mit.edu/mrub/VisualMic/)。Davis 等,ACM SIGGRAPH 2014。从高速视频里的物体微振动中被动还原声音。
- [EyeQ: Exploring Corneal Reflection for Mobile Context Sensing](https://arxiv.org/abs/2611.13640)。2026。用视觉语言模型从角膜反光推断周围环境。
- [LipNet: End-to-End Sentence-level Lipreading](https://arxiv.org/abs/1611.01599)。Assael 等,2016。端到端句级视觉读唇。
- [VisiSploit: An Optical Covert-Channel to Leak Data through an Air-Gap](https://arxiv.org/abs/1607.03946)。Guri、Zadov、Elovici,2016。利用显示器光学信号进行气隙泄露。
- [Listen to Your Key: Towards Acoustics-based Physical Key Inference (SpiKey)](https://dl.acm.org/doi/10.1145/3376897.3377853)。Ramesh、Ramprasad、Han,ACM HotMobile 2020。通过插钥匙时的声音推断实体钥匙齿形。
- [My Smartphone Knows What You Print: Exploring Smartphone-based Side-channel Attacks Against 3D Printers](https://dl.acm.org/doi/10.1145/2976749.2978300)。Song 等,ACM CCS 2016。从声学与传感器侧信道还原 3D 打印模型几何形状。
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
