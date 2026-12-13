// Run from the OCB checkout with a trusted Simple RP Tracker 0.6 source tree.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const src = process.argv[2];
if (!src) throw new Error("Usage: node tests/check_tracker.cjs <tracker-source>");
const read = file => fs.readFileSync(file, "utf8");
const lib = ["engine", "files", "stage", "manager", "pace", "round", "trail", "flow"]
  .map(name => read(path.join(src, "lib", name + ".js"))).join("\n");
const { manager, pace, round } = Function(lib +
  "\nreturn {manager: RP07, pace: Pace07, round: Round07}")();
const local = file => read(path.join(__dirname, "..", file));
const sample = file => local("examples/" + file + ".json");

async function check(raw, policy) {
  const doc = manager.read({text: raw});
  const def = manager.def(doc);
  const row = manager.plan(doc);
  row.pace = pace.parse(policy, def, row.values);
  const [{key, options}] = def.fields;
  const entries = def.slothStage.entries;
  function verify(index) {
    const view = manager.projection(row, "RP");
    assert.deepEqual(view.labels, []);
    assert.deepEqual(view.selected.map(entry => entry.id), [entries[index].id]);
    for (const [i, entry] of entries.entries()) {
      assert.equal(view.text.includes(entry.text), i === index);
    }
  }

  async function propose(index, blocked) {
    const turn = pace.begin(row.pace, row.values);
    const result = await round.run(def, row.values, "user", {user: "测试"},
      {mode: "SUMMARY"}, async query => {
        const payload = JSON.stringify(query.turns);
        assert(!payload.includes("slothStage"));
        for (const entry of entries) assert(!payload.includes(entry.text));
        return {finishReason: "stop", text: JSON.stringify({[key]: options[index]})};
      }, turn);
    assert.equal(result.stopped.length, blocked ? 1 : 0);
    row.values = result.values;
  }

  verify(0);
  if (options.length > 2) {
    await propose(2, true);
    verify(0);
  }
  for (let i = 1; i < options.length; i++) {
    await propose(i, false);
    verify(i);
  }
  await propose(0, true);
  verify(options.length - 1);
}

async function main() {
  await check(sample("07_Radio-stage"), sample("Radio-stage-pacing"));
  const skill = local("SKILL.md");
  const template = skill.split("\n").find(line => line.includes('"ourdreamTracker":1')
    && line.includes('"slothStage"')).split("`")[1];
  await check(template, '{"rules":[{"key":"record"}],"omit":["record"]}');
  console.log("Stage template and radio demo passed.");
}
main().catch(error => { console.error(error); process.exitCode = 1; });
