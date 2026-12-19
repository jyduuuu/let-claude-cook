[**English**](README.md)　/　[**简体中文**](README.zh-CN.md)　·　[全部提示](docs/index.zh-CN.md)　·　[开源工具](docs/sources.zh-CN.md)

![Let Claude Cook，xQc直播画面与提示手册标题](assets/cover.png)

# Let Claude Cook

**把还说不清的想法变成能验证的请求。** 这里有31条可以直接复制的提示，覆盖编程、研究和写作。手册用一款虚构的赛车游戏串起整套方法。标题借了直播的梗，提示都是纯文本，可以交给你常用的模型。

## 从一句话开始

“屏幕上东西太多了。”玩家是想看清路面、想要更真实的仪表盘，还是想及时看到警告？每一种理解都会带来不同的设计。给模型一张截图、一段口述或一条随手写的想法，再试试这几句话。

```text
我这句抱怨最可能指哪两种不同的问题？
用我的例子，各展示一个具体的改法。
教我一个能帮我区分它们的专业概念。
我可以花五分钟做个什么试验，弄清自己真正想要哪一种？
```

灵感来自[xQc和Lauren Tan的对话](https://x.com/carlosnoriega/status/2132438197300789485)。Lauren后来[推荐了两个技能](https://x.com/poteto/status/2132280461514924209)。[Reframe](https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md)帮你找准问题，[Sharpen](https://github.com/cursor/plugins/blob/main/pstack/skills/sharpen/SKILL.md)帮你设计下一步验证。

## 按手头的问题选一条

| 当前情况 | 直接打开提示词 |
| --- | --- |
| 想法还很模糊 | [把一段口述变成任务](prompts/ask.zh-CN.md#p01) · [学到能改变设计的词](prompts/ask.zh-CN.md#p02) · [只采访真正影响方向的问题](prompts/ask.zh-CN.md#p04) |
| 需要可靠的调研依据 | [向专业人士借一张空白表](prompts/research.zh-CN.md#p07) · [先取样，再查猜想](prompts/research.zh-CN.md#p08) · [判断论文值不值得复现](prompts/research.zh-CN.md#p10) |
| 想重新思考一篇已完成的论文 | [重新思考已完成的论文](prompts/learn.zh-CN.md#p31) |
| 想尽快试用原型 | [先做最能判断方向的原型](prompts/build.zh-CN.md#p13) · [把反复调参变成现场试验](prompts/build.zh-CN.md#p14) · [把故障变成可重放的测试](prompts/build.zh-CN.md#p16) |
| 对结果不满意 | [让验收标准独立于改动](prompts/review.zh-CN.md#p19) · [用短样找出不满意的原因](prompts/review.zh-CN.md#p22) · [把新反馈合回原目标](prompts/review.zh-CN.md#p24) |
| 想复用一次成功经验 | [让长项目顺利接续](prompts/learn.zh-CN.md#p25) · [公平比较两版提示](prompts/learn.zh-CN.md#p28) · [从成功会话提炼技能](prompts/learn.zh-CN.md#p29) |

## 三种读法

- **跟着案例学** · [从一句模糊的愿望到一次有用的验证](docs/guide.zh-CN.md)用一圈赛车串起需求与测试，也解释空白工作表、中性检索和独立检查背后的证据。
- **直接找提示词** · [完整目录](docs/index.zh-CN.md)链接到全部31条提示和可复制的文本块。每条都能单独使用。替换括号中的内容，添一个具体例子，留下真正重要的约束。
- **回到原始材料** · [开源工具与一手资料](docs/sources.zh-CN.md)收录相关项目、模型指南、实验和社区讨论。实践手册聚焦2026年11月15日至12月15日。

## 离线搜索

在GitHub上就能阅读并复制全部提示。想离线检索时，下载或克隆仓库，在根目录用Python 3.9或更新版本执行以下命令。脚本直接读取Markdown文件，仅用标准库，全程离线。

```sh
python3 cook.py --zh              # 列出中文提示
python3 cook.py --zh --find 记忆  # 搜索示例和正文
python3 cook.py --zh 13           # 只打印提示正文
python3 cook.py 13                # 同一条提示的英文版
python3 cook.py --check           # 检查中英文配对
```

中英文使用相同编号。搜索无匹配时返回状态码1。脚本只输出文本，由你决定把哪些内容交给模型。

## 贡献一个值得学习的失败案例

欢迎提供最初的请求、具体偏差、改进后的提示，以及能发现这次失败的检查办法。请用虚构或开放授权的例子，清理身份信息和元数据，同步更新两种语言与目录，再运行`python3 cook.py --check`。

## 出处与许可

原创文字与代码采用[MIT许可](LICENSE)。封面使用[Carlos Noriega分享的xQc公开片段](https://x.com/carlosnoriega/status/2132438197300789485)约00:32处的静帧，封面图片单独保留原有权利。各链接项目沿用各自的许可证。本项目由社区独立整理。
