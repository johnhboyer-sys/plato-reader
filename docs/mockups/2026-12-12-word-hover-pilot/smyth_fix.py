"""Apply smyth-verdicts-<work>.json to the per-cut aligner files: put the right Smyth number in
place of a wrong one, or drop the citation where no section fits. Then rerun merge_work.py.

    python3 -I smyth_fix.py euthyphro
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from merge_work import WORKS  # noqa: E402


def main(work):
    W = WORKS[work]
    vs = json.loads((HERE / f"smyth-verdicts-{W['out']}.json").read_text())
    cut_of = {}
    for c in W["cuts"]:
        for g, _ in json.loads((HERE / f"{c}.json").read_text())["greek"]:
            cut_of[g] = c
    done = 0
    for v in vs:
        g = v["where"].split("+")
        f = HERE / f"out7-{cut_of[g[0]]}-claude-{v['run']}.json"
        r = json.loads(f.read_text())
        hit = [x for k in ("units", "phrases") for x in r.get(k) or [] if x.get("g") == g and f"Smyth {v['cited']}" in x.get("why", "")]
        assert len(hit) >= 1, v
        for x in hit:
            if v["right"]:
                x["why"] = re.sub(rf"Smyth {v['cited']}(?![0-9])", f"Smyth {v['right']}", x["why"])
            else:
                x["why"] = re.sub(rf"\s*\(Smyth {v['cited']}[a-z]?\)", "", x["why"])
                x["why"] = re.sub(rf"[;,]?\s*Smyth {v['cited']}[a-z]?(?![0-9])", "", x["why"])
            done += 1
        f.write_text(json.dumps(r, ensure_ascii=False, indent=1))
    print(f"{len(vs)} verdicts, {done} notes changed")


if __name__ == "__main__":
    main(sys.argv[1])
