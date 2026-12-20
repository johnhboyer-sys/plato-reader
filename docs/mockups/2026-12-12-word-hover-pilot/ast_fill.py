"""Fill the Ast cache for every headword the Euthyphro aligners called Loose or marked "check".

    python3 -I ast_fill.py euth        # one request at a time; retries a failed word after a pause

The aligners ran 40 at once on 2026-12-20 and most Ast fetches failed. This fetches what is
missing, one at a time, so the judges can read the entries from the cache.
"""
import json, sys, time
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import lex  # noqa: E402

MODELS = ["fable-5-2", "opus-5-5", "sonnet-5-5"]


def heads(cut):
    morph = json.loads((HERE / f"morph-{cut}.json").read_text())
    want = []
    for m in MODELS:
        r = json.loads((HERE / f"out7-{cut}-claude-{m}.json").read_text())
        for u in r.get("units") or []:
            if u.get("loose") or u.get("check"):
                for t in u["g"]:
                    cs = morph.get(t, [])
                    want += [c["h"] for c in cs if not c.get("u")] or [c["h"] for c in cs]
    return list(dict.fromkeys(want))


def main(cut):
    hs = heads(cut)
    todo = [h for h in hs if not (lex.CACHE / (lex.unicodedata.normalize("NFC", h) + ".json")).exists()]
    print(f"{len(hs)} headwords, {len(todo)} not cached", flush=True)
    failed = []
    for n, h in enumerate(todo, 1):
        for wait in (0, 10, 30, 90):
            time.sleep(wait)
            d = lex.ast(h)
            if d and not d.get("error"):
                break
        ok = "ok" if d and d.get("token") else ("none" if d and not d.get("error") else f"FAIL {d.get('error') if d else ''}")
        if ok.startswith("FAIL"): failed.append(h)
        print(f"{n}/{len(todo)} {h}: {ok}", flush=True)
        time.sleep(1.5)
    print("failed:", failed, flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
