"""Check an aligner's output against the rules a program can test (guide Step 3).

    python3 -I check_align.py eu10 out6-eu10-claude-opus-5-5.json
    python3 -I check_align.py ap17 john-ap17.json --quiet      # counts only

No model cost. Each flag is (code, where, message). Codes:
  greek-missing   a Greek token in no unit
  greek-twice     a Greek token in two units
  greek-unknown   a unit names a token not in the cut
  eng-twice       an English word in two places (one English word, one unit: John 2026-12-15)
  eng-missing     an English word in no unit and not in "free"
  eng-unknown     an English index outside the cut
  silent          a unit with no English and no note
  sup-no-note     a unit with Supplied English and no note (Supplied always gets a note: Step 0)
  free-no-note    a "free" stretch with no note
  phrase-unknown  a phrase names a token not in the cut
  phrase-split    a phrase takes part of a unit (it must group whole units)
  phrase-small    a phrase of one unit with no English of its own (it groups nothing)
  ara-english     ἆρα with English of its own (John 2026-12-15: a note, no English)
  o-english       ὦ with English of its own (it goes with its vocative; Fowler has no "O")
  note-greek-quoted   Greek inside quotes in a note (house style: Greek bare)
  note-smyth      a Smyth citation not written (Smyth N)
  note-tag        a note of three words or fewer (a bare tag, not a sentence)

Stops with an error when it examined nothing (no units, or a cut with no tokens),
so a broken input cannot pass as clean.
"""
import json, re, sys, unicodedata
from pathlib import Path

HERE = Path(__file__).parent
GREEK = re.compile(r"[Ͱ-Ͽἀ-῿]")


def bare(w):
    """Greek word without accents or breathings, lower case."""
    return "".join(c for c in unicodedata.normalize("NFD", w) if not unicodedata.combining(c)).lower()


def note_flags(where, why):
    out = []
    if not why:
        return out
    for q in re.findall(r"[\"“”]([^\"“”]*)[\"“”]", why):
        if GREEK.search(q):
            out.append(("note-greek-quoted", where, f"Greek in double quotes: \"{q}\""))
    for m in re.finditer(r"\bSmyth\b[^)]{0,12}", why):
        if not re.match(r"Smyth \d+[a-z]?(?:[–-]\d+)?", m.group()):
            out.append(("note-smyth", where, f"citation \"{m.group().strip()}\": write (Smyth N)"))
    if len(why.split()) <= 3:
        out.append(("note-tag", where, f"bare tag: \"{why}\""))
    return out


