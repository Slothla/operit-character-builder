"""把一份角色卡工作稿转为酒馆 V2 文件，或生成 Operit 新建角色所需的参数。全程离线。"""
import argparse
import json
from pathlib import Path

LABEL = {"companion": "【陪伴｜建议跨对话】", "story": "【RP｜建议仅本局】"}
KEYS = {"mode", "name", "stable", "common", "route", "intro", "chat", "voice", "greeting"}
API = {"name": "name", "description": "description", "characterSetting": "character_setting",
       "otherContentChat": "other_content_chat", "otherContentVoice": "other_content_voice",
       "openingStatement": "opening_statement"}


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("这个字段写了两次，请只保留一份 " + key)
        result[key] = value
    return result


def build(draft, fmt="tavern"):
    if not isinstance(draft, dict):
        raise ValueError("每次只能转换一张卡。请提供一个 JSON 对象。")
    extra = set(draft) - KEYS
    if extra:
        raise ValueError("工作稿不支持以下字段，请单独保存 " + ", ".join(sorted(extra)))

    def field(key, required=False):
        value = draft.get(key, "")
        if not isinstance(value, str) or (required and not value.strip()):
            raise ValueError(key + (" 必须是非空文本" if required else " 必须是文本"))
        return value.strip()

    mode = field("mode", True)
    if mode not in LABEL:
        raise ValueError("陪伴卡的 mode 请填 companion，RP 卡请填 story")
    profile, rules = field("stable", True), field("common", True)
    name, intro = field("name", True), field("intro")
    chat, voice, greeting = field("chat"), field("voice"), field("greeting")
    if intro.startswith(LABEL[mode]):
        intro = intro[len(LABEL[mode]):].strip()
    if intro.startswith(("【RP", "【陪伴")):
        raise ValueError("请删掉旧的用途标识，intro 只填简介正文")
    scenario = ""
    if mode == "companion":
        if "route" not in draft or draft["route"] is not None:
            raise ValueError("请将原有剧情另存，陪伴卡的 route 要填 null")
    else:
        scenario = field("route", True)
        if "greeting" not in draft:
            raise ValueError("RP 卡要填 greeting。若作者想留空，请填空字符串。")
    if any("[当前路线]" in x for x in (profile, rules, chat, voice)):
        raise ValueError("请把 [当前路线] 这部分单独写进 route，人物设定和共同规则中不要重复。")
    setting = "[人物]\n" + profile + "\n\n[共同规则]\n" + rules
    if scenario:
        setting += "\n\n[当前路线]\n" + scenario
    values = dict(name=name, description=LABEL[mode] + intro, characterSetting=setting,
                  otherContentChat=chat, otherContentVoice=voice, openingStatement=greeting)
    if fmt == "v1":
        return {API[k]: v for k, v in values.items()}
    if fmt == "v2":
        return {"values": values}
    if fmt != "tavern":
        raise ValueError("未知格式 " + fmt)
    payload = dict(values, otherContent=chat, attachedTags=[], attachedTagIds=[],
                   advancedCustomPrompt="", marks="")
    data = dict(name=name, description=profile, personality="", scenario=scenario,
                first_mes=greeting, mes_example="", creator_notes="", avatar="",
                system_prompt="\n\n".join(x for x in (rules, chat) if x),
                post_history_instructions="", alternate_greetings=[], tags=[],
                creator="", character_version="", character_book=None,
                extensions={"operit": {"schema": "operit_character_card_v1",
                                       "character_card": payload}})
    return {"spec": "chara_card_v2", "spec_version": "2.0", "data": data}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("draft", type=Path, help="工作稿 JSON 文件的路径")
    parser.add_argument("output", type=Path, help="新文件的路径，不覆盖已有文件")
    parser.add_argument("--format", choices=("tavern", "v1", "v2"), default="tavern", help="默认导出酒馆卡。v1 和 v2 只生成对应版本的创建参数。")
    args = parser.parse_args()
    try:
        draft = json.loads(args.draft.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
        text = json.dumps(build(draft, args.format), ensure_ascii=False, indent=2) + "\n"
        with args.output.open("xb") as dest:
            dest.write(text.encode("utf-8"))
    except FileExistsError:
        parser.error(f"文件已存在，请换个文件名 {args.output}")
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
