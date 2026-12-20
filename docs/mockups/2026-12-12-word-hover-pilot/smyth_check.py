"""List every Smyth citation in a work's aligner notes beside the section it names.

    python3 -I smyth_check.py euth > smyth-check-euth.txt

For each citation: the run, the unit, its Greek, the note, and the section's path and opening
lines from the grammars repo (gram.py's source). A citation to a section that does not exist
is marked NOT FOUND. A reader (or a judge) then says whether each section fits the note.
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import importlib.util
spec = importlib.util.spec_from_file_location("gram", HERE / "gram.py")
src = (HERE / "gram.py").read_text().replace("\nmain(sys.argv[1:])", "\n")
gram = {}; exec(compile(src, "gram.py", "exec"), gram)

MODELS = ["fable-5-2", "opus-5-5", "sonnet-5-5"]


def main(work):
    secs = {str(s["n"]): s for s in gram["sections"]("smyth")}
    cut = json.loads((HERE / f"{work}.json").read_text()); form = dict(cut["greek"])
    n = 0
    for m in MODELS:
        r = json.loads((HERE / f"out7-{work}-claude-{m}.json").read_text())
        for kind in ("units", "phrases", "free"):
            for x in r.get(kind) or []:
                why = x.get("why", "")
                for s in dict.fromkeys(re.findall(r"Smyth (\d+)([a-z]?)", why)):
                    n += 1
                    where = "+".join(x["g"]) if "g" in x else f"free {x['e']}"
                    greek = " ".join(form.get(t, "?") for t in x.get("g", []))
                    sec = secs.get(s[0])
                    head = (" > ".join(sec["path"][-2:]) + " | " + gram["plain"](sec["html"])[:220].replace("\n", " ")) if sec else "NOT FOUND"
                    print(f"[{n}] {m} {kind[:-1]} {where} {greek}\n  note: {why}\n  Smyth {s[0]}{s[1]}: {head}\n")


if __name__ == "__main__":
    main(sys.argv[1])
