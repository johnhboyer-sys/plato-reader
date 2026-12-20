"""The Crito review (review-john-cr43.md) as a page John can rule on.

    python3 -I build_review_cr43.py     # -> review-cr43.html

Built on build_decisions.py: each item shows its Greek line with the tokens marked and
Fowler with the English marked, its call in John's rows now and the call proposed. The
calls are checked against john-cr43.json, so a wrong id or index stops the build.
Answers save to the page's db (answers/<id>).
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
c = json.loads((HERE / "cr43.json").read_text())
GOLD = json.loads((HERE / "john-cr43.json").read_text())
L, LO, S, N = "Literal", "Loose", "Supplied", "none"

# id, group, title, passages [(tokens, {word: (now, proposed)}, center)], now, change, rec, opts
D = [
 dict(id="r01", g="A", t="Καὶ γάρ: “Well” in two places",
      p=[(["43b10.0", "43b10.1"], {170: (LO, "phrase only")})],
      now="“Well” is Loose on Καί and Loose on the phrase καὶ γάρ. One English word, one place.",
      change="Take “Well” off Καί; the phrase keeps it, with its note (καὶ γάρ 'and indeed').", rec="Yes."),
 dict(id="r02", g="A", t="ἥν: “and” has no home",
      p=[(["43c7.3"], {245: (N, LO)})],
      now="“and” (“and to few of them”) is in no unit and not in the free list.",
      change="Loose on ἥν, with a note: ἥν 'which' is turned into a new clause, “and to few of them … so grievous”.", rec="Yes."),
 dict(id="r03", g="A", t="ἐν καιρῷ: “the” after a preposition",
      p=[(["44a7.7", "44a8.0"], {426: (LO, L)})],
      now="“the” Loose on καιρῷ.", change="Literal, as your table decision on “the” after a preposition.", rec="Yes."),
 dict(id="r04", g="A", t="τῇ παρούσῃ τύχῃ: possessive article",
      p=[(["43c3.4"], {212: (LO, L)}), (["43c2.6"], {199: (L, L)}, None)],
      now="τῇ “their” Loose; ἡ (43c2) “their” and τῷ (43b7) “your” are Literal.", change="τῇ “their” Literal.", rec="Yes."),
 dict(id="r05", g="A", t="ὑπακοῦσαι “let in”: the lexicon ruling",
      p=[(["43a6.1"], {33: (L, L), 34: (LO, L), 36: (LO, L)})],
      now="“let in” Loose. You saved the row at 19:52 on 12-15; the lexicon ruling came at 20:11. LSJ II.1 “of porters, answer a knock at the door … Cri. 43a”; Ast intromitto.",
      change="“let in” Literal.", rec="Yes."),
 dict(id="r06", g="A", t="δῆλον: no ἐστί in the Greek",
      p=[(["43d4.3"], {304: (L, S), 305: (L, S), 306: (L, L)})],
      now="“it is clear” all Literal on δῆλον. At Euthyphro 10b11 you made “Is it” Supplied for κατάδηλον (sc. ἐστί).",
      change="“it is” Supplied, note: δῆλον 'clear' (sc. ἐστί); Fowler adds “it is”.", rec="Yes."),
 dict(id="r07", g="A", t="The ship's “in”",
      p=[(["44a3.3"], {372: (L, L), 373: (LO, L)}), (["44a5.7"], {392: (L, L), 393: (L, L)})],
      now="“comes in” for ἔλθῃ: “in” Loose. “come in” for ἥξειν: “in” Literal.",
      change="Both Literal: “come in” is the ordinary English for a ship arriving.", rec="Both Literal.",
      opts=["Both Literal", "Both Loose", "Keep as it is"]),
 dict(id="r08", g="B", t="παρακάθησαι: Supplied “me”, no note",
      p=[(["43b1.8"], {83: (L, L), 84: (L, L), 85: (S, L)})],
      now="“sitting by” Literal, “me” Supplied with no note.",
      change="Literal: παρα- 'beside' implies whom, and “sitting by me” spells out the compound.",
      rec="Literal.", opts=["Literal", "Supplied, with a note", "Keep as it is"]),
 dict(id="r09", g="B", t="διάγῃς: Supplied “the time”, no note",
      p=[(["43b6.5"], {130: (S, L), 131: (S, L)})],
      now="“you might pass” Literal, “the time” Supplied with no note.",
      change="Literal: LSJ διάγω II 'pass one's time', so “pass the time” is within the word's sense.",
      rec="Literal.", opts=["Literal", "Supplied, with a note", "Keep as it is"]),
 dict(id="r10", g="B", t="μάλιστα: Supplied “I think so”, no note",
      p=[(["43b8.1"], {152: (S, S), 153: (S, S), 154: (S, S)})],
      now="Supplied with no note.",
      change="Note: μάλιστα 'most of all' (sc. εὐδαιμονίζω σε); Fowler repeats the verb as “I think so”.", rec="Yes."),
 dict(id="r11", g="B", t="χαλεπήν, οὐ: Fowler repeats “news” and “sad”",
      p=[(["43c5.4", "43c5.5"], {228: (L, L), 229: (S, S), 232: (L, L), 233: (S, S)})],
      now="Supplied with no note on either.",
      change="Notes. χαλεπήν: χαλεπήν 'hard' agrees with ἀγγελίαν; Fowler repeats “news”. οὐ: οὐ σοί 'not to you' (sc. χαλεπήν); Fowler repeats “sad”.", rec="Yes."),
 dict(id="r12", g="B", t="Τίνα ταύτην: Supplied “is” and “news”",
      p=[(["43c9.0", "43c9.1"], {257: (L, L), 258: (S, S), 259: (L, L), 260: (S, S)})],
      now="Supplied with no note on either.",
      change="One note on each: Τίνα ταύτην 'what (news is) this' (sc. ἀγγελίαν); Fowler adds “is” and repeats “news”.", rec="Yes."),
 dict(id="r13", g="B", t="φίλον: Supplied “is”",
      p=[(["43d8.0"], {333: (S, S), 334: (LO, LO), 335: (LO, LO)})],
      now="Supplied with no note.",
      change="Note: φίλον 'dear' (sc. ἐστί); Fowler gives “is the will of”.", rec="Yes."),
 dict(id="r14", g="B", t="τῇ ὑστεραίᾳ: Supplied “day”",
      p=[(["44a2.3", "44a2.6", "44a3.0"], {366: (L, L), 367: (L, L), 368: (S, L), 369: (L, L)})],
      now="“day” Supplied with no note.",
      change="Literal: LSJ ἡ ὑστεραία (sc. ἡμέρα) 'the next day'. Or Supplied with the note sc. ἡμέρᾳ.",
      rec="Literal.", opts=["Literal", "Supplied, with a note", "Keep as it is"]),
 dict(id="r15", g="B", t="ἔκ τινος ἐνυπνίου: Supplied “this”",
      p=[(["44a6.5"], {400: (LO, LO), 401: (S, S)})],
      now="Supplied with no note.",
      change="Note: Fowler's “my reason for this” names what τεκμαίρομαι infers; the Greek leaves it understood.", rec="Yes."),
 dict(id="r16", g="B", t="Ἐδόκει … προσελθοῦσα: Supplied “that”",
      p=[(["44a10.0", "44a10.4"], {433: (L, L), 434: (LO, LO), 435: (S, LO)})],
      now="“that” Supplied on προσελθοῦσα, no note. Supplied is for content from context; “that” is structure.",
      change="“that” Loose on Ἐδόκει, with the dream's content clause: Ἐδόκει 'it seemed' with the participle becomes “I dreamed that …”.", rec="Yes."),
 dict(id="r17", g="B", t="γάρ: no English, no note",
      p=[(["44a2.4"], {}, 364)],
      now="No English and no note.", change="Note: γάρ 'for' gives the reason for Socrates' doubt; untranslated.", rec="Yes."),
 dict(id="r18", g="B", t="καλὴ καὶ εὐειδής: καί with no English, no note",
      p=[(["44a10.6"], {}, 437)],
      now="No English and no note.", change="Note: καί 'and' joins καλή and εὐειδής; Fowler puts a comma, “beautiful, fair”.", rec="Yes."),
 dict(id="r19", g="C", t="προσελθοῦσα “came to … and”",
      p=[(["44a10.4"], {444: (L, L), 445: (L, L), 447: (L, LO)})],
      now="“and” Literal on the participle.",
      change="“and” Loose: the participle becomes a finite verb joined by “and” to “called”.", rec="Loose."),
 dict(id="r20", g="C", t="Ἐδόκει μοι: who gets “I”",
      p=[(["44a10.0", "44a10.2"], {433: (L, L), 434: (LO, LO), 446: (L, L)})],
      now="Ἐδόκει “I” Literal, “dreamed” Loose; μοι “me” (“came to me”). Elsewhere μοι with δοκεῖ takes “I” (43d2, 44b4).",
      change="None proposed: here μοι serves προσελθοῦσα in Fowler, and “I” has to go somewhere. Asked only for consistency.",
      rec="Keep.", opts=["Keep as it is", "Change (note how)"]),
 dict(id="r21", g="C", t="ὡς ἐμοὶ δοκῶ: “I” on ἐμοί or δοκῶ",
      p=[(["43c7.5", "43c7.6", "43c7.7"], {250: (L, "to δοκῶ"), 251: (L, L)})],
      now="ἐμοί “I”, δοκῶ “think”. δοκῶ is first person, so its ending gives “I”; elsewhere first-person verbs take their “I” (ἤγειρον 43b6).",
      change="“I” to δοκῶ, Literal; ἐμοί gets no English, covered by the phrase note.", rec="Yes."),
 dict(id="r22", g="C", t="Ἐπιεικῶς πάλαι “Some little time ago”",
      p=[(["43a10.0", "43a10.1"], {68: (LO, "L on πάλαι"), 69: (LO, LO), 70: (L, L), 71: (L, L)}), (["43a9.4"], {65: (L, L), 66: (L, L), 67: (L, L)})],
      now="“Some little” Loose on Ἐπιεικῶς, “time ago” on πάλαι. At 43a9 πάλαι is “some time ago”.",
      change="“Some” to πάλαι, Literal; “little” stays Loose on Ἐπιεικῶς 'fairly'.", rec="Yes."),
 dict(id="r23", g="C", t="ταύτῃ “this”",
      p=[(["43d7.6"], {332: (L, LO)})],
      now="Literal. ταύτῃ is 'in this way'; Fowler makes it the subject, “If this is the will”.",
      change="Loose.", rec="Loose."),
 dict(id="r24", g="C", t="τῆς νυκτός “in the course of”",
      p=[(["44a7.3"], {412: (LO, L), 413: (LO, L), 414: (LO, L), 415: (LO, L), 417: (L, L)})],
      now="“in the course of” Loose.",
      change="Literal: the usual English for a genitive of time (Smyth 1444 'within which').", rec="Literal."),
 dict(id="r25", g="C", t="ἐπιλύεται “does … prevent”",
      p=[(["43c2.5"], {201: (L, LO), 206: (LO, LO)})],
      now="“does” Literal, “prevent” Loose.",
      change="“does” Loose with the verb: it carries the tense of a recasting ('releases' → “does not prevent”).", rec="Loose."),
]


def unit_of(t):
    for u in GOLD["units"]:
        if t in u["g"]:
            return u
    raise SystemExit(f"{t}: no unit")


def call(toks, i):
    for t in toks:
        u = unit_of(t)
        for k, lab in (("lit", L), ("loose", LO), ("sup", S)):
            if i in u[k]:
                return lab
    return N


def passage(toks, marks, center=None):
    form = dict(c["greek"])
    for t in toks:
        if t not in form: raise SystemExit(f"no token {t}")
    lines = sorted({t.split(".")[0] for t in toks}, key=lambda l: [x for x, _ in c["greek"]].index(l + ".0") if l + ".0" in form else 0)
    g = []
    for l in lines:
        txt, pos, h = c["lines"][l], 0, []
        for t, w in c["greek"]:
            if not t.startswith(l + "."): continue
            o = c["offs"][t]
            h.append(["", txt[pos:o]]); h.append(["m" if t in toks else "", w]); pos = o + len(w)
        h.append(["", txt[pos:]]); g.append([l, h])
    W = c["words"]
    idx = [int(i) for i in marks] or [center]
    lo, hi = max(0, min(idx) - 9), min(len(W), max(idx) + 10)
    for i, (now, _) in marks.items():
        got = call(toks, i)
        if got != now: raise SystemExit(f"word {i} \"{W[i]}\" on {toks}: rows have {got}, spec says {now}")
    return dict(ref="Crito " + ", ".join(lines), greek=g, eng=[[W[i], marks.get(i)] for i in range(lo, hi)], pre=lo > 0, post=hi < len(W))


out = []
for d in D:
    x = dict(d, gram="", table="")
    x["p"] = [passage(*p) for p in d["p"]]
    x.setdefault("opts", ["Yes", "No"])
    out.append(x)
t = (HERE / "decisions.template.html").read_text()
REPL = [
 ("<title>Table decisions</title>", "<title>Crito review</title>"),
 ('content="Twenty-two decisions on a Greek–English alignment guide for Plato, each explained with its passage: the Greek and H. N. Fowler\'s English with the words in question marked, the current Literal, Loose or Supplied call, what Smyth and the Cambridge Grammar say, what would change, and a recommendation. The reader picks an answer and adds a note for each, and the answers are saved."',
  'content="Twenty-five items from a review of a hand-made Greek–English word alignment of Plato\'s Crito 43a–44b (Fowler\'s translation), each with its passage, the current Literal, Loose or Supplied call, the proposed one and a recommendation. The reader rules on each, and the answers are saved."'),
 (" <h1>Table decisions</h1>\n <p>Twenty-two questions from the draft construction table, each with its passage. Where your ruling or row and the grammar disagree, the table follows the grammar until you decide. Pick an answer for each; add a note if you want. Answers save as you go and I read them from here.</p>",
  " <h1>Crito review</h1>\n <p>Twenty-five items from the review of your Crito rows (43a1–44b4). Nothing is written to your rows until you rule here. Answers save as you go and I read them from here.</p>"),
 ("const GROUPS={A:[\"The grammar lists the rendering; your row has it Loose or Supplied\",\"Under your Literal test each of these would become Literal.\"],\n  B:[\"Judgment calls\",\"The grammar alone doesn't settle these, or they involve a choice between two rules.\"],\n  C:[\"Your saved rows\",\"A data fix that writes to your rows, so it needs your yes.\"]};",
  "const GROUPS={A:[\"Against your own rulings\",\"A row that breaks a ruling you made, or English with no home.\"],\n  B:[\"Missing notes\",\"Supplied with no note, or Greek with no English and no note.\"],\n  C:[\"Questions\",\"Calls where your rows are inconsistent or a rule could go either way.\"]};"),
 ('if(d.g==="A")html+=`<div class="bulk"><button id="all-a" type="button">Follow the grammar on all of A not yet answered</button></div>`', 'if(d.g!=="C")html+=`<div class="bulk"><button class="all" data-g="${d.g}" type="button">Yes to all of ${d.g} not yet answered</button></div>`'),
 ('if(e.target.id==="all-a"){D.filter(d=>d.g==="A"&&', 'const ab=e.target.closest("button.all");if(ab){D.filter(d=>d.g===ab.dataset.g&&'),
 ("<dl><dt>Now</dt><dd>${esc(d.now)}</dd><dt>The grammar</dt><dd>${esc(d.gram)}</dd><dt>What changes</dt>", "<dl><dt>Now</dt><dd>${esc(d.now)}</dd><dt>Proposed</dt>"),
 ("Sources: Smyth, <i>Greek Grammar</i> (1920); van Emde Boas et al., <i>Cambridge Grammar of Classical Greek</i> (2019); Goodwin, <i>Moods and Tenses</i>. Passages from the reader's Apology and Euthyphro, Fowler's translation (1914). Full entries in CONSTRUCTION-TABLE.md.",
  "Crito 43a1–44b4, Fowler's translation (1914). Calls from your rows as of 2026-12-20. Full list in review-john-cr43.md."),
]
for a, b in REPL:
    if a not in t: raise SystemExit(f"template text not found: {a[:60]}")
    t = t.replace(a, b)
t = t.replace("<span class=\"tid\">${esc(d.table)}</span>", "")
(HERE / "review-cr43.html").write_text(t.replace("/*DATA*/null", json.dumps(out, ensure_ascii=False).replace("<", "\\u003c")))
print(f"review-cr43.html: {len(out)} items")
