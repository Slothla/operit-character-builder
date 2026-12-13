# Operit Character Builder · 角色卡创作

在 [Operit](https://github.com/AAswordman/Operit) 里，用一句灵感做一张能随时聊天的陪伴卡，或者给同一个人换个故事，写一张剧情 RP 卡。

[下载 v0.1.9 安装包](https://github.com/Slothla/operit-character-builder/archive/refs/tags/v0.1.9.zip) · [安装和更新](#安装和更新) · [先试两张样卡](#先试两张样卡) · [反馈问题](https://github.com/Slothla/operit-character-builder/issues)

> **写卡前，请另建一个空白助手，不要直接用 Operit 默认人设。** 可以[下载空白制卡助手 JSON](https://raw.githubusercontent.com/Slothla/operit-character-builder/v0.1.9/examples/OCB-blank-assistant.json)，按酒馆卡导入角色库。选中它，新开文字聊天，再加载制卡 Skill。原来的默认角色可以保留。

**0.1.9 单文件版**　讨论、写卡、审卡和直接给酒馆 JSON 都在聊天里完成。安装包只放一个 `SKILL.md`，不用另读教程、建目录或配 Python。空白助手单独下载，参考资料和转换脚本留在源码仓库里。

> 帮我做个认识十年的发小。她嘴上很损，真碰到事又特别靠谱。别安排重逢，也不用写开场白，我想随时能找她说两句。

光是“嘴损又靠谱”，还不太好猜她下一句会说什么。比如你说“不用管我”，她会把晚饭挂在你家门把手上再走，还是回一句“行，有事喊我”，真的等你来找她？

**出卡前先对一遍。** 默认一次聊一个影响人物选择的问题。方向清楚后，Skill 会用三五句话讲清楚哪些是你定的、哪些是它建议补的，再问“按这版出卡吗？”这时可以点头、改一处，或者挑个细节继续聊。想跳过讨论，随时说“直接给我一版”或 `#生成`。

0.1.9 保留原来的问答和出卡确认流程。只有确实要分阶段的 RP 才会检查剧情会不会跑得太快。想看如何把判定交给外部 07，可以试试[林芮的电台故事](#分阶段的-rp-怎么控制节奏)。

## 安装和更新

**首次安装**　在 Operit 的 Skill 管理页选 GitHub 导入，复制下面的完整地址，保留末尾的版本号。

```text
https://github.com/Slothla/operit-character-builder/tree/v0.1.9
```

也可以用浏览器[下载 v0.1.9 ZIP](https://github.com/Slothla/operit-character-builder/archive/refs/tags/v0.1.9.zip)，在 Operit 里选 **ZIP 导入**，无需解压。下载链接只用于浏览器，别把它粘贴到 GitHub 导入框。

**从旧版更新**

1. 先下载上面的 ZIP 作为备用。如果自己改过 Skill，请先备份整个 Skill 目录。
2. Operit 一代遇到同名 Skill 会拒绝覆盖。在 Skill 管理页只移除旧的 `operit-character-builder`，再用上面的固定版本地址或本地 ZIP 导入。
3. 打开 Skill 详情，展开 `SKILL.md`，确认标题是“Operit 角色制卡 0.1.9”。新开对话，重新选择 `operit-character-builder`，试试上面的发小设定。预期先聊设定，等你确认再出卡。

Operit 1.12.2 的 [GitHub 导入](https://github.com/AAswordman/Operit/blob/v1.12.2/app/src/main/java/com/ai/assistance/operit/data/skill/SkillRepository.kt#L94-L106) 会按仓库和分支或标签[复用 ZIP](https://github.com/AAswordman/Operit/blob/v1.12.2/app/src/main/java/com/ai/assistance/operit/util/SkillRepoZipPoolManager.kt#L77-L84)。只填仓库首页，可能重新装到缓存的旧版。固定版本不会自动跟随新版，以后更新时请回来复制新的版本地址。

如果标题已正确但仍然跳过确认，请在[反馈问题](https://github.com/Slothla/operit-character-builder/issues)时附上 Operit 版本、模型名、导入方式和去掉私人信息的首轮对话。

### 手动新建空白助手

在角色库点新建，取一个独立的名字，例如「制卡桌」。Operit 一代的[新建窗口会预填两项](https://github.com/AAswordman/Operit/blob/v1.12.2/app/src/main/java/com/ai/assistance/operit/ui/features/settings/screens/ModelPromptsSettingsScreen.kt#L879-L891)。清空角色设定和文字聊天补充，开场、语音补充和高级自定义提示留空，不挂额外标签。保存后用它新开文字聊天。只改名字会留下原来的语气。

一代的[默认文字设定](https://github.com/AAswordman/Operit/blob/v1.12.2/app/src/main/java/com/ai/assistance/operit/data/preferences/CharacterCardBilingualData.kt#L24-L58)强调全能助手身份和解释限制。语音补充另有身份、拒绝条件和句长要求。[普通文字和语音按模式分别取用](https://github.com/AAswordman/Operit/blob/v1.12.2/app/src/main/java/com/ai/assistance/operit/data/preferences/CharacterCardManager.kt#L634-L664)。空白助手能减少这些口吻对文稿的影响。应用的系统模板、个人偏好、历史消息和模型本身的规则仍可能影响结果。

### 手机反复报读写失败怎么办

Operit 一代加载 Skill 时会附上[完整正文和文件目录](https://github.com/AAswordman/Operit/blob/v1.12.2/app/src/main/java/com/ai/assistance/operit/data/skill/SkillManager.kt#L198-L224)，还会提示模型优先使用脚本和终端。0.1.9 已把出卡要用的方法、字段和转换规则放在入口里，普通制卡无需授予管理员权限。Skill 是文字指引，无法禁用宿主工具。

如果模型还反复读写文件，先中止工具调用，检查版本后新开聊天。可以直接说“只用当前对话写，不调工具，按刚才确定的设定给我六项文字”。需要可导入的卡时，可以说“只在回复里给酒馆 V2 JSON，不操作文件或角色库”。没有附件功能时，把完整 JSON 另存成 UTF-8 的 .json 文件即可。

如果确实要读取自己选的素材，先展开失败结果看完整文字。若出现 `Failed to read file: Current ROOT unavailable`，一代的[文件读取工具](https://github.com/AAswordman/Operit/blob/v1.12.2/app/src/main/java/com/ai/assistance/operit/core/tools/defaultTool/debugger/DebuggerFileSystemTools.kt#L595-L605)转述的是[当前执行方式不可用或未获授权](https://github.com/AAswordman/Operit/blob/v1.12.2/app/src/main/java/com/ai/assistance/operit/core/tools/system/AndroidShellExecutor.kt#L59-L107)。换写同一目录的路径通常没用。普通制卡直接粘贴素材即可，没必要开启 ROOT、安装额外工具或修改系统权限。只看到截断的报错时，仍需先核对完整文字。

**回退**　[0.1.8 单文件版](https://github.com/Slothla/operit-character-builder/archive/refs/tags/v0.1.8.zip) · [0.1.7 单文件版](https://github.com/Slothla/operit-character-builder/archive/refs/tags/v0.1.7.zip) · [0.1.6 单文件版](https://github.com/Slothla/operit-character-builder/archive/refs/tags/v0.1.6.zip) · [0.1.5 多文件版](https://github.com/Slothla/operit-character-builder/archive/refs/tags/v0.1.5.zip)。按上面的同名更新步骤导入旧版即可。0.1.5 会要求模型读取附带的参考资料。

## 先试两张样卡

两张卡用的是同一个人。陪伴版没有固定开场，RP 版多了一个只属于这局的故事。

岑遥替人修复老录音。她有个习惯，找人帮忙听一段录音时，绝不先告诉对方自己听见了什么。她怕别人听了她的猜法，也跟着听岔。

| 角色卡 | 你们从哪里开始 |
| --- | --- |
| [岑遥 · 陪伴](examples/CenYao-companion.json) | 你们是老朋友。问她今晚忙不忙，她可能会反问，“搬家还是吃夜宵？搬家我就忙。” |
| [岑遥 · RP](examples/CenYao-rp.json) | 渡口停航十二年了。刚才的广播说，明早六点二十，头班船照常开。岑遥正要按回放，又停住了。 |

点开样卡，用 GitHub 的 **Download raw file** 保存 JSON，在 Operit 原生角色库中按酒馆卡导入。只想试角色的话，不用安装制卡 Skill。

## 还可以怎么用

**换个故事，保留原来的人。**

> 把刚才那个发小另存成一张 RP 卡。明天就要退租了，我们在清仓库时发现一把今天刚配的钥匙。她先发现，别替我写反应。原来的陪伴卡留着。

**只改写得不对劲的地方。**

> 这张卡聊几轮就开始给我列建议。帮我看看是哪句设定让她变成这样的。先给修改建议，别动原卡。

**把做好的卡带走。**

> 导出一份能导入 Operit 的酒馆 V2 JSON，文字和语音分别设置。先别存进角色库。

每次默认只做一张。陪伴卡可以没有固定剧情和开场，RP 卡把人物、这局的处境和开场分开写。另存的两张卡各自修改，互不同步。

## 分阶段的 RP 怎么控制节奏

角色慢热、有秘密，或者背包里有几件道具，都可以照常写。只有某个变化需要几次独立经历才说得通，才需要考虑怎么把它们分开。角色可以主动，玩家也可以错过机会。

> 她愿意带新人跑现场，也会主动邀请合适的人长期搭档。第一次合作再顺利，也得看看对方另一次独立工作的表现。给我酒馆 V2 卡和单独的外部 07。

不用插件也能把条件写进故事。若把一切交给同一个模型，它有时会反复提醒你还差什么，甚至主动替你补齐。把内部记录折起来，模型仍能看见它。

**试试分开判定。** [林芮 · 末班电台](examples/LinRui-rp.json)从修鞋铺关门前的几分钟演起。[配套 07](examples/07_Radio.json)另管电台的安排。你只来取鞋，她就继续等顾客走完。你交了试音，台里收到了。后来你又独立录完一期外景，她才有权决定找谁搭档。她可以先听听成片，也可以当场邀请你。

1. 另装 [Simple RP Tracker 0.4 测试版](https://github.com/Slothla/operit-simple-RP-tracker)。把林芮按酒馆卡导入，另开单人文字聊天。把 07 存成单独的 JSON 文件，别把判定规则粘进角色设定或扮演对话。
2. 长按一条 AI 消息，选「查看本轮状态 · 07 → 本局 07 → 导入 07」，选文件，预览后点「绑定到本局 RP」。
3. **手动玩**可以自己改「台里近况」，再到「管理 07 → 设置随聊天发送」。**自动玩**可在「管理 07 → 开启自动结算」选摘要模型或聊天模型。自动默认关闭。这份示例只按玩家消息判定，普通一轮通常多一次模型请求，可能计费。
4. 试试先答应“回头我录一段给你”，再实际交试音。前一句应保持原样，交了才更新。把同一次试音再讲一遍，也不应算作独立外景。

这两种发送方式都会让主聊看到**所有字段的名称和当前值，包含隐藏项**。示例只传「台里近况」，判据和其他选项留给结算。自动结算单独发请求，可能用的仍是同一个模型，也会误判。特别在意某一步时可以手动把关。[查看判定与显示的区别](references/tracker.md)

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

目前已做字段转换和导入代码测试，两代客户端的真机体验还需要实测。反馈时请注明 Operit 版本和复现步骤，记得删去私人对话、密钥和未公开的人设。

</details>

## 相关项目与许可

制卡方法改编自 sloth03 的 [Stable Character Builder（SCB）](https://github.com/Slothla/stable-character-builder)。想在浏览器里玩角色扮演或长期陪伴，也可以试试 [树懒物语 SlothTale](https://github.com/Slothla/slothtale)。

本项目采用 [CC BY 4.0](LICENSE)，改编与分发时请保留署名并注明修改。
