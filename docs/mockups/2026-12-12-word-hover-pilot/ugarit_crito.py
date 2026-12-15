"""Ugarit's expert gold standard for Crito 43a–44b (Fowler), mapped onto our cut cr43.json.

Palladino, Shamsian, Yousef et al., "Translation Alignment for Ancient Greek: Annotation
Guidelines and Gold Standards", JOHD 9 (2023); data CC BY-SA,
github.com/UgaritAlignment/Alignment-Gold-Standards (grc-eng/grc-eng-goldstandards.json).
Their links have no Literal/Loose/Supplied: they say only which English goes with which
Greek, so they test link placement, not our calls. Sure (S) = both annotators; Possible (P)
= either.

    python3 -I ugarit_crito.py <path to grc-eng-goldstandards.json>    # -> ugarit-cr43.json

Writes {"S": [[greek id, english index], ...], "P": [...], "greek": [ids covered], "english": [indices covered]}.
Tokens are matched by sequence (accents, punctuation and speaker labels ignored); a token
that does not match one-to-one is left out and counted.
"""
import difflib, json, re, sys, unicodedata
from pathlib import Path

HERE = Path(__file__).parent


def norm(w):
    w = "".join(c for c in unicodedata.normalize("NFD", w) if not unicodedata.combining(c)).lower()
    return re.sub(r"[^\w]", "", w.replace("ς", "σ"))


def main(src):
    U = json.loads(Path(src).read_text())
    cut = json.loads((HERE / "cr43.json").read_text())
    start = next(k for k, s in enumerate(U) if s["grc"].startswith("Σωκράτης . τί τηνικάδε"))
    G, E, S, P = [], [], [], []          # Ugarit tokens across sentences: (sentence, index, form)
    for k in range(start, len(U)):
        s = U[k]
        gt, et = s["grc"].split(" "), s["eng"].split(" ")
        G += [(k, i, w) for i, w in enumerate(gt)]
        E += [(k, i, w) for i, w in enumerate(et)]
        for link in s["alignment"].split():
            m = re.fullmatch(r"(\d+)-(\d+)([SP])", link)
            (S if m.group(3) == "S" else P).append(((k, int(m.group(1))), (k, int(m.group(2)))))
        if len(G) > 2 * len(cut["greek"]):
            break

    def mapping(ours, theirs, skip):
        a = [norm(w) for w in ours]
        keep = [(key, norm(w)) for key, w in theirs if norm(w) and not skip(key, w)]
        sm = difflib.SequenceMatcher(None, a, [w for _, w in keep], autojunk=False)
        out = {}
        for blk in sm.get_matching_blocks():
            for j in range(blk.size):
                out[keep[blk.b + j][0]] = blk.a + j
        return out

    labels = {"σωκρατησ", "κριτων", "socrates", "crito"}
    def is_label(key, w):                # "Σωκράτης ." / "Socrates ." at a sentence start
        k, i = key
        return i == 0 and norm(w) in labels

    # Ugarit splits English contractions ("isn ' t"); join them to match our words ("isn’t")
    Ej, k0 = [], 0
    while k0 < len(E):
        s, i, w = E[k0]
        if k0 + 2 < len(E) and E[k0 + 1][2] == "'" and E[k0 + 2][2] in ("t", "s", "ll", "re", "ve", "d", "m") and E[k0 + 2][0] == s:
            Ej.append(((s, i), w + "'" + E[k0 + 2][2])); alias = {(s, E[k0 + 2][1]): (s, i)}
            E_alias.update(alias); k0 += 3
        else:
            Ej.append(((s, i), w)); k0 += 1
    gmap = mapping([w for _, w in cut["greek"]], [((s, i), w) for s, i, w in G], is_label)
    emap = mapping(cut["words"], Ej, is_label)
    gid = [t for t, _ in cut["greek"]]

    def ours(pairs):
        out = set()
        for g, e in pairs:
            e = E_alias.get(e, e)
            if g in gmap and e in emap:
                out.add((gid[gmap[g]], emap[e]))
        return sorted(out)

    res = {"S": ours(S), "P": ours(S + P), "greek": sorted(gid[i] for i in set(gmap.values())),
           "english": sorted(set(emap.values()))}
    (HERE / "ugarit-cr43.json").write_text(json.dumps(res))
    print(f"Greek: {len(res['greek'])} of {len(gid)} cut tokens matched; English: {len(res['english'])} of {len(cut['words'])} words; "
          f"links in the cut: {len(res['S'])} sure, {len(res['P'])} sure or possible")


E_alias = {}
if __name__ == "__main__":
    main(sys.argv[1])
