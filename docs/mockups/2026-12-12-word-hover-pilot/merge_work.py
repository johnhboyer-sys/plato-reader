"""Join a whole dialogue's cuts into one cut, so one review page can show it.

  python3 -I merge_work.py euthyphro     # writes euth.json, morph-euth.json, out7-euth-claude-<model>.json
                                         # and, once every cut is judged, out7j-euth-claude-fable-5-2.json

Greek token ids are Stephanus citations, unique across cuts, so they stay as
they are. English word numbers and character offsets (ticks, turns) are
shifted by the words and characters of the cuts before. The cuts are joined
with a newline, which the page's word pattern never matches, so word counts
add up; the script checks that they do.
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).parent
WORKS = {"euthyphro": {"out": "euth", "title": "Plato, Euthyphro 2a1–16a3",
                       "cuts": ["eu2a", "eu3c", "eu4b", "eu5b", "eu6b", "eu7b", "eu8b", "eu9b", "eu10",
                                "eu10e", "eu11e", "eu12e", "eu13e", "eu14e"]}}
MODELS = ["fable-5-2", "opus-5-5", "sonnet-5-5"]
WORD = re.compile(r"[A-Za-z’'-]+")


def main(work):
    W = WORKS[work]
    m = {"greek": [], "lines": {}, "offs": {}, "english": "", "words": [], "ticks": [], "gturns": [], "eturns": [],
         "translator": None, "title": W["title"]}
    judged = all((HERE / f"out7j-{c}-claude-fable-5-2.json").exists() for c in W["cuts"])
    srcs = MODELS + (["j-fable-5-2"] if judged else [])
    morph, outs = {}, {k: {"units": [], "phrases": [], "free": []} for k in srcs}
    for c in W["cuts"]:
        d = json.loads((HERE / f"{c}.json").read_text())
        found = WORD.findall(d["english"])
        assert found == d["words"], (c, "page words differ from the cut's words", len(found), len(d["words"]))
        wo = len(m["words"])
        co = len(m["english"]) + (1 if m["english"] else 0)
        assert not set(d["lines"]) & set(m["lines"]), (c, "a Greek line in two cuts")
        m["greek"] += d["greek"]; m["lines"].update(d["lines"]); m["offs"].update(d["offs"])
        m["english"] = (m["english"] + "\n" if m["english"] else "") + d["english"]
        m["words"] += d["words"]
        m["ticks"] += [[t, o + co, real] for t, o, real in d["ticks"]]
        m["gturns"] += d["gturns"]
        m["eturns"] += [[o + co, lab] for o, lab in d["eturns"]]
        m["translator"] = m["translator"] or d["translator"]
        assert m["translator"] == d["translator"], c
        morph.update(json.loads((HERE / f"morph-{c}.json").read_text()))
        sh = lambda xs: [x + wo for x in xs]
        for k in srcs:
            r = json.loads((HERE / (f"out7j-{c}-claude-fable-5-2.json" if k.startswith("j-") else f"out7-{c}-claude-{k}.json")).read_text())
            for x in r.get("units") or []:
                outs[k]["units"].append({**x, "lit": sh(x.get("lit") or []), "loose": sh(x.get("loose") or []), "sup": sh(x.get("sup") or [])})
            for x in r.get("phrases") or []:
                outs[k]["phrases"].append({**x, "lit": sh(x.get("lit") or []), "loose": sh(x.get("loose") or []), "sup": sh(x.get("sup") or [])})
            for x in r.get("free") or []:
                outs[k]["free"].append({**x, "e": sh(x["e"])})
    assert WORD.findall(m["english"]) == m["words"], "joined words do not add up"
    seen = [g for g, _ in m["greek"]]
    assert len(seen) == len(set(seen)), "a Greek token in two cuts"
    o = W["out"]
    (HERE / f"{o}.json").write_text(json.dumps(m, ensure_ascii=False))
    (HERE / f"morph-{o}.json").write_text(json.dumps(morph, ensure_ascii=False))
    for k in srcs:
        (HERE / (f"out7j-{o}-claude-fable-5-2.json" if k.startswith("j-") else f"out7-{o}-claude-{k}.json")).write_text(json.dumps(outs[k], ensure_ascii=False, indent=1))
    print(o, {"tokens": len(m["greek"]), "words": len(m["words"]), "lines": len(m["lines"]),
              **{k: len(outs[k]["units"]) for k in srcs}})


if __name__ == "__main__":
    main(sys.argv[1])
