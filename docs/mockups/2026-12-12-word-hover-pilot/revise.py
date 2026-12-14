"""Make the revised alignment, out-rev-ap17.json, in the aligners' own format.

Start: the page's "Opus 5.5" reading (Opus v4 up to FRONTIER, Opus v5 after).
Then:
1. eval-ap17.json, the Smyth-based evaluation (2026-12-13): each of its units
   replaces whatever the start had for those tokens. Its notes are kept even
   where the unit has English, so idioms carry the literal Greek.
2. John's corrections and joins on the review page (john-db, the 2026-12-13
   snapshot, still equal to the live database on 2026-12-14) replace the
   reading for every token he corrected.
3. John's ruling, 2026-12-14: a preposition and its whole object phrase are one
   unit. τε καί between two objects stays its own unit ("and").
4. John's ruling, 2026-12-14: the "that" English puts before an infinitive
   after a verb of saying or thinking goes with the infinitive, Literal
   (Smyth 2016a: the infinitive stands for the finite verb of the statement).
   A subject English adds stays Loose (his ὄντος ruling). In this passage:
   ὁμολογοίην … εἶναι (17b6) and πιστεύω … εἶναι (17c3).
5. John's ruling, 2026-12-14: an English "the" with no Greek article behind it
   is Loose ("the most shameless" for ἀναισχυντότατον). τἀληθῆ is crasis of τὰ
   ἀληθῆ and keeps its "the".
6. John's idiom ruling, 2026-12-14 (the evaluator's proposal): an idiom is one
   unit, except for words in it with their own English; its standard English
   equivalent is Literal; English that recasts it with neighbouring words is
   Loose; every idiom gets a note with its literal sense. Most idiom units came
   in with the evaluation; this adds ἔχει … οὑτωσί as one unit and the notes
   it lacked.
7. John's particle rulings, 2026-12-14 (Smyth's combinations): καίτοι … γε is
   one unit "and yet" (2893); καὶ μέντοι καί is one unit "And" (2880), with
   πάνυ alone Loose "urgently"; δ' οὖν stays as it was (μὲν … δ' "but", οὖν with
   a note, 2959). A γε with no English gets a note with its sense (2821), not
   "emphasis not expressed".

8. John's note style, 2026-12-14 (the common scholarly convention): Greek
   bare; its meaning in single quotes; Fowler's English in double quotes; sc.
   for a word the Greek leaves understood; (Smyth N). STYLE restyles each note
   that broke it, and fails if the note it expects has changed.

  python3 -I revise.py
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
FRONTIER = "17b1.6"
JOINS = [  # preposition + object phrase
    "17a1.7 17a1.8 17a2.0 17a2.1", "17a2.9 17a2.10", "17a5.8 17a5.9", "17a6.6 17a6.7",
    "17b2.0 17b2.1", "17b6.2 17b6.3", "17c5.5 17c5.6", "17c7.3 17c7.4 17c7.5 17c7.6",
    "17c8.0 17c8.1", "17c8.5 17c8.6", "17c8.7 17c8.8 17c9.0", "17d1.3 17d1.4",
    "17d2.3 17d2.4", "17d5.4 17d5.5 17d5.6 17d5.7 17d5.10 17d5.11", "18a1.1 18a1.2",
]
THAT = {"17b6.4": 146, "17c3.2": 215}
IDIOM_UNITS = {("17d1.5", "17d1.7"): {"lit": [], "loose": [311, 312, 313, 314], "sup": [],
                                       "why": "ἔχει οὑτωσί 'it stands thus', οὑτωσί pointing ahead: in English 'the fact is that'"}}
IDIOM_NOTES = {
    "17a3.0": "ὀλίγου (δεῖν) 'by a little': almost",
    "17b2.6": "ὁπωστιοῦν 'in any way whatever'; with μηδ', 'not in the least'",
    "17d2.7": "ἔτη γεγονώς 'having been born … years': … years old",
    "17d3.3": "ξένως ἔχω 'I am in a stranger's state': adverb with ἔχω for an adjective with εἰμί",
    "17d4.4": "τῷ ὄντι 'in what is': in reality",
    "18a4.7": "τὸν νοῦν προσέχειν 'to hold the mind to': pay attention",
}
REGROUP = [  # particle combinations; the groups must cover every unit they touch
    {"g": ["17a3.6", "17a4.1"], "lit": [30, 31], "loose": [], "sup": [],
     "why": "καίτοι … γε 'and yet' (Smyth 2893); γε stresses ἀληθές, 'true, at least'; the English has only 'and yet'"},
    {"g": ["17c6.0", "17c6.1", "17c6.2"], "lit": [251], "loose": [], "sup": [],
     "why": "καὶ μέντοι καί 'and what is more' (Smyth 2880); the English has only 'And'"},
    {"g": ["17c6.3"], "lit": [], "loose": [256], "sup": [],
     "why": "πάνυ 'very much'; the English puts its force into 'urgently'"},
]
PARTICLE_NOTES = {
    "17b9.2": "γε 'at any rate' (Smyth 2821): the truth, but not in speeches tricked out like theirs; not rendered",
    "18a2.3": "γε 'at least' (Smyth 2821): 'as it seems to me, at least'; not rendered",
}
STYLE = {  # John's note style (2026-12-14): Greek bare, its meaning in single quotes, Fowler's English in double quotes, sc. for an understood word
    '17a2.7': ("καὶ αὐτός 'I myself too'; 'for my part' is the English for it",
               'καὶ αὐτός \'I myself too\'; "for my part" is the English for it'),
    '17a2.9': ('"by them" left out; "did they talk" names the agents',
               'ὑπ\' αὐτῶν \'by them\' left out; "did they talk" names the agents'),
    '17a3.0': ("ὀλίγου (δεῖν) 'by a little': almost",
               "ὀλίγου (sc. δεῖν) 'by a little', that is, 'almost'"),
    '17a3.6': ("καίτοι … γε 'and yet' (Smyth 2893); γε stresses ἀληθές, 'true, at least'; the English has only 'and yet'",
               'καίτοι … γε \'and yet\' (Smyth 2893); γε stresses ἀληθές, \'true, at least\'; the English has only "and yet"'),
    '17a4.2': ("ὡς ἔπος εἰπεῖν 'so to speak' softens οὐδέν: 'nothing, so to speak' becomes 'hardly a word'",
               'ὡς ἔπος εἰπεῖν \'so to speak\' softens οὐδέν: \'nothing, so to speak\' becomes "hardly a word"'),
    '17a4.5': ("οὐδέν 'nothing'; with ὡς ἔπος εἰπεῖν it becomes 'hardly a'",
               'οὐδέν \'nothing\'; with ὡς ἔπος εἰπεῖν it becomes "hardly a"'),
    '17a5.0': ("genitive with ἐθαύμασα, 'at them'; the English names them only in 'they told'",
               'genitive with ἐθαύμασα, \'at them\'; the English names them only in "they told"'),
    '17a5.7': ('"this one" not repeated; the dash introduces the lie',
               "τοῦτο 'this' not rendered; the dash introduces the lie"),
    '17a5.8': ("ἐν ᾧ 'in which' (the lie in which they said); the English turns it into 'when'",
               'ἐν ᾧ \'in which\' (the lie in which they said); the English turns it into "when"'),
    '17b4.0': ('"to be" dropped after "thought it"',
               'εἶναι \'to be\' implied in "thought it … the most shameless part"; not rendered'),
    '17b7.3': ("τι 'something': ἤ τι ἢ οὐδέν, 'either something or nothing', is the English idiom 'little or nothing'",
               'τι \'something\': ἤ τι ἢ οὐδέν, \'either something or nothing\', is the English idiom "little or nothing"'),
    '17b8.0': ("πᾶσαν 'all', 'the whole truth'; the English uses the set phrase 'nothing but the truth'",
               'πᾶσαν \'all\', \'the whole truth\'; the English uses the set phrase "nothing but the truth"'),
    '17c2.2': ("'to me' names whom the words occur to",
               '"to me" names whom the words occur to'),
    '17c4.9': ('"one of" turns the age into a person',
               '"one of" turns the age into a person'),
    '17c6.0': ("καὶ μέντοι καί 'and what is more' (Smyth 2880); the English has only 'And'",
               'καὶ μέντοι καί \'and what is more\' (Smyth 2880); the English has only "And"'),
    '17c6.3': ("πάνυ 'very much'; the English puts its force into 'urgently'",
               'πάνυ \'very much\'; the English puts its force into "urgently"'),
    '17c6.7': ('"this" anticipates the request; the English goes straight to it',
               "τοῦτο 'this' anticipates the request; the English goes straight to it"),
    '17d1.5': ("ἔχει οὑτωσί 'it stands thus', οὑτωσί pointing ahead: in English 'the fact is that'",
               'ἔχει οὑτωσί \'it stands thus\', οὑτωσί pointing ahead: in English "the fact is that"'),
    '17d2.7': ("ἔτη γεγονώς 'having been born … years': … years old",
               "ἔτη γεγονώς 'having been born … years', that is, '… years old'"),
    '17d4.4': ("τῷ ὄντι 'in what is': in reality",
               "τῷ ὄντι 'in what is', that is, 'in reality'"),
    '18a1.4': ("καὶ δὴ καί 'and so in particular': applies the comparison to the present case; the English has 'so'",
               'καὶ δὴ καί \'and so in particular\': applies the comparison to the present case; the English has "so"'),
    '18a2.1': ("'one' stands for the request",
               '"one" stands for the request'),
    '18a4.7': ("τὸν νοῦν προσέχειν 'to hold the mind to': pay attention",
               "τὸν νοῦν προσέχειν 'to hold the mind to', that is, 'pay attention'"),
}
THE = {"17b3.7": 84, "17c8.5": 282, "17d2.3": 324, "18a5.7": 427}  # "the" with no Greek article -> Loose  # infinitive after a verb of saying or thinking -> its English "that"


def units_of(f):
    return json.loads((HERE / f).read_text())


def main():
    d = json.loads((HERE / "ap17.json").read_text())
    ids = [g for g, _ in d["greek"]]
    pos = {g: i for i, g in enumerate(ids)}
    old = lambda k: pos[k] <= pos[FRONTIER]
    v4, v5 = units_of("out4s-ap17-claude-opus-5-5.json"), units_of("out5s-ap17-claude-opus-5-5.json")
    why5 = {}
    for x in v5["units"]:
        for k in x["g"]:
            if x.get("why"): why5[k] = x["why"]

    def norm(x, g):
        return {"g": list(g), "lit": sorted(set(x["lit"])), "loose": sorted(set(x["loose"])),
                "sup": sorted(set(x.get("sup") or [])), "why": x.get("why") or ""}

    units = []
    for src, keep in ((v4, old), (v5, lambda k: not old(k))):
        for x in src["units"]:
            g = [k for k in x["g"] if k in pos and keep(k)]
            if not g: continue
            if len(g) < len([k for k in x["g"] if k in pos]):   # unit crosses the frontier: one unit per token
                units += [norm(x, [k]) for k in g]
            else:
                units.append(norm(x, g))
    for u in units:                                            # v5's notes on Greek with no English, before the frontier too
        if not (u["lit"] or u["loose"] or u["sup"]) and not u["why"]:
            u["why"] = next((why5[k] for k in u["g"] if k in why5), "")

    ev = json.loads((HERE / "eval-ap17.json").read_text())
    john = {}
    for x in json.loads((HERE / "john-db/corrections-2026-12-13.json").read_text()):
        c = x["data"]
        john.setdefault(c["unit"], {"g": c["unit"].split("+"), "lit": c["lit"], "loose": c["loose"], "sup": c["sup"], "why": ""})
    for j in john.values():                                    # a unit John left without English keeps the model's note
        if not (j["lit"] or j["loose"] or j["sup"]):
            j["why"] = next((u["why"] for u in units if set(u["g"]) & set(j["g"]) and u["why"]), "")
    for e in ev + list(john.values()):
        E, words = set(e["g"]), set(e["lit"]) | set(e["loose"]) | set(e["sup"])
        out = []
        for u in units:
            if not E & set(u["g"]):
                out.append(u); continue
            rest = [k for k in u["g"] if k not in E]
            if rest:
                u = {**u, "g": rest, **{l: [i for i in u[l] if i not in words] for l in ("lit", "loose", "sup")}}
                print("left over:", rest, {l: u[l] for l in ("lit", "loose", "sup")})
                out.append(u)
        out.append(norm(e, e["g"]))
        units = out

    for j in JOINS:
        J = j.split()
        hit = [u for u in units if set(u["g"]) & set(J)]
        g = sorted({k for u in hit for k in u["g"]}, key=pos.get)
        assert set(g) == set(J), (J, g)
        m = {"g": g, **{l: sorted({i for u in hit for i in u[l]}) for l in ("lit", "loose", "sup")},
             "why": "; ".join(dict.fromkeys(u["why"] for u in hit if u["why"]))}
        for l in ("loose", "sup"):
            m[l] = [i for i in m[l] if i not in m["lit"]]
        m["sup"] = [i for i in m["sup"] if i not in m["loose"]]
        units = [u for u in units if u not in hit] + [m]

    for u in units:
        for k in u["g"]:
            if k in THAT:
                i = THAT[k]
                assert i in u["loose"] or i in u["lit"], (k, u)
                u["loose"] = [x for x in u["loose"] if x != i]
                u["lit"] = sorted(set(u["lit"]) | {i})
            if k in THE:
                i = THE[k]
                assert i in u["lit"], (k, u)
                u["lit"] = [x for x in u["lit"] if x != i]
                u["loose"] = sorted(set(u["loose"]) | {i})

    for g, v in IDIOM_UNITS.items():
        assert all(any(set(g) == set(u["g"]) or set(u["g"]) <= set(g) for u in units if k in u["g"]) for k in g), g
        units = [u for u in units if not set(u["g"]) & set(g)] + [{"g": list(g), **v}]
    for u in units:
        for k in u["g"]:
            if k in IDIOM_NOTES:
                u["why"] = IDIOM_NOTES[k]

    new = {k for r in REGROUP for k in r["g"]}
    hit = [u for u in units if set(u["g"]) & new]
    assert {k for u in hit for k in u["g"]} == new, "a regroup leaves part of a unit behind"
    units = [u for u in units if u not in hit] + [dict(r) for r in REGROUP]
    for u in units:
        for k in u["g"]:
            if k in PARTICLE_NOTES:
                assert not (u["lit"] or u["loose"] or u["sup"]), (k, u)
                u["why"] = PARTICLE_NOTES[k]

    for u in units:                                            # step 8: the note style
        if u["g"][0] in STYLE:
            was, now = STYLE[u["g"][0]]
            assert u["why"] == was, (u["g"], u["why"])
            u["why"] = now

    units.sort(key=lambda u: pos[u["g"][0]])
    seen = [k for u in units for k in u["g"]]
    assert sorted(seen, key=pos.get) == ids and len(seen) == len(ids), "every token exactly once"
    (HERE / "out-rev-ap17.json").write_text(json.dumps({"units": units, "free": v5.get("free") or []}, ensure_ascii=False, indent=0))
    print(len(units), "units;", sum(1 for u in units if u["sup"]), "with Supplied;", sum(1 for u in units if u["why"]), "with notes")


if __name__ == "__main__":
    main()