def check(cut, al):
    toks = dict(cut["greek"])
    nwords = len(cut["words"])
    units, free, phrases = al.get("units") or [], al.get("free") or [], al.get("phrases") or []
    noted = {t for ph in phrases if (ph.get("why") or "").strip() for t in ph.get("g", [])}  # a wordless unit in a phrase with a note is explained
    if not toks or not nwords:
        raise SystemExit("check_align: the cut has no Greek tokens or no English words; nothing examined")
    if not units:
        raise SystemExit("check_align: the alignment has no units; nothing examined")
    flags, gseen, eseen = [], {}, {}
    for n, u in enumerate(units):
        where = "+".join(u["g"]) or f"unit {n}"
        for t in u["g"]:
            if t not in toks:
                flags.append(("greek-unknown", where, f"{t} is not in the cut"))
            elif t in gseen:
                flags.append(("greek-twice", t, f"{toks[t]} in {gseen[t]} and {where}"))
            else:
                gseen[t] = where
        eng = u.get("lit", []) + u.get("loose", []) + u.get("sup", [])
        for i in eng:
            if not 0 <= i < nwords:
                flags.append(("eng-unknown", where, f"English index {i}"))
            elif i in eseen:
                flags.append(("eng-twice", f"word {i}", f"\"{cut['words'][i]}\" in {eseen[i]} and {where}"))
            else:
                eseen[i] = where
        why = (u.get("why") or "").strip()
        if not eng and not why and not set(u["g"]) <= noted:
            flags.append(("silent", where, f"{' '.join(toks.get(t, t) for t in u['g'])}: no English and no note"))
        if u.get("sup") and not why:
            flags.append(("sup-no-note", where, "Supplied " + " ".join(f"\"{cut['words'][i]}\"" for i in u["sup"] if 0 <= i < nwords)))
        forms = [bare(toks.get(t, "")) for t in u["g"]]
        # ἆρα (circumflex: the question particle), not ἄρα 'then', which can have English
        if eng and len(u["g"]) == 1 and forms[0] == "αρα" and "\u0342" in unicodedata.normalize("NFD", toks.get(u["g"][0], "")):
            flags.append(("ara-english", where, "ἆρα has English"))
        own = u.get("lit", []) + u.get("loose", [])
        # the interjection ὦ (smooth breathing, no iota subscript), not the relative ᾧ or ᾗ-type forms
        is_o = lambda t: bare(t) == "ω" and not {"\u0314", "\u0345"} & set(unicodedata.normalize("NFD", t))
        if own and u["g"] and all(is_o(toks.get(t, "")) for t in u["g"]):
            flags.append(("o-english", where, "ὦ alone has English"))
        flags += note_flags(where, why)
    unit_of = {t: n for n, u in enumerate(units) for t in u["g"]}
    for ph in phrases:
        where = "phrase:" + "+".join(ph.get("g", []))
        g = ph.get("g", [])
        for t in g:
            if t not in toks:
                flags.append(("phrase-unknown", where, f"{t} is not in the cut"))
        us = {unit_of[t] for t in g if t in unit_of}
        if any(set(units[n]["g"]) - set(g) for n in us):
            flags.append(("phrase-split", where, "takes part of a unit"))
        peng = ph.get("lit", []) + ph.get("loose", []) + ph.get("sup", [])
        if len(us) < 2 and not peng:
            flags.append(("phrase-small", where, "one unit and no English of its own"))
        for i in peng:
            if not 0 <= i < nwords:
                flags.append(("eng-unknown", where, f"English index {i}"))
            elif i in eseen:
                flags.append(("eng-twice", f"word {i}", f"\"{cut['words'][i]}\" in {eseen[i]} and {where}"))
            else:
                eseen[i] = where
        if ph.get("sup") and not (ph.get("why") or "").strip():
            flags.append(("sup-no-note", where, "Supplied with no note"))
        flags += note_flags(where, (ph.get("why") or "").strip())
    for f in free:
        where = "free:" + "+".join(map(str, f.get("e", [])))
        for i in f.get("e", []):
            if i in eseen:
                flags.append(("eng-twice", f"word {i}", f"\"{cut['words'][i]}\" in {eseen[i]} and {where}"))
            else:
                eseen[i] = where
        if not (f.get("why") or "").strip():
            flags.append(("free-no-note", where, "no note"))
        flags += note_flags(where, (f.get("why") or "").strip())
    for t in toks:
        if t not in gseen:
            flags.append(("greek-missing", t, toks[t]))
    for i in range(nwords):
        if i not in eseen:
            flags.append(("eng-missing", f"word {i}", f"\"{cut['words'][i]}\""))
    return flags, len(units), len(toks), nwords


def main(a):
    if len(a) < 2:
        sys.exit(__doc__)
    cut = json.loads((HERE / f"{a[0]}.json").read_text())
    al = json.loads((HERE / a[1]).read_text())
    flags, nu, nt, nw = check(cut, al)
    print(f"{a[1]} on {a[0]}: {nu} units, {nt} Greek tokens, {nw} English words examined; {len(flags)} flags")
    counts = {}
    for c, _, _ in flags:
        counts[c] = counts.get(c, 0) + 1
    for c in sorted(counts):
        print(f"  {c}: {counts[c]}")
    if "--quiet" not in a:
        for c, w, m in flags:
            print(f"{c}\t{w}\t{m}")


if __name__ == "__main__":
    main(sys.argv[1:])
