# 保存和导出角色卡

先看当前对话实际有哪些工具可用。Skill 提供写卡步骤，无法自行添加角色管理工具。作者只需要文案时，直接写卡即可。

## 字段对应

新卡先整理成一份工作稿。外部导入的 JSON 可能使用不同的字段名，先读懂内容再填表。除陪伴卡的 route 要填 null，其余值都用字符串。

| 工作稿 | 原生卡 | 一代编辑工具 |
|---|---|---|
| name | name | name |
| intro 加用途标识 | description | description |
| stable、common、可选 route | characterSetting | character_setting |
| chat | otherContentChat | other_content_chat |
| voice | otherContentVoice | other_content_voice |
| greeting | openingStatement | opening_statement |

`stable` 写人物，`common` 写通用扮演规则，`route` 写本局剧情。各段标题独立占一行，段间空一行。文字和语音可能只读各自的补充。长期规则要放在角色设定里。简介的用途标识是普通文字，不创建提示词标签。原生简介供人浏览，酒馆 data.description 放人物设定。

## 作者要求保存到角色库时

1. **只保存一次。** 作者说“给文件”“先预览”“试着解析”时都不写入角色库。新卡直接创建成功后不要再导入。查重时只比较名称和 ID，不展示无关卡的内容。同名不意味着可以覆盖。修改前确认目标 ID，同名难以区分时先让作者选。副本可在显示名末尾加“· RP”，正文沿用原名。
2. **Operit 一代。** 若工具列表有 `operit_editor`，按应用提供的方式加载，检查参数。需要时用 `list_character_cards` 或 `get_character_card`（参数 `character_card_id`）。用 `create_character_card` 提交表格右列六个顶层参数。局部修订用 `update_character_card`，例如 `{"character_card_id":"已有ID","opening_statement":"新开场"}`。`import_character_card_from_tavern_json` 的 `tavern_json` 接收完整 JSON 字符串，调用就会保存新卡。
3. **Operit 2。** 先确认能否调用内建角色卡插件的创建与更新接口。插件侧 `cc.characters.create({values})` 的 values 是表中间列六个字段，更新传 `{id,changes}`。这些接口未必对 Skill 开放。没有工具时交付下方酒馆文件，不要声称已保存。
4. **更新已有卡。** 只提交作者同意的字段。人物、共同规则和当前路线共用一个字符串，先读原文，只替换指定的部分，其余文字和顺序保持不变。分不清范围时先给出修改建议。写入前重读目标，若内容有变，按最新版本重新核对。不要用新建模板覆盖旧卡。作者明确要求清空某项才传空字符串。
5. **检查结果。** 用返回的 ID 重新读取，核对字段。报告卡名、ID、核实到的变更和记忆状态。无法重读时说明“工具提示保存成功，还没核对保存后的内容”。超时先查有没有保存成功，别重复提交。不要连带激活角色、改默认助手或新开聊天。

## 生成可导入的文件

脚本检查字段和格式，文字含义要另行检查。先审阅工作稿，尤其看简介、开场、文字、语音和酒馆内外层是否一致。不要照搬旧卡的 system_prompt、备用开场、示例或扩展。关系设定按主文件要求处理，原作者署名单独核对并保留。

可以运行 Python 3 和读写文件时，在 Skill 目录运行 `python3 scripts/build_card.py draft.json card.json`，替换为实际路径。脚本新建输出文件，不覆盖旧文件。`--format v1` 和 `--format v2` 只生成对应接口的**新建参数**，不能用来导入酒馆卡。

没有 Python 时也可以按下方模板填写。尖括号内是字段说明，交付前连同尖括号一起替换掉。以下采用陪伴卡的空开场，文字和语音没有特殊要求时填空字符串。

```json
{
  "mode": "companion",
  "name": "〈卡名〉",
  "intro": "〈简介正文〉",
  "stable": "〈人物设定〉",
  "common": "〈共同规则正文〉",
  "route": null,
  "chat": "",
  "voice": "",
  "greeting": ""
}
```

RP 用 `"mode":"story"`，另填非空 route 和 greeting，作者要求空开场时 greeting 传空字符串。导出文件按下方结构填写。两处姓名、开场与人物资料要同步。字符串换行用 `\n` 转义，输出 UTF-8 的纯 JSON。没有文件工具时可直接给 JSON 代码块。

```json
{
  "spec": "chara_card_v2",
  "spec_version": "2.0",
  "data": {
    "name": "〈卡名〉",
    "description": "〈人物设定〉",
    "personality": "",
    "scenario": "",
    "first_mes": "",
    "mes_example": "",
    "creator_notes": "",
    "avatar": "",
    "system_prompt": "〈共同规则正文〉",
    "post_history_instructions": "",
    "alternate_greetings": [],
    "tags": [],
    "creator": "",
    "character_version": "",
    "character_book": null,
    "extensions": {
      "operit": {
        "schema": "operit_character_card_v1",
        "character_card": {
          "name": "〈卡名〉",
          "description": "【陪伴｜建议跨对话】〈简介正文〉",
          "characterSetting": "[人物]\n〈人物设定〉\n\n[共同规则]\n〈共同规则正文〉",
          "openingStatement": "",
          "otherContent": "",
          "otherContentChat": "",
          "otherContentVoice": "",
          "attachedTagIds": [],
          "attachedTags": [],
          "advancedCustomPrompt": "",
          "marks": ""
        }
      }
    }
  }
}
```

- 酒馆外层的 scenario 填 route（陪伴填空字符串），first_mes 填 greeting，system_prompt 放 common 与 chat，非空段落间留一个空行。扩展里 otherContent 与 otherContentChat 都填 chat，otherContentVoice 填 voice，openingStatement 填 greeting。
- RP 还要把扩展简介的标识换成“【RP｜建议仅本局】”，在 characterSetting 末尾加 `\n\n[当前路线]\n本局内容`。导入前解析 JSON 对照内外两层，检查有没有漏填、残留占位符或串入别局的剧情。
- 改旧卡时，说明哪些世界书条目、备用开场或其他内容无法保留。保存原文件和原署名，按作者要求补齐公开署名。应用重新导出时可能改变酒馆字段的排列和内容，所以也要保留第一次交付的文件。

## 记忆与公开范围

- 一代的新卡可能跟随全局配置。二代同一角色的不同聊天仍可能共享记忆。复制角色只会增加一条独立的角色记录。未核实前，RP 可以说明“建议只记本局，还没确认其他对话能否读写这段记忆”。陪伴同理，不承诺已经记住往事。
- 新建 JSON 不写记忆 ID、全局配置、工具白名单、标签对象和本地路径。应用仍可能沿用默认设置。附加提示词和标签可能影响扮演。导入世界书时，原本禁用或有触发条件的条目也可能变成每次对话都会带上的提示。要逐条检查，尤其留意剧透。
- 拿到文件的人可以直接读到卡内的秘密。设定揭晓条件只能影响角色什么时候说出来。marks 可能进入 creator_notes，作者私注和调试资料另存。
