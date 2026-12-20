"""Join each article with its word as one unit (John, 2026-12-15: "obviously φύλαξ goes with ὁ").

    python3 -I join_articles.py cr43 out7j-cr43.json out7ja-cr43.json

The article's word is the nearest later token, within its phrase (or the next 8 tokens if it
is in none), whose parse agrees with the article in case and number (and gender where both
give one): a noun first, then an adjective, participle or pronoun; for a neuter singular
article with no such word, an infinitive (the articular infinitive). Words standing between
(an attributive genitive, a prepositional phrase) are skipped and keep their own units:
ὁ τοῦ δεσμωτηρίου φύλαξ -> units ὁ … φύλαξ and τοῦ δεσμωτηρίου, one phrase around both.
The joined unit pools the English (Literal first). A phrase left with one unit and no English
of its own is dropped; one with English of its own gives that English to the unit.
An article with no agreeing word (ὁ δέ, an article before a prepositional phrase) is left alone
and listed.
Exception (John, 2026-12-15): an article the translator renders as a possessive ("your", "their")
stays a word of its own, so the reader sees where the possessive comes from; its phrase with its
noun is kept (made, if the run had none).
πᾶς and possessive adjectives (σός, ἐμός …) are never the article's word: they stand beside it.
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).parent
CASES, NUMS, GENS = ("nom", "gen", "dat", "acc", "voc"), ("sg", "pl", "dual"), ("masc", "fem", "neut")


def feats(p):
    ws = set(re.split(r"[\s/]+", p))
    return {c for c in CASES if c in ws}, {n for n in NUMS if n in ws}, {g for g in GENS if g in ws}


def agrees(art, cands):
    for a in art:
        ca, na, ga = feats(a)
        for b in cands:
            cb, nb, gb = feats(b)
            if ca & cb and na & nb and (not ga or not gb or ga & gb):
                return True
    return False


def main(cut_name, src, dst):
    cut = json.loads((HERE / f"{cut_name}.json").read_text())
    run = json.loads((HERE / src).read_text())
    mf = HERE / f"morph-{cut_name}.json"
    morph = json.loads((mf if mf.exists() else HERE / "morph.json").read_text())   # the Apology's is morph.json
    ids = [t for t, _ in cut["greek"]]
    pos = {t: i for i, t in enumerate(ids)}
    form = dict(cut["greek"])
    card = lambda t: (morph.get(t) or [{}])[0]
    is_art = lambda t: card(t).get("c") == "article"
    classes = lambda t: " ".join(c.get("c") or "" for c in morph.get(t, []))
    NOT_HEAD = {"πᾶς", "ἅπας", "σύμπας", "σός", "ἐμός", "ἡμέτερος", "ὑμέτερος", "σφέτερος", "ὅδε", "οὗτος", "ἐκεῖνος"}
    POSS = {"my", "your", "his", "her", "its", "our", "their", "thy"}
    W = cut["words"]
    unit_of = {t: n for n, u in enumerate(run["units"]) for t in u["g"]}
    phrase_of = {t: p for p in run.get("phrases") or [] for t in p["g"]}
    keep_apart = {t for t in ids if is_art(t) and t in unit_of
                  and any(W[i].lower() in POSS for i in run["units"][unit_of[t]]["lit"] + run["units"][unit_of[t]]["loose"])}
    joins, alone, apart = [], [], []
    for t in ids:
        if not is_art(t):
            continue
        if t in unit_of and len(run["units"][unit_of[t]]["g"]) > 1:
            continue   # the aligner already joined it (prompt v7 asks for this); searching again merged two whole units
        ph = phrase_of.get(t)
        window = [k for k in (sorted(ph["g"], key=pos.get) if ph else ids[pos[t] + 1: pos[t] + 9]) if pos[k] > pos[t]]
        art_p = [p for c in morph.get(t, []) for p in c.get("p", [])]
        head = None
        for rank in (("noun",), ("adjective", "participle", "pronoun", "verb")):
            for k in window:
                if is_art(k) or card(k).get("h") in NOT_HEAD:
                    continue
                cls, ps = classes(k), [p for x in morph.get(k, []) for p in x.get("p", [])]
                if any(r in cls for r in rank) or (rank[0] != "noun" and any(" part " in f" {p} " for p in ps)):
                    if agrees(art_p, ps):
                        head = k; break
            if head:
                break
        if not head and any("neut" in p and "sg" in p for p in art_p):
            head = next((k for k in window if any(re.search(r"\binf\b", p) for x in morph.get(k, []) for p in x.get("p", []))), None)
        if head and t in keep_apart:
            apart.append((t, head))
        elif head:
            joins.append((t, head))
        else:
            alone.append(t)
    # merge units
    units = run["units"]
    merged = {}
    for a, h in joins:
        na, nh = unit_of[a], unit_of[h]
        ra, rh = merged.get(na, na), merged.get(nh, nh)
        if ra == rh:
            continue
        ua, uh = units[ra], units[rh]
        g = sorted(set(ua["g"]) | set(uh["g"]), key=pos.get)
        lit = sorted(set(ua["lit"]) | set(uh["lit"]))
        loose = sorted((set(ua["loose"]) | set(uh["loose"])) - set(lit))
        sup = sorted((set(ua["sup"]) | set(uh["sup"])) - set(lit) - set(loose))
        why = "; ".join(x for x in (ua.get("why", ""), uh.get("why", "")) if x)
        uh.update(g=g, lit=lit, loose=loose, sup=sup, why=why, check=bool(ua.get("check") or uh.get("check")))
        if ua.get("judged") or uh.get("judged"):
            uh["judged"] = "unsure" if "unsure" in (ua.get("judged"), uh.get("judged")) else "sure"
        ua["g"] = []
        for k, v in list(merged.items()):
            if v == ra:
                merged[k] = rh
        merged[ra] = rh
    out_units = [u for u in units if u["g"]]
    unit_of = {t: n for n, u in enumerate(out_units) for t in u["g"]}
    phrases, dropped = [], 0
    for p in run.get("phrases") or []:
        us = {unit_of[t] for t in p["g"]}
        own = p.get("lit", []) + p.get("loose", []) + p.get("sup", [])
        if len(us) > 1:
            phrases.append(p); continue
        dropped += 1
        if own:
            u = out_units[us.pop()]
            for k in ("lit", "loose", "sup"):
                u[k] = sorted(set(u[k]) | set(p.get(k, [])))
            if p.get("why"):
                u["why"] = "; ".join(x for x in (u.get("why", ""), p["why"]) if x)
    for a, h in apart:                    # a possessive article keeps a phrase with its noun
        if not any(a in p["g"] and h in p["g"] for p in phrases):
            if any(a in p["g"] or h in p["g"] for p in phrases):
                for p in phrases:
                    if a in p["g"] or h in p["g"]:
                        p["g"] = sorted(set(p["g"]) | set(out_units[unit_of[a]]["g"]) | set(out_units[unit_of[h]]["g"]), key=pos.get)
                        break
            else:
                phrases.append({"g": sorted(set(out_units[unit_of[a]]["g"]) | set(out_units[unit_of[h]]["g"]), key=pos.get),
                                "kind": "art-possessive", "lit": [], "loose": [], "sup": [], "why": ""})
    res = {**run, "units": out_units, "phrases": phrases}
    (HERE / dst).write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print(f"{dst}: {len(joins)} articles joined to their word, {len(apart)} kept apart as possessives ({' '.join(form[a] + '…' + form[h] for a, h in apart)}), {len(alone)} left alone ({' '.join(form[t] + ' ' + t for t in alone)}); "
          f"units {len(units)} -> {len(out_units)}; phrases {len(run.get('phrases') or [])} -> {len(phrases)} ({dropped} dropped)")
    for a, h in joins[:40]:
        print(f"  {form[a]} … {form[h]}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
