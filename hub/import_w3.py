"""把 W3 卷每个官方题型的第一道题抽入题库，并重导 Anki。"""

import json
import os
import subprocess

HUB = os.path.dirname(os.path.abspath(__file__))
WORKSPACE = os.path.dirname(HUB)
CLI = os.path.expanduser("~/.workbuddy/skills/deeptutor-learning/scripts/study_workspace.py")

with open(os.path.join(HUB, "papers.json"), encoding="utf-8") as f:
    paper = next(p for p in json.load(f) if p["id"] == "W3")

GRAMMAR = "核心语法与句法"
VOCAB = "高频词汇与同义替换"

picks = []
seen = set()

for part in paper["listening"]["parts"]:
    for q in part["questions"]:
        key = ("listening", q["type"])
        if key in seen:
            continue
        seen.add(key)
        topic = VOCAB if q["type"] in ("Form completion", "Note completion", "Short answer", "Labelling a diagram") else GRAMMAR
        picks.append(("listening", "L", q, topic))

for passage in paper["reading"]["passages"]:
    for q in passage["questions"]:
        key = ("reading", q["type"])
        if key in seen:
            continue
        seen.add(key)
        topic = VOCAB if q["type"] in ("Summary completion", "Sentence completion", "Short answer") else GRAMMAR
        picks.append(("reading", "R", q, topic))

for t in paper["writing"]["tasks"]:
    picks.append(("writing", "W", t, VOCAB if "Task 1" in t["task"] else GRAMMAR,
                  t["task"].replace(" · ", " ")))

for sec in paper["speaking"]["sections"]:
    q = sec["questions"][0]
    picks.append(("speaking", "S", q, GRAMMAR if q["type"] == "Abstract discussion" else VOCAB,
                  sec["part"].replace(" ", "") + " " + q["type"]))

with open(os.path.join(WORKSPACE, "question-bank.jsonl"), encoding="utf-8") as f:
    existing_sources = {json.loads(line).get("source") for line in f if line.strip()}

for item in picks:
    section, code, q, topic = item[:4]
    label = item[4] if len(item) > 4 else q["type"]
    if section in ("writing", "speaking"):
        source = "S14 W3 %s %s" % (code, label)
        if source in existing_sources:
            print("skip", source)
            continue
        stem = q["q"]
        ex = q.get("ex", "") or ""
        why = "；".join(q.get("why", []))
        answer_text = "参考答案与点评：\n" + q.get("model", "") + ("\n结构点评：" + ex if ex else "") + ("\n详解：" + why if why else "")
        qtype_name = "writing" if section == "writing" else "speaking"
    else:
        qtype_name = q["type"]
        source = "S14 W3 %s%d %s" % (code, q["n"], qtype_name)
        if source in existing_sources:
            print("skip", source)
            continue
        stem = q["q"]
        if q.get("options"):
            stem += "\n" + "\n".join(q["options"])
        mistake = q.get("mistake", "")
        answer_text = "答案：%s\n详解：%s\n易错点：%s" % (q["a"], q["ex"], mistake)

    cmd = [
        "python3", CLI, "add-question", WORKSPACE,
        "--q", stem, "--a", answer_text, "--topic", topic,
        "--source", source, "--format", "json",
    ]
    if q.get("options") and q["a"] in ("A", "B", "C", "D"):
        cmd += ["--type", "mcq", "--choices", " | ".join(q["options"])]
        qtype_name += " (mcq)"
    out = subprocess.check_output(cmd, text=True)
    added = json.loads(out)
    print(added["id"], source, topic, qtype_name)

subprocess.check_call(["python3", CLI, "export-anki", WORKSPACE,
                       "--out", os.path.join(WORKSPACE, "notes", "anki-diagnostic.txt")])
print("imported", len(picks), "questions; anki exported")
