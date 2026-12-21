# Operit Character Builder · 角色卡创作

在 [Operit](https://github.com/AAswordman/Operit) 里，用一句灵感做一张能随时聊天的陪伴卡，或者给同一个人换个故事，写一张剧情 RP 卡。

[下载 v0.1.13 安装包](https://github.com/Slothla/operit-character-builder/archive/refs/tags/v0.1.13.zip) · [安装和更新](#安装和更新) · [先试两张样卡](#先试两张样卡) · [反馈问题](https://github.com/Slothla/operit-character-builder/issues)

> **写卡前，请另建一个空白助手，不要直接用 Operit 默认人设。** 可以[下载空白制卡助手 JSON](https://raw.githubusercontent.com/Slothla/operit-character-builder/v0.1.13/examples/OCB-blank-assistant.json)，按酒馆卡导入角色库。选中它，新开文字聊天，再加载制卡 Skill。原来的默认角色可以保留。

**0.1.13 单文件版**　讨论、写卡、审卡和直接给酒馆 JSON 都在聊天里完成。安装包只放一个 `SKILL.md`，不用另读教程、建目录或配 Python。空白助手单独下载，参考资料和转换脚本留在源码仓库里。

> 帮我做个认识十年的发小。她嘴上很损，真碰到事又特别靠谱。别安排重逢，也不用写开场白，我想随时能找她说两句。

光是“嘴损又靠谱”，还不太好猜她下一句会说什么。比如你说“不用管我”，她会把晚饭挂在你家门把手上再走，还是回一句“行，有事喊我”，真的等你来找她？

**出卡前先对一遍。** 默认一次聊一个影响人物选择的问题。方向清楚后，Skill 会用三五句话讲清楚哪些是你定的、哪些是它建议补的，再问“按这版出卡吗？”这时可以点头、改一处，或者挑个细节继续聊。想跳过讨论，随时说“直接给我一版”或 `#生成`。

0.1.13 多了几项写完后的自查。中文开场有没有翻译腔或慢镜头腔，开场是不是自己在示范卡里不让写的习惯，规则有没有用故事里的说法，列出来的小动作会不会被挨个用掉，RP 里敲门来电是不是来得太巧。带 ◇ 记录的卡会提醒关掉 Waifu 模式。

0.1.12 起支持 [Simple RP Tracker 0.6 的阶段文案](#想把一部分判断交给插件时)。写分阶段的 RP 时，可以让角色每轮只读到眼下能做的事。原来的问答和出卡确认流程照旧。需要计数的 RP 默认用[可展开的 ◇](#不装插件也能记数)，不必装插件。

## 安装和更新

**首次安装**　在 Operit 的 Skill 管理页选 GitHub 导入，复制下面的完整地址，保留末尾的版本号。

```text
https://github.com/Slothla/operit-character-builder/tree/v0.1.13
```

也可以用浏览器[下载 v0.1.13 ZIP](https://github.com/Slothla/operit-character-builder/archive/refs/tags/v0.1.13.zip)，在 Operit 里选 **ZIP 导入**，无需解压。下载链接只用于浏览器，别把它粘贴到 GitHub 导入框。

**从旧版更新**

1. 先下载上面的 ZIP 作为备用。如果自己改过 Skill，请先备份整个 Skill 目录。
2. Operit 一代遇到同名 Skill 会拒绝覆盖。在 Skill 管理页只移除旧的 `operit-character-builder`，再用上面的固定版本地址或本地 ZIP 导入。
3. 打开 Skill 详情，展开 `SKILL.md`，确认标题是“Operit 角色制卡 0.1.13”。新开对话，重新选择 `operit-character-builder`，试试上面的发小设定。预期先聊设定，等你确认再出卡。

Operit 1.12.2 的 [GitHub 导入](https://github.com/AAswordman/Operit/blob/v1.12.2/app/src/main/java/com/ai/assistance/operit/data/skill/SkillRepository.kt#L94-L106) 会按仓库和分支或标签[复用 ZIP](https://github.com/AAswordman/Operit/blob/v1.12.2/app/src/main/java/com/ai/assistance/operit/util/SkillRepoZipPoolManager.kt#L77-L84)。只填仓库首页，可能重新装到缓存的旧版。固定版本不会自动跟随新版，以后更新时请回来复制新的版本地址。

如果标题已正确但仍然跳过确认，请在[反馈问题](https://github.com/Slothla/operit-character-builder/issues)时附上 Operit 版本、模型名、导入方式和去掉私人信息的首轮对话。

### 手动新建空白助手

在角色库点新建，取一个独立的名字，例如「制卡桌」。Operit 一代的[新建窗口会预填两项](https://github.com/AAswordman/Operit/blob/v1.12.2/app/src/main/java/com/ai/assistance/operit/ui/features/settings/screens/ModelPromptsSettingsScreen.kt#L879-L891)。清空角色设定和文字聊天补充，开场、语音补充和高级自定义提示留空，不挂额外标签。保存后用它新开文字聊天。只改名字会留下原来的语气。

一代的[默认文字设定](https://github.com/AAswordman/Operit/blob/v1.12.2/app/src/main/java/com/ai/assistance/operit/data/preferences/CharacterCardBilingualData.kt#L24-L58)强调全能助手身份和解释限制。语音补充另有身份、拒绝条件和句长要求。[普通文字和语音按模式分别取用](https://github.com/AAswordman/Operit/blob/v1.12.2/app/src/main/java/com/ai/assistance/operit/data/preferences/CharacterCardManager.kt#L634-L664)。空白助手能减少这些口吻对文稿的影响。应用的系统模板、个人偏好、历史消息和模型本身的规则仍可能影响结果。

### 手机反复报读写失败怎么办

Operit 一代加载 Skill 时会附上[完整正文和文件目录](https://github.com/AAswordman/Operit/blob/v1.12.2/app/src/main/java/com/ai/assistance/operit/core/tools/skill/SkillManager.kt#L198-L224)，还会提示模型优先使用脚本和终端。0.1.12 起已把出卡要用的方法、字段和转换规则放在入口里，普通制卡无需授予管理员权限。Skill 是文字指引，无法禁用宿主工具。

如果模型还反复读写文件，先中止工具调用，检查版本后新开聊天。可以直接说“只用当前对话写，不调工具，按刚才确定的设定给我六项文字”。需要可导入的卡时，可以说“只在回复里给酒馆 V2 JSON，不操作文件或角色库”。没有附件功能时，把完整 JSON 另存成 UTF-8 的 .json 文件即可。

如果确实要读取自己选的素材，先展开失败结果看完整文字。若出现 `Failed to read file: Current ROOT unavailable`，一代的[文件读取工具](https://github.com/AAswordman/Operit/blob/v1.12.2/app/src/main/java/com/ai/assistance/operit/core/tools/defaultTool/debugger/DebuggerFileSystemTools.kt#L595-L605)转述的是[当前执行方式不可用或未获授权](https://github.com/AAswordman/Operit/blob/v1.12.2/app/src/main/java/com/ai/assistance/operit/core/tools/system/AndroidShellExecutor.kt#L59-L107)。换写同一目录的路径通常没用。普通制卡直接粘贴素材即可，没必要开启 ROOT、安装额外工具或修改系统权限。只看到截断的报错时，仍需先核对完整文字。

**回退**　[0.1.12 单文件版](https://github.com/Slothla/operit-character-builder/archive/refs/tags/v0.1.12.zip) · [0.1.11 单文件版](https://github.com/Slothla/operit-character-builder/archive/refs/tags/v0.1.11.zip) · [0.1.10 单文件版](https://github.com/Slothla/operit-character-builder/archive/refs/tags/v0.1.10.zip) · [0.1.9 单文件版](https://github.com/Slothla/operit-character-builder/archive/refs/tags/v0.1.9.zip) · [0.1.8 单文件版](https://github.com/Slothla/operit-character-builder/archive/refs/tags/v0.1.8.zip) · [0.1.7 单文件版](https://github.com/Slothla/operit-character-builder/archive/refs/tags/v0.1.7.zip) · [0.1.6 单文件版](https://github.com/Slothla/operit-character-builder/archive/refs/tags/v0.1.6.zip) · [0.1.5 多文件版](https://github.com/Slothla/operit-character-builder/archive/refs/tags/v0.1.5.zip)。按上面的同名更新步骤导入旧版即可。0.1.5 会要求模型读取附带的参考资料。

## 先试两张样卡

两张卡用的是同一个人。陪伴版没有固定开场，RP 版多了一个只属于这局的故事。

岑遥替人修复老录音。她有个习惯，找人帮忙听一段录音时，绝不先告诉对方自己听见了什么。她怕别人听了她的猜法，也跟着听岔。

| 角色卡 | 你们从哪里开始 |
| --- | --- |
| [岑遥 · 陪伴](examples/CenYao-companion.json) | 你们是老朋友。问她今晚忙不忙，她可能会反问，“搬家还是吃夜宵？搬家我就忙。” |
| [岑遥 · RP](examples/CenYao-rp.json) | 渡口停航十二年了。刚才的广播说，明早六点二十，头班船照常开。岑遥正要按回放，又停住了。 |

点开样卡，用 GitHub 的 **Download raw file** 保存 JSON，在 Operit 原生角色库中按酒馆卡导入。只想试角色的话，不用安装制卡 Skill。

## 不装插件也能记数

> 做张 RP 卡，照相馆今天拆招牌，最后一卷胶卷只剩三张。拍糊了也要扣，聊到拍照不用扣。直接给我能导入的卡。

可以直接试[唐梨 · 最后一卷](examples/TangLi-rp.json)。把同一份酒馆 V2 JSON 导入 Operit 一代或 SlothTale 的 RP 角色库，不用绑定 07。开场末尾有个 **◇**，点开就能看到还剩几张底片。先说“我举起相机试了试角度”，再说“我对着招牌按了一次快门”。预期先保持三张，再剩两张。回头提起刚才那张照片，不应再扣一次。

需要连续记住数量、日期或阶段时，OCB 默认让角色在回复末尾附一份[原生折叠记录](references/tracker.md)。陪伴和用不着计数的 RP 不加。重型卡如果希望另行判断、限制跳级或按版本回滚，再考虑[外部 07](#想把一部分判断交给插件时)。

**折叠只管显示。** 数字由扮演模型维护，可能漏写、算错，也会占用上下文。复制、导出、查看源码或其他聊天样式可能显示原文。SlothTale 里请使用正常渲染模式。重生成后核对当前分支，不要给同一项再开一份外部计数。

**带 ◇ 记录的卡请关掉 Waifu 模式再玩。** Operit 的 Waifu 模式会把回复拆成多个气泡，并丢掉折叠块，角色下一轮就读不到上一份记录。Waifu 默认关闭。这一条按 Operit 源码整理，还没有真机验证。

## 还可以怎么用

**换个故事，保留原来的人。**

> 把刚才那个发小另存成一张 RP 卡。明天就要退租了，我们在清仓库时发现一把今天刚配的钥匙。她先发现，别替我写反应。原来的陪伴卡留着。

**只改写得不对劲的地方。**

> 这张卡聊几轮就开始给我列建议。帮我看看是哪句设定让她变成这样的。先给修改建议，别动原卡。

**把做好的卡带走。**

> 导出一份能导入 Operit 的酒馆 V2 JSON，文字和语音分别设置。先别存进角色库。

每次默认只做一张。陪伴卡可以没有固定剧情和开场，RP 卡把人物、这局的处境和开场分开写。另存的两张卡各自修改，互不同步。

## 分阶段的 RP 怎么控制节奏

角色慢热、有秘密，或者背包里有几件道具，都可以照常写。只有某个变化需要分几次发生，才考虑怎么把它们分开。先想一个问题，**这个人今天愿意做什么，却还缺哪段经历才能做出另一个决定？**

> 她第一次跟你搭班就很欣赏你，但别让她第一天就把整家店交给你。她可以主动提出合作，不用插件。

她今天就敢把柜台交给你，去隔壁吃碗热面。可要让她放心出门一周，她最想知道的是，熟客拿着一件穿坏了的衣服回来，坚持说买到时就这样，你会怎么处理。她自己也常在怕得罪老顾客和不想让店员受委屈之间犯难。

写到这里已经能演。她不必专程找人来退货考你，别的经历也可能让她看清你怎么处理两难的事。哪怕你只来替一天班，你们也有一整天的生意要做。

### 想把一部分判断交给插件时

> 给我一张电台主持人的酒馆 V2 卡。新人先交试音，再独立录完一期外景。之后她可以自己选搭档。用 Simple RP Tracker 0.6 按阶段给她眼下能演的内容，主聊不看进度，做好防跳级。给我卡、07 和节奏设置。

| 文件 | 用法 |
| --- | --- |
| [林芮 · 末班电台](examples/LinRui-rp.json) | 在 Operit 角色库按酒馆卡导入，开单人文字聊天。只想玩修鞋铺的故事，到这里就行 |
| [电台 07 · 阶段版](examples/07_Radio-stage.json) | 安装 [Simple RP Tracker 0.6 测试版](https://github.com/Slothla/operit-simple-RP-tracker/blob/63addd77b10942cbbfb4939d2dca6d98a746a9da/README.md) 后，长按 AI 消息，在「本局 07」导入并绑定这一份 |
| [阶段版节奏设置](examples/Radio-stage-pacing.json) | 在「管理 07 → 本局节奏 · 防爆冲 → 编辑节奏 JSON」粘贴这一份，预览保存。主聊省略「台里近况」，自动结算时一次最多前进一项 |

**试试每次都问她同一句话**　“今晚我能帮上什么忙？”开局林芮可能让你戴上耳机听听。台里收到试音后，她可能会把备用话筒借给你。等你独立录完外景，她才有权自己挑搭档。你们能不能谈得拢，还要看她怎么想。想核对她这一轮实际读到了什么，点「查看当前文案」。

**手动玩**　自己改「台里近况」，再到「管理 07 → 设置随聊天发送」。插件在本地挑出命中的段落，不为选文另发请求。手动修改可以跳级。

**自动玩**　保存节奏设置后在「管理 07 → 开启自动结算」选摘要或聊天模型。自动默认关闭，这份示例通常每轮多一次模型请求，可能计费。建议用新局试。旧局要先导出进度，关闭自动会保留当前值并清除版本存档。

**沿用普通 07**　同一张角色卡也能配[原版电台 07](examples/07_Radio.json)，Tracker 0.5 及以上可选[原版节奏设置](examples/Radio-pacing.json)。两套选一套，别把配置贴进聊天。需要在其他客户端使用时，先确认是否支持 `slothStage`，只认普通字段就用原版。

**导入前查一次剧透**　挑一个后面才出现的人名或事件，在角色卡里搜一遍，再点「查看当前文案」核对开局。比如“她暂时不提私人放映”已经把放映的事说出来了。可以改成“她正对着灯检查胶片，问你看没看见边上那道划痕”。完整 07 里后面的段落可以保留这件事。

插件能挡下从开局直接跳到选搭档的字段更新。判断这次试音是不是旧事重提、写出符合当下处境的回应，仍可能出错。已经聊过的内容也不会自动消失。[查看制卡和判定示例](references/tracker.md)

## 保存和记忆

- **保存到原生角色库**　当前对话提供角色编辑工具时，可以明确要求保存。在 Operit 一代可检查 `operit_editor` 是否可用。没有编辑工具时，可以生成带 Operit 扩展的酒馆 V2 JSON，也可以按字段复制。导入后聊天无需继续加载 Skill。
- **记忆范围**　简介里的“建议跨对话”和“建议仅本局”是用途提示。Skill 不会修改全局设置。希望每局互不影响时，还要在应用里确认跨对话记忆的读取和写入都已关闭或隔离。另存一张卡也不能保证这一点。
- **旧卡转换**　世界书、备用开场和其他平台的专用设定可能无法原样保留。请留好原卡。卡内的秘密可以控制什么时候在剧情中揭晓，拿到 JSON 的人仍然能读到原文。

<details>
<summary>手动生成 JSON 与运行测试</summary>

这一节供开发者使用。请先克隆源码仓库，安装 ZIP 不含脚本。有 Python 3 时，可按[工作稿模板和字段说明](references/operit.md)准备 `draft.json`，在仓库根目录运行以下命令。脚本只在本地转换文件，不调用模型、不联网，也不覆盖已有文件。

```sh
python3 scripts/build_card.py draft.json card.json
```

默认生成酒馆 V2 文件。`--format v1` 和 `--format v2` 分别生成两代角色创建接口的参数，仅供开发使用。

克隆仓库后，可用 Python 标准库运行测试。

```sh
python3 -m unittest discover -s tests
```

可选联调需要 Node.js 和一份可信的 [Tracker 0.6 源码](https://github.com/Slothla/operit-simple-RP-tracker/tree/63addd77b10942cbbfb4939d2dca6d98a746a9da)。下例直接运行该目录中的插件代码，模拟结算模型提交改值，核对阶段选文、省略和跳级拦截。

```sh
node tests/check_tracker.cjs ../simple-RP-tracker
```

目前已做字段转换和导入代码测试，两代客户端的真机体验还需要实测。反馈时请注明 Operit 版本和复现步骤，记得删去私人对话、密钥和未公开的人设。

</details>

## 相关项目与许可

制卡方法改编自 sloth03 的 [Stable Character Builder（SCB）](https://github.com/Slothla/stable-character-builder)。想在浏览器里玩角色扮演或长期陪伴，也可以试试 [树懒物语 SlothTale](https://github.com/Slothla/slothtale)。

本项目采用 [CC BY 4.0](LICENSE)，改编与分发时请保留署名并注明修改。
