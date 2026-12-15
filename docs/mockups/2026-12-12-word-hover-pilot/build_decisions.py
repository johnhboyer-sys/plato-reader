"""The 22 table decisions as a page John can read and answer (TABLE-DECISIONS.md, explained).

    python3 -I build_decisions.py     # -> decisions.html

Each decision shows its passage from the cut (Greek with the words in question marked,
Fowler with the English in question marked and its current call), the ruling, the
grammar, what would change, and a recommendation. Answers save to the page's db
(answers/<id>). The passages are read from the cuts and John's gold, so a wrong token
id or word index stops the build.
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
CUTS = {c: json.loads((HERE / f"{c}.json").read_text()) for c in ("ap17", "eu10")}
GOLD = {"ap17": json.loads((HERE / "john-ap17.json").read_text()), "eu10": json.loads((HERE / "john-eu10.json").read_text())}
NAME = {"ap17": "Apology", "eu10": "Euthyphro"}

LIT, LOO, SUP = "Literal", "Loose", "Supplied"

# id, group, title, passages [(cut, greek tokens, {english index: (now, proposed)})], or an "ex" (grammar's own example),
# ruling, grammar, change, rec, options
D = [
 dict(id="d01", g="A", t="“which is” with article + adjective",
      p=[("eu10", ["10a2.2", "10a2.3"], {14: (LIT, LIT), 15: (LOO, LIT), 16: (LOO, LIT), 17: (LIT, LIT)})],
      now="You withdrew item 10 on 12-15 and ruled: with a participle “which is” is Literal (τὸ φερόμενον “which is carried”); with an adjective it is Loose (τὸ ὅσιον “that which is holy”).",
      gram="CGCG 28.24 note 1: “In translation, a relative clause often conveys such senses well: e.g. τὰ ἀγαθά the things that are good, οἱ σοφοί men who are wise.” Smyth 1023 and 1153 list the same use. The grammar treats adjective and participle alike.",
      change="“which is” becomes Literal in Euthyphro 10a2, 10d1, 10d12, 10d13 and “is” at 10e5.",
      rec="Literal. The grammar gives this rendering for the adjective in so many words, and treating adjective and participle alike removes a distinction a reader cannot see.",
      table="art-subst-adj"),
 dict(id="d02", g="A", t="“a thing (which)” for a neuter participle",
      p=[("eu10", ["10b1.4", "10b1.5"], {126: (LOO, LIT), 127: (LOO, LIT), 128: (LIT, LIT), 129: (LIT, LIT), 130: (LIT, LIT)})],
      now="Your Euthyphro rows have “a thing” Loose in 15 places (10a11 to 10c11), while “which is carried” is Literal.",
      gram="Smyth 2050a: “Substantives or relative clauses must often be used to translate such participles”, with τὸ μέλλον “the future”, ὁ σωθείς “the man who has been saved”. CGCG 52.46 gives οἱ ἀπόντες “the absent ones, absentees, those who are absent”.",
      change="“a thing” becomes Literal in the 15 Euthyphro rows the brief lists.",
      rec="Literal. A generic noun (“thing”, “one”, “man”) is the standard way English makes a participle into a noun; the reader is not misled about the Greek.",
      table="art-subst-ptcp, ptc-substantive"),
 dict(id="d03", g="A", t="A generic noun for an adjective or participle used as a noun",
      p=[("ap17", ["17c2.1"], {199: (SUP, LIT), 200: (LIT, LIT)}), ("ap17", ["18a2.1"], {383: (SUP, LIT), 384: (LIT, LIT), 385: (SUP, LIT)}), ("eu10", ["10c9.6", "10c9.7"], {337: (LIT, LIT), 338: (LIT, LIT), 339: (SUP, LIT)})],
      now="λεγόμενα “things said”: “things” Supplied. δίκαιον “a fair one”: “a … one” Supplied. τὰ πρότερα “the former ones”: “ones” Supplied.",
      gram="Smyth 1130: “Adjectives and participles used substantively have no article when the reference is general”; Smyth 1048: a neuter predicate “equivalent to a substantive”, καλὸν εἰρήνη “peace is a fine thing”. CGCG 52.46 “the absent ones”.",
      change="Generic nouns (“thing”, “things”, “one”, “ones”) become Literal. A specific noun the translator brings from context (“conduct”, “case”, “reason”) stays Supplied, with a note.",
      rec="Literal for generic nouns only. The line between generic and specific is a judgment, but a clear one: would a grammar print it in its translation of the bare form?",
      table="adj-subst-noart"),
 dict(id="d04", g="A", t="“that” with an articular infinitive",
      p=[("ap17", ["17b1.4", "17b1.6", "17b1.7"], {91: (LOO, LIT), 92: (LOO, LIT), 93: (LIT, LIT), 95: (LIT, LIT)})],
      now="τὸ … μὴ αἰσχυνθῆναι “that they are not ashamed”: “that they” Loose, waiting for your ruling. Your infinitive “that” ruling (12-14) left the articular infinitive out.",
      gram="Smyth 2031 renders an articular infinitive with a subject: τὸ Πελοποννησίους αὐτοῖς μὴ βοηθῆσαι “the fact that the Peloponnesians did not come to their assistance”. CGCG 51.38 does the same with examples from Demosthenes, Xenophon and Plato (Laws 712a).",
      change="“that” and the subject pronoun become Literal at 17b1 and wherever an articular infinitive has a subject.",
      rec="Literal. Both grammars print the that-clause as the translation, and it matches your ruling for the plain infinitive.",
      table="art-subst-inf, inf-articular"),
 dict(id="d05", g="A", t="“that” with ἐᾶν after δέομαι",
      p=[("ap17", ["18a2.0", "18a3.0"], {391: (LOO, LIT), 392: (LOO, LIT), 393: (LIT, LIT)})],
      now="ἐᾶν “that you disregard”: “that you” Loose, waiting for your ruling. Your “that” ruling covered verbs of saying and thinking, not asking.",
      gram="Smyth 1991: the infinitive after a verb of will “denotes that something should (may) be or be done”, translated with that: ὁ βασιλεὺς ἀξιοῖ σὲ ἀποπλεῖν “the king asks that you sail away”.",
      change="“that” and the subject become Literal after verbs of asking, ordering and wishing (δέομαι, κελεύω, ἀξιῶ).",
      rec="Literal. Smyth's own translation is the same shape as Fowler's.",
      table="inf-will"),
 dict(id="d06", g="A", t="The subject of a participle or infinitive",
      p=[("ap17", ["17b1.0", "17b1.1", "17b1.2"], {75: (LOO, LIT), 76: (LIT, LIT)})],
      now="ὡς δεινοῦ ὄντος λέγειν “that I was a clever speaker”: “I” Loose. Your ruling (v6p rule 2): the English subject of a participle or infinitive is Loose. But rule 2a's own example, χρώμενοι “since they use”, makes “they” Literal, so the prompt contradicts itself.",
      gram="Smyth 2054a: circumstantial participles “usually have the force of subordinate clauses”; Goodwin 833 renders εἰπών “when he had said this”. Smyth 2016a: the infinitive of indirect statement is rendered by a that-clause with its subject. Your “that” ruling reasons the same way.",
      change="The English subject of a participle or infinitive rendered as a clause becomes Literal: “I” at 17b1, and like cases. The v6p contradiction goes away.",
      rec="Literal. When English turns a participle into a clause, it must name a subject; the grammars print that subject. A reader is not misled: ὄντος is a form of “be”, and “I” is who it refers to.",
      table="ptc-inf-subject, pron-subject"),
 dict(id="d07", g="A", t="“that” with a participle of indirect statement",
      ex="οὐ γὰρ ᾔδεσαν αὐτὸν τεθνηκότα “for they did not know that he was dead” (Xenophon, in Smyth 2106)",
      now="Not ruled. Your “that” ruling covers the infinitive after verbs of saying and thinking.",
      gram="Smyth 2106: after verbs of knowing and showing “the participle represents a dependent statement, each tense having the same force as the corresponding tense of the indicative … with ὅτι or ὡς”.",
      change="After οἶδα, γιγνώσκω, δείκνυμι and the like, “that” and the subject go to the participle, Literal. An extension of your ruling, not a reversal.",
      rec="Literal, the same rule as the infinitive.",
      table="ptc-supp-discourse"),
 dict(id="d08", g="A", t="“those” for a relative with no antecedent",
      p=[("eu10", ["10c10.4", "10c10.5"], {340: (LOO, LIT), 341: (LIT, LIT)})],
      now="ὑπὸ ὧν “by those who”: “those” Loose.",
      gram="Smyth 2509: “The demonstrative pronoun antecedent to a relative is often omitted”; he translates (οὗτοι) ὧν κρατῶ “those whom I command”. CGCG 50.7 note 1 gives the same.",
      change="“those”, “that”, “he” supplied as the antecedent of such a relative become Literal. If you made “those” Loose because of the change of voice at 10c10, that call belongs to the verb (decision 14), not to “those”.",
      rec="Literal.",
      table="pron-rel, cl-relative"),
 dict(id="d09", g="A", t="An object pronoun the Greek leaves out",
      p=[("ap17", ["17c9.4"], {293: (LIT, LIT), 294: (LIT, LIT), 295: (SUP, LIT)})],
      now="ἀκηκόασι “have heard me”: “me” Supplied.",
      gram="Smyth 1214: “an oblique case of αὐτός is often suppressed where English employs the pronoun of the third person”. The Greek verb takes an understood object; English has to say it.",
      change="An English object pronoun for an understood object becomes Literal, linked to the verb.",
      rec="Literal. It is the same as the subject pronoun from the verb ending, which is already Literal.",
      table="pron-oblique"),
 dict(id="d10", g="A", t="αὐτό “merely”",
      p=[("ap17", ["18a3.10"], {413: (LOO, LIT)})],
      now="αὐτό “merely”: Loose.",
      gram="Smyth 1209b lists this sense: “Just, merely: αὐτὸ τὸ δέον just what we want, αὐτὰ τάδε merely this.”",
      change="“merely” becomes Literal at 18a3.",
      rec="Literal. The grammar names this exact use.",
      table="pron-autos"),
 dict(id="d11", g="A", t="ἀλλ' “and”",
      p=[("eu10", ["10e3.3"], {484: (LOO, LIT)})],
      now="ἀλλ' “and”: Loose.",
      gram="Smyth 2781b: “ἀλλ᾽ οὐ (μή) after an affirmative statement often has the force of and not, and not rather, instead of”.",
      change="“and” for ἀλλά becomes Literal where it follows an affirmative and goes with a negative, as here.",
      rec="Literal.",
      table="prt-connective"),
 dict(id="d12", g="A", t="ἦ γάρ “are we not?”",
      p=[("eu10", ["10e3.9", "10e3.10"], {494: (LOO, LIT), 495: (LOO, LIT), 496: (LOO, LIT)})],
      now="ἦ γάρ “are we not?”: Loose.",
      gram="Smyth 2865: “ἦ γάρ when used alone in dialogue = is it not so?” An English tag question (“are we not?”, “isn't it?”) is that rendering fitted to the sentence.",
      change="A tag question for ἦ γάρ becomes Literal.",
      rec="Literal.",
      table="prt-question"),

 dict(id="d13", g="B", t="English “the” with no Greek article",
      p=[("ap17", ["17c8.5", "17c8.6"], {281: (LIT, LIT), 282: (LOO, "Literal?"), 283: (LIT, LIT), 284: (LIT, LIT)})],
      now="Your ruling (12-14): an English “the” with no Greek article behind it is Loose. So ἐν ἀγορᾷ “in the market place” has “the” Loose. But your row ὑπὸ θεῶν πάντων “by all the gods” has “the” Literal.",
      gram="Smyth 1128: “The article is very often omitted in phrases containing a preposition: ἐν ἀρχῇ τοῦ λόγου in the beginning of the speech.” Smyth 1150 (predicate nouns) and 1085 (superlatives) give the same for those places. In these three places the Greek noun is definite without an article, so “the” renders it.",
      change="Option 1 (grammar): “the” Literal after a preposition, on a predicate noun and with a superlative, where the noun is definite; Loose everywhere else. Option 2: keep “always Loose”, and fix the θεῶν row to match.",
      rec="Option 1. It follows the grammar and is still a clear rule for a checker: three named places, Loose elsewhere.",
      opts=["Option 1: Literal in the three places", "Option 2: always Loose"], table="art-the-no-greek"),
 dict(id="d14", g="B", t="A passive rendered as an active",
      p=[("eu10", ["10b1.7"], {135: (LOO, LOO), 136: (LIT, "Loose?"), 137: (LOO, LOO)})],
      now="φέρεται “one carries it”: “one” and “it” Loose, “carries” Literal.",
      gram="Smyth 1735 and CGCG 35.1 give only passive renderings (“they were pushed”). The active is outside the range, so by your test the verb is Loose too.",
      change="The verb of a passive rendered active becomes Loose, with a note: φέρεται 'is carried'.",
      rec="Loose. A reader seeing “carries” Literal would take φέρεται for an active; the Loose mark and the note prevent that. “one” and “it” stay Loose.",
      opts=["Make the verb Loose", "Keep the verb Literal"], table="verb-voice"),
 dict(id="d15", g="B", t="ἐτύγχανον ὤν “were”",
      p=[("ap17", ["17d4.7", "17d4.8"], {352: (LIT, LIT), 353: (LIT, LIT)})],
      now="ἐτύγχανον ὤν, one unit, “I were” Literal, with the note 'happened to be', here simply 'were'.",
      gram="Smyth 2096a: “παρὼν ἐτύγχανε he happened to be there, or he was there by chance”. Goodwin 887 and CGCG 52.11 likewise always keep “happened to” or “by chance”.",
      change="With two levels: ἐτύγχανον ὤν is a phrase; ὤν takes “were” Literal; ἐτύγχανον has no English of its own and the note 'happened to be'. “I” goes with ἐτύγχανον (its ending).",
      rec="Split it that way. Nothing the reader sees is lost, and “were” is no longer shown as rendering ἐτύγχανον.",
      opts=["Split: “were” to ὤν, note on ἐτύγχανον", "Keep as one unit"], table="ptc-supp-tynchano"),
 dict(id="d16", g="B", t="τῇδε “my”",
      p=[("ap17", ["17c4.8", "17c4.9", "17c5.0"], {236: (LIT, LIT), 237: (LOO, LOO), 238: (LOO, LOO), 239: (LIT, "Loose?"), 240: (LIT, LIT)})],
      now="τῇδε τῇ ἡλικίᾳ “for one of my age”: “my” Literal.",
      gram="Smyth 1242: ὅδε is used for ἐγώ and for the first-person possessive “in poetry”. In prose τῇδε is 'this (here)', pointing at the speaker; “my” conveys that, but outside the range.",
      change="“my” becomes Loose, with a note: τῇδε 'this here', i.e. the speaker's own.",
      rec="Loose with the note. The sense is right, but the reader should not learn ὅδε = “my”.",
      opts=["Loose, with a note", "Keep Literal"], table="pron-dem-attr"),
 dict(id="d17", g="B", t="ἆρα with English",
      p=[("eu10", ["10a2.1"], {}, 12)],
      now="Your ruling (12-15): ἆρα always gets a note and no English. Opus broke it at 10a2.1 and 10b11.3; the checker now flags it.",
      gram="Smyth 2650 mostly gives ἆρα no English (“am I a prophet?”), but also renders ἆρ᾽ Ὀδυσσέως κλύω; “can it be that I am listening to Odysseus?”.",
      change="Option 1: keep the rule without exception (simple for a checker). Option 2: no English as a rule, but where a translator writes a phrase the grammar lists (“can it be that”), that phrase is Literal for ἆρα.",
      rec="Option 2. Fowler does not do it in these passages, but other translators do, and the rule should not force their English into “Supplied”.",
      opts=["Option 1: never English", "Option 2: allow a listed phrase"], table="prt-question"),
 dict(id="d18", g="B", t="ὃ βούλομαι λέγειν “what I am trying to say”",
      p=[("eu10", ["10c1.0"], {245: (LIT, LIT), 246: (LIT, LIT), 247: (LIT, LIT)})],
      now="Your ruling (12-14): “am trying” Literal, as the standard English for 'what I mean'.",
      gram="No grammar gives “try” for βούλομαι (Smyth 1992a: 'wish, will'). The call stands only if ὃ βούλομαι λέγειν is treated as an idiom phrase, whose standard English equivalent is Literal under your idiom ruling.",
      change="Make ὃ βούλομαι λέγειν an idiom phrase, with a note: βούλομαι 'I wish', 'what I wish to say', i.e. 'what I mean'. Word by word, “trying” would be Loose.",
      rec="Idiom phrase. That keeps your call and puts the reason where a reader can see it.",
      opts=["Idiom phrase, “am trying” Literal", "Word by word, “trying” Loose"], table="idiom-boulomai"),
 dict(id="d19", g="B", t="διότι … διὰ τοῦτο: idiom or correlative?",
      p=[("eu10", ["10b7.2", "10b7.6", "10b7.7"], {178: (LIT, LIT)})],
      now="Your ruling (12-14): a resumptive construction is an idiom; the note on the dropped διὰ τοῦτο gives the literal sense of the whole.",
      gram="Smyth 2240 and 2578b treat it as ordinary correlative syntax: “διότι stands for διὰ τοῦτο, ὅτι”, a demonstrative taking up a clause, like οὕτως … ὥσπερ.",
      change="A label only. It becomes a correlative phrase (διότι “because” Literal; διὰ τοῦτο no English, with the same note). Nothing the reader sees changes.",
      rec="Correlative. Calling it an idiom invites the aligner to join it as one unit with no word links.",
      opts=["Correlative phrase", "Keep as idiom"], table="cl-resumptive"),
 dict(id="d20", g="B", t="Answers in dialogue",
      p=[("eu10", ["10c5.0"], {314: (LIT, LIT), 315: (SUP, SUP)}), ("eu10", ["10b6.0", "10b6.1"], {171: (LIT, LIT)})],
      now="Open since the Apology. Ἔγωγε “I agree”: “I” Literal, “agree” Supplied. Πάνυ γε “Certainly”: Literal.",
      gram="Smyth 2680a: Greek answers yes “by repeating the verb or another emphatic word”, φημὶ γὰρ οὖν “I do say so”; ἔγωγε alone is such an answer.",
      change="Proposed rule: words the answer carries over from the question are Supplied with an sc. note (“agree”: sc. ὁμολογῶ from the question); “Yes” for a repeated verb or an emphatic pronoun is Literal, since that is how Greek says yes.",
      rec="That rule. It keeps “Supplied” honest (no Greek word in the answer) while treating the Greek answer forms as what they are.",
      opts=["That rule", "Something else (say in the note)"], table="idiom-answer"),
 dict(id="d21", g="B", t="“a thing” with a predicate participle",
      p=[("eu10", ["10b2.0"], {131: (LOO, "Literal?"), 132: (LIT, LIT), 133: (LOO, "Literal?")})],
      now="φερόμενόν (ἐστιν) “is a carried thing”: “a … thing” Loose.",
      gram="Smyth 1048: a neuter predicate adjective is “equivalent to a substantive”: καλὸν εἰρήνη “peace is a fine thing”. Smyth 2050a covers the participle with the article; this one has none, but the neuter predicate works the same way.",
      change="“a … thing” becomes Literal for a neuter predicate participle or adjective.",
      rec="Literal, as decision 2, on the strength of Smyth 1048.",
      opts=["Literal", "Keep Loose"], table="verb-periphrastic"),
 dict(id="d22", g="C", t="Your rows with one English word in two units",
      p=[("ap17", ["17c1.0", "17c1.3"], {185: (LIT, LIT)}), ("ap17", ["17d4.2", "17d5.1"], {348: (LIT, LIT)}), ("ap17", ["18a4.1", "18a4.4"], {415: (LIT, LIT)})],
      now="ῥήμασί and ὀνόμασιν share “with”; the two ἄν share “would”; τοῦτο and τούτῳ share “this”. All made before the one-word rule (12-15).",
      gram="Not a grammar question: your rule, one English word in one unit. The repeated Greek word gets a note.",
      change="Give the word to the first Greek word and a note to the second (the second ἄν 'repeats the first'; the second dative's “with” 'carried over'). This writes to your saved rows on the Apology page, after a snapshot.",
      rec="Yes. “hardly” (17a4), the fourth case, is solved by two levels.",
      opts=["Yes, fix the three rows", "No, leave them"], table="unit-one-word"),
]


def unit_of(cut, t):
    for u in GOLD[cut]["units"]:
        if t in u["g"]:
            return u
    raise SystemExit(f"{cut} {t}: no unit in John's rows")


def passage(cut, toks, marks, center=None):
    c = CUTS[cut]
    form = dict(c["greek"])
    for t in toks:
        if t not in form:
            raise SystemExit(f"{cut}: no token {t}")
    lines = sorted({t.split(".")[0] for t in toks})
    g = []
    for l in lines:
        txt, pos, h = c["lines"][l], 0, []
        for t, w in c["greek"]:
            if not t.startswith(l + "."):
                continue
            o = c["offs"][t]
            h.append(["", txt[pos:o]])
            h.append(["m" if t in toks else "", w])
            pos = o + len(w)
        h.append(["", txt[pos:]])
        g.append([l, h])
    words = c["words"]
    idx = [int(i) for i in marks] or ([center] if center is not None else []) or [i for t in toks for i in sum((unit_of(cut, t)[k] for k in ("lit", "loose", "sup")), [])] or [0]
    lo, hi = max(0, min(idx) - 9), min(len(words), max(idx) + 10)
    for i in marks:
        if not 0 <= int(i) < len(words):
            raise SystemExit(f"{cut}: no English word {i}")
    # check the marked calls against John's rows
    for i, (now, _) in marks.items():
        got = None
        for t in toks:
            u = unit_of(cut, t)
            for k, lab in (("lit", LIT), ("loose", LOO), ("sup", SUP)):
                if i in u[k]:
                    got = lab
        if got != now:
            raise SystemExit(f"{cut} word {i} \"{words[i]}\": John's rows have {got}, the spec says {now}")
    e = [[words[i], marks.get(i)] for i in range(lo, hi)]
    return dict(ref=f"{NAME[cut]} {lines[0]}" + (f"–{lines[-1]}" if len(lines) > 1 else ""), greek=g, eng=e, pre=lo > 0, post=hi < len(words))


out = []
for d in D:
    x = dict(d)
    x["p"] = [passage(*p) for p in d.get("p", [])]
    x.setdefault("opts", ["Follow the grammar", "Keep as it is"])
    out.append(x)
html = (HERE / "decisions.template.html").read_text().replace("/*DATA*/null", json.dumps(out, ensure_ascii=False).replace("<", "\\u003c"))
(HERE / "decisions.html").write_text(html)
print(f"decisions.html: {len(out)} decisions, {sum(len(x['p']) for x in out)} passages")
