"""Check the documented templates, converter and example cards without network access."""
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.build_card import build, unique


class CardTests(unittest.TestCase):
    def test_blank_writing_assistant(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("空白助手", skill.split("---")[1])
        self.assertIn("清空预填", skill)
        path = ROOT / "examples/OCB-blank-assistant.json"
        card = json.loads(path.read_bytes(), object_pairs_hook=unique)
        data = card["data"]
        extension = data["extensions"]["operit"]
        self.assertEqual(extension["schema"], "operit_character_card_v1")
        payload = extension["character_card"]
        self.assertTrue(payload["name"].strip())
        self.assertEqual(data["name"], payload["name"])
        for key in ["characterSetting", "otherContent", "otherContentChat", "otherContentVoice",
                    "openingStatement", "advancedCustomPrompt", "attachedTags", "attachedTagIds"]:
            self.assertFalse(payload[key])
        for key in ["description", "personality", "scenario", "system_prompt", "first_mes",
                    "mes_example", "post_history_instructions", "character_book", "tags"]:
            self.assertFalse(data[key])

    def test_mobile_skill_is_self_contained(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        for needle in ["references/", "scripts/", "read_file", "create_file", "super_admin", "/sdcard/"]:
            self.assertNotIn(needle, skill)
        for needle in ["单文件制卡", "按这版出卡吗", "不提权", "内在体验", "主动争取", "亲密场景", "当前路线", "slothstate"]:
            self.assertIn(needle, skill)

    def test_inline_tavern_card_matches_converter(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        template, = re.findall(r"```json\n(.+?)\n```", skill, re.S)
        actual = json.loads(template, object_pairs_hook=unique)
        draft = dict(mode="story", name="〈名字〉", intro="〈简介〉", stable="〈人物〉",
                     common="〈共同规则〉", route="〈路线〉", greeting="〈开场〉",
                     chat="〈文字〉", voice="〈语音〉")
        self.assertEqual(actual, build(draft))

    def setUp(self):
        self.draft = dict(mode="companion", name="测试卡", stable="人物", common="规则",
                          intro="简介", route=None, chat="聊天", voice="语音")

    def test_documented_templates(self):
        text = (ROOT / "references/operit.md").read_text(encoding="utf-8")
        draft, card = [json.loads(s, object_pairs_hook=unique)
                       for s in re.findall(r"```json\n(.+?)\n```", text, re.S)]
        self.assertEqual(build(draft), card)

    def test_companion_and_api_fields(self):
        card = build(self.draft)["data"]
        self.assertEqual(card["scenario"], "")
        self.assertEqual(card["first_mes"], "")
        ext = card["extensions"]["operit"]["character_card"]
        self.assertNotIn("[当前路线]", ext["characterSetting"])
        self.assertEqual(ext["description"], "【陪伴｜建议跨对话】简介")
        self.assertEqual(ext["otherContentChat"], "聊天")
        self.assertEqual(ext["otherContentVoice"], "语音")
        v1 = build(self.draft, "v1")
        v2 = build(self.draft, "v2")["values"]
        self.assertEqual(v1["character_setting"], v2["characterSetting"])
        self.assertEqual(v1["opening_statement"], "")
        self.assertEqual(v1["other_content_voice"], "语音")
        self.assertEqual(len(v1), 6)
        self.assertEqual(v2, {k: ext[k] for k in (
            "name", "description", "characterSetting", "openingStatement",
            "otherContentChat", "otherContentVoice")})

    def test_story_and_explicit_empty_greeting(self):
        story = dict(self.draft, mode="story", route="起点", greeting="开场")
        data = build(story)["data"]
        ext = data["extensions"]["operit"]["character_card"]
        self.assertEqual(data["scenario"], "起点")
        self.assertTrue(ext["characterSetting"].endswith("[当前路线]\n起点"))
        self.assertEqual(data["first_mes"], ext["openingStatement"])
        self.assertEqual(data["first_mes"], "开场")
        self.assertEqual(build(dict(story, greeting=""))["data"]["first_mes"], "")

    def test_separate_07_template_and_radio(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        template, = [raw for raw in re.findall(r'`(\{"ourdreamTracker":1,.+?\})`', skill)
                     if "slothStage" not in json.loads(raw)]
        demo = (ROOT / "examples/07_Radio.json").read_text(encoding="utf-8")
        card = (ROOT / "examples/LinRui-rp.json").read_text(encoding="utf-8")
        for raw in (template, demo):
            tracker = json.loads(raw, object_pairs_hook=unique)
            self.assertEqual(tracker["ourdreamTracker"], 1)
            self.assertIs(tracker["userEditable"], True)
            field, = tracker["fields"]
            self.assertEqual(field["type"], "enum")
            self.assertEqual(field["initial"], field["options"][0])
            self.assertEqual(field["evidence"], "user")
            self.assertTrue(field["visible"])
            self.assertTrue(field["guidance"])
        self.assertEqual(len(field["options"]), 3)
        self.assertIn(field["label"], card)
        for text in [tracker["instructions"], field["guidance"], *field["options"][1:],
                     "试音", "搭档", "外景", "ourdreamTracker", "slothstate"]:
            self.assertNotIn(text, card)

    def test_pacing_examples_match_07_and_stay_separate(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        snippets = [json.loads(raw, object_pairs_hook=unique)
                    for raw in re.findall(r'`(\{".*?\})`', skill)]
        template, = [x for x in snippets if "ourdreamTracker" in x and "slothStage" not in x]
        record, = template["fields"]
        points, = [x for x in snippets if x.get("key") == "points"]
        self.assertEqual(points["type"], "counter")
        self.assertEqual(points["initial"], 0)
        self.assertNotIn("rules", template)
        simple, gated, reminder = [x for x in snippets if "rules" in x]
        self.assertEqual(reminder, {"rules": [{"key": "实际字段名"}]})
        self.assertEqual(simple, {"rules": [{"key": record["key"]}]})
        gain, gate = gated["rules"]
        self.assertEqual(gain, {"key": points["key"], "maxGain": 1})
        self.assertEqual(gate["key"], record["key"])
        need, = gate["needs"]
        self.assertEqual(need["key"], points["key"])
        self.assertIn(need["at"], record["options"][1:])
        self.assertEqual(gated["omit"], [points["key"]])
        self.assertNotIn(record["key"], gated["omit"])

        examples = ROOT / "examples"
        original = json.loads((examples / "07_Radio.json").read_bytes(), object_pairs_hook=unique)
        pace = json.loads((examples / "Radio-pacing.json").read_bytes(), object_pairs_hook=unique)
        field, = original["fields"]
        self.assertEqual(pace, {"rules": [{"key": field["key"]}]})
        self.assertNotIn("rules", original)
        self.assertNotIn("omit", original)
        self.assertEqual(len(set(field["options"])), len(field["options"]))
        card = (examples / "LinRui-rp.json").read_text(encoding="utf-8")
        for needle in ["maxGain", "needs", "Tracker", "recording", "防爆冲", "节奏设置"]:
            self.assertNotIn(needle, card)

    def test_stage_templates_select_only_current_text(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        snippets = [json.loads(raw, object_pairs_hook=unique)
                    for raw in re.findall(r'`(\{".*?\})`', skill)]
        template, = [s for s in snippets if "ourdreamTracker" in s and "slothStage" not in s]
        staged, = [s for s in snippets if "slothStage" in s]
        self.assertEqual({k: v for k, v in staged.items() if k != "slothStage"}, template)
        examples = ROOT / "examples"

        def load(name):
            return json.loads((examples / name).read_bytes(), object_pairs_hook=unique)

        original = load("07_Radio.json")
        demo = load("07_Radio-stage.json")
        self.assertEqual({k: v for k, v in demo.items() if k != "slothStage"}, original)
        policy = load("Radio-stage-pacing.json")
        key = demo["fields"][0]["key"]
        self.assertEqual(policy, {"rules": [{"key": key}], "omit": [key]})
        card = (examples / "LinRui-rp.json").read_text(encoding="utf-8")
        for doc in (staged, demo):
            field, = doc["fields"]
            lib = doc["slothStage"]
            self.assertEqual(set(lib), {"version", "entries"})
            self.assertEqual(lib["version"], 1)
            entries = lib["entries"]
            self.assertEqual(len({entry["id"] for entry in entries}), len(entries))
            self.assertEqual(len(entries), len(field["options"]))
            for entry in entries:
                self.assertEqual(set(entry), {"id", "when", "text"})
                self.assertTrue(entry["id"].strip() and entry["text"].strip())
                self.assertNotIn(entry["text"], card)
            for value in field["options"]:
                condition = [{"key": field["key"], "eq": value}]
                self.assertEqual(sum(e["when"] == condition for e in entries), 1)
        self.assertNotIn("slothStage", card)

    def test_native_counter_is_v2_without_plugin(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        block, = re.findall(r"^<details>\n<summary>◇</summary>\n[^<>]+\n</details>$",
                            skill, re.M)
        card = json.loads((ROOT / "examples/TangLi-rp.json").read_bytes(),
                          object_pairs_hook=unique)
        data = card["data"]
        self.assertEqual(card["spec"], "chara_card_v2")
        self.assertEqual(set(data["extensions"]), {"operit"})
        payload = data["extensions"]["operit"]["character_card"]
        self.assertEqual(data["first_mes"], payload["openingStatement"])
        self.assertTrue(data["system_prompt"].endswith(payload["otherContentChat"]))
        self.assertEqual(payload["otherContentChat"], payload["otherContent"])
        for text in [data["first_mes"], data["system_prompt"], payload["otherContentChat"]]:
            self.assertTrue(text.endswith("\n\n" + block))
            self.assertEqual(text.count("<details"), 1)
            self.assertEqual(text.count("</details>"), 1)
            for forbidden in ("slothstate", "<!--", "```", "ourdreamTracker"):
                self.assertNotIn(forbidden, text)
        for key in ["name", "description", "otherContentVoice", "characterSetting"]:
            self.assertNotIn("<details", payload[key])

    def test_untracked_and_external_examples_do_not_count_twice(self):
        for name in ["CenYao-rp", "CenYao-companion", "LinRui-rp", "OCB-blank-assistant"]:
            raw = (ROOT / "examples" / (name + ".json")).read_text(encoding="utf-8")
            self.assertNotIn("<details", raw)
            self.assertNotIn("slothstate", raw)

    def test_invalid_input(self):
        for changes in (dict(mode="unknown"), dict(mode="story", route="起点"),
                        dict(route="旧剧情"), dict(voice=[]), dict(stable="  "),
                        dict(common="[当前路线]"), dict(marks="私注"),
                        dict(memoryProfileId="example"), dict(intro="【RP】错误标识")):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                build(dict(self.draft, **changes))
        with self.assertRaises(ValueError):
            json.loads('{"mode":"story","mode":"companion"}', object_pairs_hook=unique)

    def test_examples_share_a_person_but_not_a_story(self):
        def example(suffix):
            path = ROOT / "examples" / f"CenYao-{suffix}.json"
            return json.loads(path.read_bytes(), object_pairs_hook=unique)["data"]

        story, companion = example("rp"), example("companion")
        self.assertEqual(story["description"], companion["description"])
        self.assertIn("认识多年的朋友", companion["system_prompt"])
        self.assertNotIn("认识多年的朋友", json.dumps(story, ensure_ascii=False))
        self.assertNotIn("渡口", json.dumps(companion, ensure_ascii=False))

        # The public teaser is not part of Operit's role prompt. The model
        # needs the closure to understand why the broadcast is surprising.
        native = story["extensions"]["operit"]["character_card"]
        for text in (native["description"], story["scenario"],
                     native["characterSetting"].split("[当前路线]\n", 1)[1]):
            self.assertIn("停航十二年", text)
        self.assertIn("头班船照常开", story["first_mes"])
        self.assertIn("头班船照常开", native["openingStatement"])

    def test_examples_round_trip(self):
        for mode, filename, marker in (
                ("story", "TangLi-rp.json", "【RP｜建议仅本局】"),
                ("story", "LinRui-rp.json", "【RP｜建议仅本局】"),
                ("story", "CenYao-rp.json", "【RP｜建议仅本局】"),
                ("companion", "CenYao-companion.json", "【陪伴｜建议跨对话】")):
            with self.subTest(filename=filename):
                path = ROOT / "examples" / filename
                card = json.loads(path.read_bytes(), object_pairs_hook=unique)
                data = card["data"]
                ext = data["extensions"]["operit"]["character_card"]
                self.assertTrue(ext["description"].startswith(marker))
                self.assertEqual(bool(data["scenario"]), mode == "story")
                self.assertEqual(bool(data["first_mes"]), mode == "story")
                chat = ext["otherContentChat"]
                common = data["system_prompt"]
                if chat:
                    self.assertTrue(common.endswith("\n\n" + chat))
                    common = common[:-len(chat) - 2]
                draft = dict(mode=mode, name=data["name"], stable=data["description"],
                             intro=ext["description"][len(marker):], common=common,
                             route=data["scenario"] or None, chat=chat,
                             voice=ext["otherContentVoice"], greeting=data["first_mes"])
                self.assertEqual(build(draft), card)

    def test_cli_wont_overwrite_input(self):
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", delete=False) as f:
            path = Path(f.name)
            json.dump(self.draft, f)
        self.addCleanup(path.unlink)
        original = path.read_bytes()
        result = subprocess.run([sys.executable, str(ROOT / "scripts/build_card.py"),
                                 str(path), str(path)], capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(path.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
