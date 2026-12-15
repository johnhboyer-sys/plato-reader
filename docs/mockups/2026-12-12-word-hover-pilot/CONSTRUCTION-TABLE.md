# Construction table (draft)

For the word-hover aligners. Call: **L** Literal, **Lo** Loose, **S** Supplied. Phrase: the words are grouped and each keeps its own English. Sections: Smyth (S), Cambridge Grammar (CGCG), Goodwin, *Moods and Tenses* (GMT). Built by `merge_table.py` from `table-nominal.json` and `table-verbal.json`; edit those, not this.

## Article

**Article rendered "the"** `art-the` · phrase  
τὸν τρόπον τῆς λέξεως "the manner of my speech" (Apology 18a2): “the” L. (S 1118, 1120; CGCG 28.1, 28.4)  
Links: Article and noun are one phrase (v6p unit rule 1). Article → "the"; noun → its noun. Words standing between them (particles, a genitive) keep their own links.
  
John: v6p unit rule 1: an article is one unit with its noun, adjective or participle.
  
Check: An article's own English is only "the", "a", a possessive, a pronoun ("he", "this", "the one"), the head of a relative ("that which", "the one who", "those who", "what"), a generic noun ("thing", "men"), a case preposition, or nothing.

**Article with no English: abstract nouns, classes, proper names; generic article** `art-no-english` · phrase  
τὸν νοῦν προσέχειν "pay attention" (Apology 18a4); τὸν Ὅμηρον "Homer" (Ion 530d7); τὸν ῥαψῳδόν "the rhapsode", generic (Ion 530c3): “attention (article unrendered)” L; “Homer (article unrendered)” L; “the rhapsode / a rhapsode (generic)” L. (S 1122, 1131, 1132, 1136; CGCG 28.6, 28.7)  
Links: The article gets no English; the phrase's English rests on the noun. A generic article may take "the" or "a" (Smyth 1122 'the (a) soldier'; CGCG 28.6 'An informant').
  
Check: An article with no English needs no note when another word of its phrase has English.

**Article rendered as a possessive ("my", "his", "your")** `art-possessive` · phrase  
τὸν τρόπον τῆς λέξεως "the manner of my speech" (Apology 18a2): “my” L. (S 1121; CGCG 28.4, 29.24)  
Links: Article → the possessive; noun → its noun; "of" → the genitive (case-gen-of).
  
John: v6p rule 1: an article rendered as a possessive is Literal (τῶν πρακτῶν "our actions").
  
Check: A possessive (my, his, her, its, our, your, their) in a Literal list needs an article, a possessive (ἐμός, σός, ἡμέτερος, ὑμέτερος), or a genitive pronoun (μου, σου, αὐτοῦ, ἑαυτοῦ, ἐμαυτοῦ) in its unit; otherwise flag.

**Article as pronoun: ὁ μὲν … ὁ δέ, ὁ δέ, καὶ ὅς, ἦ δ' ὅς** `art-pron` · phrase · hard  
ἦ δ' ὅς "said he" (Republic 327c; Smyth 1113); τὸ δ' οὐκ ἔστι τοιοῦτον "whereas this is not so" (Apology 37a; Smyth 1112): “he, she, this” L; “the one … the other” L; “some … others” L; “the former … the latter” L; “partly … partly (τὸ μὲν … τὸ δέ)” L. (S 1106, 1107, 1112, 1113; CGCG 28.26, 28.27, 28.28, 28.29)  
Links: ὁ μὲν … ὁ δέ: each article → "the one" / "the other" (or "some" / "others"); μέν … δέ join as correlatives and take "and" or "but" if the English has one. ὁ δέ: article → "he"/"she"/"this", δέ → "and"/"but". ἦ δ' ὅς: ἦ → "said", ὅς → "he".
  
Check: An article followed by μέν or δέ and no noun, adjective or participle of its own is a pronoun: its English is never "the".

**Article + adjective as a noun** `art-subst-adj` · phrase · hard  
τὸ ὅσιον "that which is holy" (Euthyphro 10a2): “the holy” L; “holiness” L; “the holy thing” L; “that which is holy” L; “what is holy” L. (S 1021, 1023, 1153; CGCG 28.23, 28.24, 28.25)  
Links: Article → "the", "that which", "what", "the thing", "the man", or nothing (abstract noun "holiness"); adjective → the adjective or abstract noun, with the "is" of the relative clause.
  
John: 2026-12-15 (his item 10 withdrawn): "which is" Loose with an adjective (τὸ ὅσιον "that which is holy"), Literal with a participle.
  
Check: If John agrees: "which"/"that"/"who" + "is"/"are" in an article + adjective phrase is never Loose.
  
**For John:** Ruling: "which is" Loose with an adjective. Grammar: CGCG 28.24 n.1, 'In translation, a relative clause often conveys such senses well: e.g. τὰ ἀγαθά the things that are good, οἱ σοφοί men who are wise'; CGCG 28.24 also gives τὸ ἀγαθόν 'the good thing, goodness'. Under the Literal test "that which is holy" is a listed rendering, so "which is" is Literal, as with the participle. Question: make it Literal? It would change Euthyphro 10a2.2+3, 10d1.4–6, 10d12.2+3, 10d13.0+1, and "is" at 10e5.0+3.

**Article + participle as a noun (the article's rendering; the participle itself is in the verb table)** `art-subst-ptcp` · phrase · hard  
τὸ φερόμενον "a thing which is carried" (Euthyphro 10b1); τὸν τἀληθῆ λέγοντα "him who speaks the truth" (Apology 17b4): “that which is carried” L; “the thing carried” L; “a thing which is carried” L; “him who speaks” L; “the speaker / the victors (a noun for the whole)” L. (S 1124, 1153, 2050, 2052; CGCG 28.25, 52.46)  
Links: Article → "that which", "the one who", "him who", "those who", "the thing", "a thing which" or "the"; participle → its verb with its auxiliaries ("is carried"). A single English noun for the whole ("the victors", "the audience") is Literal for the phrase.
  
John: 2026-12-15: "which is" Literal with a participle (τὸ φερόμενον "which is carried"). His Euthyphro rows have "a thing" Loose: 10a11.0+1, 10b1.4+5, 10b4.1+2, 10b4.7+8.
  
Check: In an article + participle phrase, "that which", "the one who", "he/him who", "those who", "what" and "thing(s)" are never Supplied.
  
**For John:** Ruling (rows): "a thing" Loose. Grammar: Smyth 2050a, 'Substantives or relative clauses must often be used to translate such participles'; Smyth 1023, the neuter is used 'when the substantive idea is thing in general'; CGCG 28.24 τὸ ἀγαθόν 'the good thing'; CGCG 28.25 τὰ γενόμενα 'the things which have happened'. "a thing which is carried" is a listed rendering, so "a thing" is Literal for the article. Question: make it Literal in these rows?

**Articular infinitive (the article's rendering)** `art-subst-inf` · phrase · hard  
αὐτῷ τούτῳ τῷ φιλεῖσθαι "by reason of this love" (Euthyphro 10e6); τὸ … μὴ αἰσχυνθῆναι "that they are not ashamed" (Apology 17b1): “being loved / to be loved” L; “by being loved (τῷ)” L; “of doing (τοῦ)” L; “the fact that … / that …” L. (S 1153, 2025, 2026, 2031, 2034; CGCG 28.25, 51.38)  
Links: Article → nothing, the preposition its case gives (τοῦ "of", τῷ "by"/"for"), or "the fact that"/"that" when the English makes a clause; infinitive → its verb. A preposition before the article (διὰ τό …) makes a preposition phrase.
  
John: 2026-12-14 (HANDOFF): the articular τὸ … αἰσχυνθῆναι at Apology 17b1 is outside the infinitive-"that" ruling and keeps "that" Loose until he rules; his row has "that they" Loose.
  
**For John:** Ruling pending; row has "that" Loose. Grammar: Smyth 2031 renders the articular infinitive τὸ Πελοποννησίους αὐτοῖς μὴ βοηθῆσαι 'the fact that the Peloponnesians did not come to their assistance'; Smyth 2026 τὸ ποιεῖν 'making or to make', τῷ ποιεῖν 'for making, by making'; CGCG 51.38 n.1 'often best translated … by a gerund', with other renderings in its examples. A "that" clause is in the range, so "that" is Literal for the article; the subject "they" stays Loose (v6p rule 2). Question: make "that" Literal at 17b1?

**Article + adverb or preposition phrase as a noun or adjective** `art-subst-other` · phrase  
τὰ νῦν "now" (Ion 530a1); τὸ ἐναντίον "on the contrary" (Euthyphro 10b8); τῆς ἐνθάδε λέξεως "the manner of speech here" (Apology 17d3); οἱ ἐπὶ τῶν πραγμάτων "those in power" (Smyth 1153c): “now” L; “on the contrary” L; “here” L; “those in power / the government” L. (S 1153, 1611; CGCG 28.25)  
Links: Article → "the", "those", "the men", or nothing when the phrase works as an adverb (τὰ νῦν "now"); adverb or preposition phrase → its own English. In τὸ ἐναντίον "on the contrary", "on" renders the adverbial accusative and is Literal.
  
John: Rows: Euthyphro 10b8 τὸ ἐναντίον "on the contrary" Literal; Apology 17d3 ἐνθάδε "here" Literal.

**Article + genitive as a noun (οἱ τούτων, τὰ τῆς πόλεως)** `art-subst-gen` · phrase  
ὥσπερ οἱ τούτων "as theirs are" (Apology 17b9): “theirs” L; “those of these men” L; “the affairs of the city” L; “the condition of the soldiers (Smyth 1153d)” L. (S 1153, 1302; CGCG 28.25)  
Links: Article → "those", "the men", "the affairs", or a possessive pronoun that takes both words ("theirs"); genitive → "of" + its noun. A verb English adds ("are") is Supplied with a note.
  
John: Row: Apology 17b9 οἱ τούτων "theirs" Literal, "are" Supplied.

**Crasis of the article (or ὦ, καί) with the next word** `art-crasis`  
τἀληθῆ "the truth" (Apology 17b5); ταὐτά "the same" (Ion 531a5); ὠγαθέ "my friend" (Euthyphro 10a1): “the truth” L; “the same” L; “my friend” L; “and I (κἀγώ)” L. (S 62, 68; CGCG 1.43, 1.45)  
Links: One token, two words: the English for both ("the" + noun; "my" + the address; "and" + "I") is Literal for the token.
  
John: 2026-12-14: τἀληθῆ is crasis and keeps "the" Literal.
  
Check: A token with the article in crasis (τἀ-, ταὐ-, τοὐ-, τἆ-, ἁ-, ὡ-, αὑτ- for ὁ αὐτ-) counts as having an article in the "the" check.

**English "the" with no Greek article** `art-the-no-greek` · hard  
ἐν ἀγορᾷ "in the market place" (Apology 17c8); ἀναισχυντότατον "the most shameless" (Apology 17b3): “the, where the Greek noun is definite without the article (preposition phrases, ἀγορά, θεοί, a predicate noun, a superlative with a genitive)” L; “the, where the Greek noun is indefinite or generic” Lo. (S 1085, 1126, 1128, 1129, 1141, 1150; CGCG 28.1, 28.2)  
Links: "the" goes to the noun's unit, or to the preposition phrase it stands in.
  
John: 2026-12-14 (v6p rule 1): an English "the" with no Greek article behind it is Loose (ἀναισχυντότατον "the most shameless"; ἐν ἀγορᾷ "in the market place").
  
Check: "the" in a Literal list on a unit with no article and no crasis goes to the judge.
  
**For John:** Ruling: always Loose. Grammar: Smyth 1128, 'The article is very often omitted in phrases containing a preposition: ἐν ἀρχῇ τοῦ λόγου in the beginning of the speech'; 1141 lists ἀγορά 'market-place' among words used of definite places without the article; 1129 θεός; 1150 'A predicate noun has no article'; 1085 a superlative with a genitive of the class (αὐτῶν at 17b3) is the relative superlative, 'the wisest'. There the Greek noun is definite and "the" is a listed rendering, so Literal. CGCG 28.2: in prose the lack of an article is 'normally significant', so elsewhere the ruling stands. His own row ὑπὸ θεῶν πάντων "by all the gods" (Euthyphro 10d2) has "the" Literal. Question: keep "the" Loose everywhere, or Literal where the grammar says Greek drops the article on a definite noun?

## Adjectives

**Adjective or participle as a noun without the article; the English noun added to a substantive form** `adj-subst-noart` · hard  
εἰκῇ λεγόμενα "things said at random" (Apology 17c2); δίκαιον "a fair one" (Apology 18a2); φερόμενόν ἐστιν "it is a carried thing" (Euthyphro 10b10); τὰ πρότερα "the former ones" (Euthyphro 10c9): “things (said)” L; “a (carried) thing” L; “a (fair) one” L; “(the former) ones” L; “a specific noun from context: "case", "reason", "expressions", "conduct"” S. (S 1021, 1023, 1048, 1130, 2052; CGCG 28.24, 52.46)  
Links: A generic noun English needs to make the form a noun ("thing(s)", "one(s)", "something", "man", "men", "people") goes to the adjective or participle (or its article, if it has one). A specific noun taken from context is Supplied, with a note naming what it stands for.
  
John: Rows: Apology 17c2.1 λεγόμενα "things" Supplied; 18a2.1 δίκαιον "a one" Supplied; Euthyphro 10c9.6 τὰ πρότερα "ones" Supplied; "a thing" Loose on anarthrous participles 10b2.0, 10b7.3, 10b8.7, 10b9.1, 10b10.2, 10b10.5, 10b11.2, 10c3.4, 10c4.1, 10c10.1, 10c11.1; 10c6.7 "a thing" Supplied for ἐστιν. Context nouns Supplied: "case" 10c9.1, "reason" 10b2.3, "expressions" 10a7.5, "conduct" Apology 17b3.
  
Check: "thing(s)", "one(s)", "something" linked to an adjective, participle or neuter pronoun are never Supplied; any other English noun with no Greek noun behind it is Supplied and has a note.
  
**For John:** Ruling: generic nouns Supplied or Loose. Grammar: Smyth 1130, 'Adjectives and participles used substantively have no article when the reference is general'; 1048 καλὸν εἰρήνη 'peace is a fine thing'; 2052a 'any one who injures us'; CGCG 28.24 τὰ ἀγαθά 'good things'; CGCG 52.46 οἱ ἀπόντες 'the absent ones'. "things", "a thing" and "ones" are listed renderings, so Literal; context nouns are not listed and stay Supplied. At 10c6 "a thing" would then go to γιγνόμενον (as at 10c3.4), not to ἐστιν. Question: make the generic nouns Literal?

**Attributive and predicate position: πᾶς, μέσος, μόνος, a predicate adjective** `adj-position` · phrase · hard  
πᾶσαν τὴν ἀλήθειαν "nothing but the truth" (Apology 17b8); πάντα τὰ τοιαῦτα "all such expressions" (Euthyphro 10a7): “all the truth / the whole truth (predicate position)” L; “the whole, in all (attributive position)” L; “every (singular, no article)” L; “nothing but the truth (πᾶς with the article)” Lo; “the middle of the market (ἐν μέσῃ τῇ ἀγορᾷ)” L; “with his head bare / when it was cold (predicate adjective)” L. (S 1168, 1173, 1174; CGCG 28.11, 28.12, 28.20, 28.22, 29.45)  
Links: πᾶς → "all"/"whole"/"every"; article → "the" or nothing; noun → noun. A predicate-position adjective may become an English clause; the clause's "when … was" goes to the adjective. Smyth 1174 N.1 gives "nothing but" only for πᾶς without the article, so the ruling below agrees with the grammar.
  
John: Row: Apology 17b8 πᾶσαν "nothing but" Loose.

**Superlative: relative, absolute, ὡς/ὅτι + superlative** `adj-superl`  
τῷ ἀρίστῳ καὶ θειοτάτῳ τῶν ποιητῶν "the best and divinest poet of all" (Ion 530b10); ὡς καλλίστοις "as handsome as possible" (Ion 530b7): “best, divinest, most …” L; “very … (no article, no genitive)” L; “as … as possible (ὡς/ὅτι)” L; “of all (for τῶν ποιητῶν 'of the poets')” Lo. (S 1085, 1086, 1315, 1434; CGCG 32.9)  
Links: Superlative → "-est"/"most"/"very". ὡς or ὅτι + superlative is one phrase, "as … as possible". The genitive of the class takes "of" (case-gen-part).

## Pronouns

**Subject pronoun: from the verb ending, or written out (ἐγώ, σύ, ἡμεῖς, ὑμεῖς)** `pron-subject` · hard  
οὐκ οἶδα "I do not know" (Apology 17a2); ἐγὼ … ἐπελαθόμην "I … forgot" (Apology 17a2–3): “I, we, you, he, it, they (finite verb, no pronoun written)” L; “a named subject for the ending ("the Good is")” Lo; “a pronoun subject for a participle or infinitive” Lo. (S 1190, 1191; CGCG 29.1, 29.5)  
Links: With no Greek pronoun, the English pronoun goes to the finite verb. With ἐγώ/σύ/ἡμεῖς/ὑμεῖς (or αὐτός) written, it goes to that word, and the verb takes only its own English. The emphasis of a written pronoun has no English and needs no note. One English subject for two verbs goes to the first (change 12).
  
John: v6p rule 2 (2026-12-14, ὄντος "I was" at Apology 17b1: "I" Loose): only a finite verb's ending makes a pronoun Literal; a named subject is Loose. Change 12 (2026-12-15): one subject for two verbs, first verb only.
  
Check: A subject pronoun in a participle's or infinitive's Literal list goes to the judge; a pronoun on a verb whose clause has ἐγώ/σύ/ἡμεῖς/ὑμεῖς is flagged.
  
**For John:** Inside the prompt, not with a grammar: v6p rule 2a's example χρώμενοι "since they use" → all Literal makes "they" Literal for a participle; rule 2 makes "I" Loose for ὄντος. Smyth 2054a says a circumstantial participle 'may often be rendered by … a separate finite verb', which needs an English subject. Question (shared with the verb table): is a participle's English subject Loose, or Literal when the participle is rendered as a clause?

**Unemphatic personal pronoun: μου, μοι, με, σε; αὐτοῦ, αὐτῷ, αὐτόν 'him, it, them'; an object the Greek leaves out** `pron-oblique` · hard  
συνεγιγνώσκετε … ἄν μοι "you would pardon me" (Apology 17d4–5); ἀκηκόασι "have heard me" (Apology 17c9): “me, him, it, them” L; “an object pronoun with no Greek word ("heard me")” S. (S 1212, 1214; CGCG 29.1, 29.7)  
Links: Pronoun → pronoun, with the preposition its case needs ("to me", "from me"). An object pronoun the Greek leaves out goes to the verb.
  
John: Row: Apology 17c9 ἀκηκόασι "have heard", "me" Supplied.
  
**For John:** Ruling (row): an object pronoun with no Greek word is Supplied. Grammar: Smyth 1214, 'an oblique case of αὐτός is often suppressed where English employs the pronoun of the third person' (ἀπέπεμπε 'he dismissed them'). That lists the pronoun as a standard rendering, which would make it Literal for the verb, like the subject from the ending. But step 0 defines Supplied as content added from context, and who is heard comes from context. Question: is an object pronoun the Greek leaves understood Literal for the verb, or Supplied?

**Reflexive (ἐμαυτοῦ, σεαυτοῦ, ἑαυτοῦ) and reciprocal (ἀλλήλων)** `pron-reflexive`  
ἐμαυτοῦ ἐπελαθόμην "forgot my own identity" (Apology 17a3); ἕτερα ἀλλήλων "differ one from the other" (Euthyphro 10a8): “myself, my own” L; “identity (a noun English adds)” Lo; “each other, one another, one … the other” L. (S 1199, 1218, 1228, 1277; CGCG 29.14, 29.20, 29.26)  
Links: Reflexive → "myself"/"my own"; a noun English adds to spell it out is Loose for it. ἀλλήλων → "each other"/"one another"/"one … the other", with the preposition its case needs ("from"). A plural reflexive used reciprocally (σφίσιν αὐτοῖς) may also be "each other".
  
John: 2026-12-14 (v6p change 5): "identity" Loose for ἐμαυτοῦ. Row: Euthyphro 10a8 ἀλλήλων "one from the other" Literal.

**Possessive adjective (ἐμός, σός, ἡμέτερος, ὑμέτερος) and genitive of a personal pronoun** `pron-possessive` · phrase  
ὑπὸ τῶν ἐμῶν κατηγόρων "by my accusers" (Apology 17a1); ὡς ὁ σὸς λόγος "according to what you said" (Euthyphro 10d2): “my, your, our” L; “a … of mine (no article)” L; “you said (for ὁ σὸς λόγος 'your account')” Lo. (S 1182, 1183, 1196, 1199; CGCG 28.18)  
Links: Possessive → "my"/"your"; the article before it has no English and needs no note. When the English turns the noun phrase into a clause ("what you said"), the possessive's "you" and the noun's "what … said" are Loose.
  
John: Rows: Apology 17a1 "by my accusers"; Euthyphro 10d2 ὁ λόγος "what … said" Loose, σός "you" Loose.

**Demonstrative with article and noun (οὗτος, ὅδε, ἐκεῖνος)** `pron-dem-attr` · phrase · hard  
ἐν ἐκείνῃ τῇ φωνῇ "in that dialect" (Apology 17d5); τῇδε τῇ ἡλικίᾳ "for one of my age" (Apology 17c4): “this, that, these, those” L; “my (for ὅδε of the speaker)” L. (S 1176, 1178, 1240, 1241, 1242; CGCG 28.17, 29.27, 29.30)  
Links: Demonstrative → "this"/"that"; article → nothing; noun → noun. A second "that" English repeats for a second noun ("that dialect and that manner") is Supplied with a note.
  
John: Rows: Apology 17c4 τῇδε τῇ ἡλικίᾳ "for my age" Literal, "one of" Loose; 17d5 the second "that" Supplied (2026-12-14).
  
Check: A demonstrative's own English is "this", "that", "these", "those", "such", "so", or a pronoun; the article in its phrase has none.
  
**For John:** Ruling (row): "my" Literal for τῇδε. Grammar: Smyth 1242 gives ὅδε for ἐγώ and for the first-person possessive ('these my words') only 'in poetry'; Smyth 1241, ὅδε points to what is near the speaker. In prose the sense is 'this age (of mine)', so "my" may be outside the listed range. Question: "my" Literal or Loose?

**Demonstrative standing alone: 'this', 'these things', 'as follows', or subject with a predicate noun** `pron-dem-alone`  
βούλομαι δὲ τόδε "I am trying to say this" (Euthyphro 10c1); αὕτη ἀρετή "that is the virtue" (Apology 18a5); καὶ τοῦτο "this case" (Euthyphro 10c9): “this, that” L; “these things” L; “as follows (τάδε)” L; “he, she, they (οὗτος of a person)” L; “case (a noun from context)” S. (S 1178, 1238, 1247, 1253; CGCG 28.17, 29.32, 29.34)  
Links: Demonstrative → "this"/"that"/"these things". With a noun but no article, the demonstrative is subject and the noun predicate (αὕτη ἀρετή 'this is virtue'): "is" has no Greek word (sc. ἐστί) and is Supplied with a note. A τοῦτο that only anticipates what follows may have no English; its note says what it points to.
  
John: Rows: Apology 18a5 αὕτη "that" Literal, ἀρετή "virtue" with "the" Loose and "is" Supplied; Euthyphro 10c9 τοῦτο "this", "case" Supplied; Apology 17c6 τοῦτο no English, with a note.

**αὐτός: 'self', 'the same', 'him/it'** `pron-autos` · hard  
διὰ τῶν αὐτῶν λόγων "with the same words" (Apology 17c7); αὐτὸ δὲ τοῦτο σκοπεῖν "observe merely this" (Apology 18a3); αὐτῷ τούτῳ τῷ φιλεῖσθαι 'by this very being loved' (Euthyphro 10e5): “the same (after the article)” L; “himself, itself (predicate position, or nominative alone)” L; “very, just, merely, by itself, alone” L; “him, her, it, them (oblique, alone)” L. (S 1173, 1206, 1209, 1210, 1212; CGCG 28.19, 29.7, 29.9)  
Links: After the article (ὁ αὐτός) → "same", the article → "the". In predicate position or alone in the nominative → "-self", "very", "just", "merely". καὶ αὐτός is an idiom ("for my part"). Oblique αὐτοῦ etc. → "him"/"it"/"them".
  
John: Rows: Apology 18a3 αὐτό "merely" Loose; 17a2 καὶ αὐτός "for my part" Literal (idiom, 2026-12-14).
  
Check: αὐτός directly after an article is "same"; "same" on an αὐτός with no article directly before it is flagged.
  
**For John:** Ruling (row): "merely" Loose. Grammar: Smyth 1209b lists 'Just, merely: αὐτὸ τὸ δέον just what we want, αὐτὰ τάδε merely this'. That is this form, so "merely" is Literal. Question: make it Literal?

**Relative pronoun, with or without antecedent; attraction** `pron-rel` · hard  
ἃ λέγω "what I say" (Apology 17c3); τῶν πολλῶν ὧν ἐψεύσαντο "of the many lies that they told" (Apology 17a5); ὑπὸ ὧν φιλεῖται "those who love it" (Euthyphro 10c10): “who, which, that” L; “what (no antecedent)” L; “those who, the one who, he who (no antecedent)” L; “when (for ἐν ᾧ 'in which')” Lo. (S 2493, 2509, 2522, 2531; CGCG 50.1, 50.7, 50.8)  
Links: Relative → "who"/"which"/"that"/"what". With no antecedent, the English antecedent ("those", "the one", "that") goes to the relative. An attracted relative (ὧν for ἅ) takes the English its own clause needs. A preposition + relative is a phrase (prep-phrase).
  
John: Rows: Euthyphro 10c10 ὑπὸ ὧν "who" Literal, "those" Loose; Apology 17a5 ἐν ᾧ "when" Loose; 17c3 ἅ "what" Literal.
  
**For John:** Ruling (row): "those" Loose at Euthyphro 10c10. Grammar: Smyth 2509 renders an omitted antecedent ('ἐγὼ δὲ καὶ ὧν κρατῶ … but I and those whom I command'); CGCG 50.7 n.1, 'an antecedent … often needs to be supplied' in translation. So "those" is a listed rendering, Literal. At 10c10 the English also turns ὑπὸ ὧν φιλεῖται 'by whom it is loved' active, which may be why it is Loose. Question: is the English antecedent of a relative without one Literal?

**Indefinite τις** `pron-indef`  
εἴ τι γίγνεται "if anything becomes" (Euthyphro 10c1); φιλούμενόν τί ἐστιν "a thing being loved" (Euthyphro 10a10); δι' ἄλλο τι "for some other reason" (Euthyphro 10b2): “some, any, a, a certain” L; “someone, anyone, something, anything, a thing” L; “a sort of (with a noun or adjective)” L; “about (with numbers)” L; “reason (a noun from context after "some")” S. (S 1118, 1267, 1268; CGCG 29.38, 29.39, 29.40)  
Links: τις → its English. A noun English adds from context is Supplied with a note. A τις the English gives once for two Greek τις goes to the one it stands beside; the other gets a note (change 12).
  
John: Rows: Euthyphro 10a10.3 τί "a thing" Literal; 10b2.3 "reason" Supplied; 10c6 "something" to the second τι, the first τι a note ('becoming something'), 2026-12-15.
  
Check: τις parsed as indefinite is never "who"/"what"/"why"; τίς parsed as interrogative is never "some"/"any". Go by the parse, not the accent: an enclitic can take an accent from the next word (φιλούμενόν τί ἐστιν).

**Interrogative τίς, τί; ὅστις in indirect questions** `pron-interrog`  
Τί οὖν; "Why then" (Ion 530a8); Τί δὴ οὖν λέγομεν "what do you say" (Euthyphro 10d1); οὐκ οἶδ' ὅ τι λέγεις "I don't know what you mean" (Euthyphro 10a4): “who, what, which” L; “why (τί)” L; “what (ὅ τι in an indirect question)” L. (S 1263, 1265, 1610; CGCG 38.11)  
Links: τίς/τί → "who"/"what"/"why"; ὅ τι in an indirect question → "what".
  
John: Rows: Euthyphro 10a4 ὅτι "what" Literal; 10d1 Τί δή "what" Literal.

## Nouns

**English "a"/"an" with a noun that has no article** `noun-a`  
δικαστοῦ "of a judge" (Apology 18a5); μειρακίῳ "a youngster" (Apology 17c5): “a, an” L. (S 1118; CGCG 28.1)  
Links: "a"/"an" goes to the noun.
  
John: Rows: Apology "a youngster", "an orator", "of a judge" Literal.

**Dual** `noun-dual` · phrase  
τὼ ποιητὰ τούτω "these two poets" (Ion 531b5): “two” L; “both” L. (S 999; CGCG 10.1)  
Links: "two" or "both" spells out the dual ending: Literal for the noun.

**Ethnic or place adjective rendered "of" + the place** `noun-ethnic`  
ὦ ἄνδρες Ἀθηναῖοι "men of Athens" (Apology 17a1); Μητρόδωρος ὁ Λαμψακηνός "Metrodorus of Lampsacus" (Ion 530c9): “of Athens” L; “Athenians, Athenian” L. (S 1160; CGCG 26.25)  
Links: "of" + the place name are Literal for the adjective. The article before an appositive (ὁ Λαμψακηνός) has no English.
  
John: Row: Apology 17a1 Ἀθηναῖοι "of Athens" Literal.

## Cases

**Genitive rendered "of" or 's: possession, origin, subject, object** `case-gen-of` · hard  
τοῦ ποιητοῦ τῆς διανοίας "of the poet's thought" (Ion 530c3–4); δικαστοῦ "of a judge" (Apology 18a5): “of” L; “'s” L; “for, towards (objective: τοῦ ὕδατος ἐπιθυμία 'desire for water')” L; “by (subjective)” L. (S 1290, 1297, 1328, 1331; CGCG 30.28)  
Links: "of" or 's goes to the genitive word, never to the noun it depends on.
  
John: v6p rule 2a: a preposition or "of" that renders a case ending is Literal (τοῦ σώματος "of the body").
  
Check: "of" linked to a word that is not genitive in the parse is flagged, unless the word is a preposition (περί, ἐκ, ἀπό) or a verb whose noun English turns into a phrase.

**Partitive genitive (genitive of the whole)** `case-gen-part` · phrase  
ἓν … τῶν πολλῶν "one of the many" (Apology 17a5); μηδεὶς ὑμῶν "none of you" (Apology 17c3); ὑμῶν πολλοί "many of you" (Apology 17c9): “of” L; “among (οἱ ἄποροι τῶν πολιτῶν 'the needy among the citizens')” L; “one of (predicate, no part word)” L; “some of, part of (as an object)” L. (S 1306, 1307, 1310, 1312, 1319; CGCG 28.16, 30.25, 30.29)  
Links: The part word (ἕν, πολλοί, μηδείς, a superlative) and the genitive are one phrase. Part → "one"/"many"/"none"; genitive → "of"/"among" + its noun. A predicate partitive with no part word (τῶν ἑπτὰ σοφιστῶν ἐκλήθη 'was called one of the Seven') gives "one of" to the genitive.
  
John: 2026-12-15 two-level mockup: ἓν … τῶν πολλῶν is a phrase. Rows: "of the many", "none" + "of you" Literal.
  
Check: In a partitive phrase "of" goes to the genitive, not to the part word.

**Genitive with verbs: hearing, asking, emotion (cause), ruling, separation** `case-gen-verb` · hard  
μου ἀκούσεσθε "you shall hear from me" (Apology 17b7); τοῦτο ὑμῶν δέομαι "I beg you" (Apology 17c6); ἐζήλωσα ὑμᾶς … τῆς τέχνης "I have envied you … for your art" (Ion 530b5–6): “a bare English object ("hear me", "beg you")” L; “from, of (hear from, ask of)” L; “for, at (cause, with verbs of emotion)” L. (S 1361, 1398, 1405; CGCG 30.21, 30.22)  
Links: The English preposition, or the bare object, goes to the genitive word.
  
John: Rows: Apology 17b7 μου "from me" Literal; 17c6 ὑμῶν "you" Literal; 17a5 αὐτῶν (cause, with ἐθαύμασα) no English, with a note.

**Noun or pronoun in a genitive absolute** `case-gen-abs` · hard  
Κόνωνος στρατηγοῦντος "while Conon was in command" (Isocrates; Smyth 2070a): “the noun as English subject, no "of"” L; “without opposition (for οὐδενὸς κωλύοντος 'no one hindering')” Lo. (S 2070; CGCG 52.32)  
Links: The genitive noun or pronoun → the English subject of the clause. The conjunction ("while", "since", "although") and the verb go to the participle (verb table).
  
Check: "of" on a noun in a genitive absolute is flagged.

**Comparison: genitive of comparison, or ἤ 'than'** `case-gen-comp` · hard  
κάλλιον … ἃ Ὅμηρος λέγει ἢ ἃ Ἡσίοδος "better what Homer says than what Hesiod says" (Ion 531a7–8); κάλλιστα ἀνθρώπων "better than anybody" (Ion 530c8): “than (genitive or ἤ)” L; “of all men (superlative + genitive)” L; “better than anybody (superlative + ἀνθρώπων)” L. (S 1069, 1070, 1431, 1434; CGCG 30.24, 32.6)  
Links: "than" → the genitive noun, or → ἤ. A verb English repeats after "than" ("what Hesiod says") is Supplied for the second member (sc. λέγει), with a note. Smyth 1434: σοφώτατος ἀνθρώπων means 'wisest among men' and 'wiser than any other single man', so a comparative English for the superlative is in range.

**Dative of the person: indirect object, interest, reference, ethical dative; δοκεῖ μοι** `case-dat-to`  
τοῖς ἀκούουσι "to his audience" (Ion 530c4); τοῦτό μοι ἔδοξεν "I thought it" (Apology 17b3); πόθεν … ἡμῖν ἐπιδεδήμηκας "where have you come from, to pay us this visit" (Ion 530a1): “to, for” L; “a bare indirect object ("gave him")” L; “in the eyes of, in the judgment of” L; “I (for μοι with δοκεῖ: "I think", "I decided")” L; “us, you (ethical dative), or no English with a note” L. (S 1469, 1474, 1486, 1496; CGCG 30.38, 30.49, 30.53)  
Links: "to"/"for" → the dative word. With δοκεῖ μοι 'it seems to me', "I" → μοι and "think" → δοκεῖ.
  
John: Rows: Apology 17b3 μοι "I" Literal (with ἔδοξεν "thought"); 18a2 μοι "to me" Literal.

**Dative of means, manner, cause, respect, degree of difference** `case-dat-instr`  
ῥήμασί τε καὶ ὀνόμασιν "with words and phrases" (Apology 17c1); χρυσῷ στεφάνῳ στεφανωθῆναι "to be crowned with a golden crown" (Ion 530d8): “with, by, by means of” L; “in (respect: ἡλικίᾳ νέος 'young in years')” L; “by, much, far (degree: πολλῷ)” L; “because of, from (cause)” L. (S 1506, 1507, 1513, 1516, 1527; CGCG 30.43, 30.44)  
Links: The English preposition → the dative word. One "with" for two joined datives goes to the dative whose English it stands beside (change 12).
  
John: Rows: Apology 17c2 τοῖς ὀνόμασιν "with the words" Literal. His 17c1 rows give the one "with" to both ῥήμασι and ὀνόμασιν; they predate change 12.

**Dative of the possessor with εἰμί, γίγνομαι** `case-dat-poss` · hard  
τοῖς πλουσίοις πολλὰ παραμύθιά φασιν εἶναι 'they say rich people have much comfort' (Republic 329e; CGCG 30.41): “have, has (dative as English subject)” L; “there is … for” L; “belongs to” L. (S 1476, 1480; CGCG 30.41)  
Links: Dative → the English subject ("I", "rich people"); εἰμί/γίγνομαι → "have"/"has". Both Literal: CGCG 30.41 gives 'have' with the literal 'there are … for' beside it.

**Accusative of respect** `case-acc-respect`  
διαφέρει γυνὴ ἀνδρὸς τὴν φύσιν "woman differs from man in nature" (Republic 453b): “in, in respect of, as to” L; “by (τοὔνομα 'by name')” L; “wide, high (with εὖρος, ὕψος)” L. (S 1600, 1601; CGCG 30.14)  
Links: "in"/"by" → the accusative word; its article as usual ("the", a possessive, or nothing).

**Cognate (internal) accusative; neuter pronoun as internal object** `case-acc-cognate`  
πολλὴν φλυαρίαν φλυαροῦντα "talking much nonsense" (Apology 19c); τοῦτο ὑμῶν δέομαι "I make this request of you" (Apology 18a1–2): “verb and noun each rendered” L; “one of the two dropped (the other has no English and a note)” L. (S 1563, 1564, 1398; CGCG 30.12)  
Links: Verb → verb; accusative → noun. When the English renders only one of them, the other gets a note with the literal sense ('drivels a lot of drivel', CGCG 30.12).
  
John: Rows: Apology 18a1 τοῦτο "this", δέομαι "I make request" Literal.

## Prepositions

**Preposition with its object** `prep-phrase` · phrase · hard  
ὑπὸ τῶν ἐμῶν κατηγόρων "by my accusers" (Apology 17a1); ἐν ᾧ "when" (Apology 17a5): “the preposition's listed senses (by, in, about, for, through, with)” L; “when (for ἐν ᾧ 'in which')” Lo; “a subject for ὑπό + agent when the English verb is active ("they love it")” Lo. (S 1636, 1637, 1698; CGCG 31.1, 31.8)  
Links: One phrase: preposition → its English; article → "the", a possessive or nothing; adjective and noun → theirs. τε καί joining two objects stays its own unit. A preposition phrase the English leaves out or folds into another word (ὑπ' αὐτῶν in "did they talk") gets no English and a note.
  
John: 2026-12-14: a preposition with its whole object phrase is one unit (v6p unit rule 3); 2026-12-15: two levels, each word in the phrase keeps its own English.
  
Check: Every preposition is in a phrase with its object; every word of the object (except postpositive particles and τε καί) is in the same phrase.

**Preposition in a compound verb** `prep-compound`  
ἐκμανθάνειν "learning off" (Ion 530c1); ἐπὶ δικαστήριον ἀναβέβηκα "I have come before the court" (Apology 17d2): “a particle or preposition for the prefix (off, up, away, together)” L; “a perfective prefix left unrendered” L. (S 1384, 1545, 1646, 1648)  
Links: One token: the prefix's English goes to the verb. When the compound takes a dative or genitive, the English preposition before that object goes to the object, not the verb.

## Address

**Vocative and ὦ; forms of address** `voc-o` · phrase  
ὦ ἄνδρες Ἀθηναῖοι "men of Athens" (Apology 17a1); ὦ Εὐθύφρων, left out by Fowler (Euthyphro 10d12): “the name or noun (men, Socrates)” L; “O (for ὦ)” L; “gentlemen (ἄνδρες)” L; “citizens (ἄνδρες πολῖται, ἄνδρες unrendered)” L; “my (my friend, my good fellow)” L. (S 1283, 1284; CGCG 26.25, 30.55)  
Links: ὦ and the vocative (with its adjective) are one phrase. ὦ → "O" only if the English has it; otherwise no English and no note. Vocative → the name or noun. An address the English leaves out gets one note on the phrase.
  
John: 2026-12-14: ὦ with its vocative is one unit (v6p unit rule 5). Rows: notes on addresses Fowler omits (Apology 17c4, Euthyphro 10d12).
  
Check: ὦ has English only if it is "O" or "oh"; ὦ is always in a phrase with a vocative.

## Verbs

**Finite verb: pronoun subject from the person ending; English do-support** `verb-person-ending`  
οὐκ οἶδα "I do not know" (Apology 17a2); Οὐκ οἶδ' "I don't know" (Euthyphro 10a4): “I (from the ending of οἶδα)” L; “do / does / did with the verb” L; “don't (contracted, with the negative)” L; “a noun subject the Greek does not name ("the Good is")” Lo. (S 929)  
Links: The pronoun and any do/does/did go to the verb. A contracted don't or isn't is one English word and goes to the negative. A noun subject the English names where the Greek has only the ending is Loose for the verb.
  
John: v6p rule 2 (2026-12-14): only a finite verb's person ending makes a pronoun Literal. His rows: οἶδα "I do know" (17a2), Οὐκ "don't" (10a4).
  
Check: An English I/you/he/she/it/we/they in the unit of a finite verb of matching person and number is Literal, not Loose or Supplied.

**Tense and aspect spelled out by English auxiliaries** `verb-tense`  
ἀκούσεσθε "you shall hear" (17b7); εἰρήκασιν "they have said" (17b7); ἐτεθράμμην "I had been brought up" (18a1); ποιήσομαι σχολήν "I must find myself leisure" (Ion 530d9): “will / shall (future)” L; “have / has + participle (perfect; aorist where English uses the perfect)” L; “had (pluperfect)” L; “was …ing (imperfect)” L; “used to / would (customary imperfect)” L; “tried to (conative imperfect)” L; “must for a plain future (ποιήσομαι)” Lo. (S 1889, 1893, 1895, 1910, 1940, 1945, 1952; CGCG 33.12)  
Links: Auxiliaries go to the verb's unit with the main verb.
  
Check: will/shall/have/has/had linked to a finite verb are Literal.

**Passive and middle voice; passive rendered active** `verb-voice` · hard  
φιλεῖται ὑπὸ τῶν θεῶν "is loved by the gods" (Euthyphro 10a2); διότι φέρεται "because one carries it" (10b1); ἠνεγκάμεθα "we carried off" (Ion 530b1); ποιήσομαι σχολήν "find myself leisure" (Ion 530d9): “is / are / was / been / being + -ed” L; “carries (active English for φέρεται)” L; “one, it (subject and object added when a passive is made active)” Lo; “myself / for himself (indirect middle)” L; “plain active English where the middle is the verb's ordinary sense ("carried off")” L. (S 1713, 1719, 1722, 1735; CGCG 35.1)  
Links: Auxiliaries go to the verb. The agent phrase (ὑπό + genitive) is the other half's entry. When the English makes a passive active, the verb's English stays with the verb; the subject it adds and the object pronoun standing for the Greek subject are Loose.
  
John: "one" and "it" Loose for a passive made active (Euthyphro 10b7.8, 10b10.6, 2026-12-15); GUIDE-BRIEF: likely to stay.
  
**For John:** Partial. Smyth 1735 and CGCG 35.1 give only passive renderings ('they were pushed', 'he is made ready'), so the active voice is outside the range. John's rows agree for "one" and "it" but make the active verb itself ("carries" for φέρεται) Literal. By the test the verb would be Loose too. Question: is the lexical meaning enough to keep the verb Literal when its voice changes?

**Imperative, hortatory subjunctive, ὅπως + future in exhortation** `verb-imperative`  
ἐννόησον "Just consider" (Euthyphro 10a1); μηδεὶς ὑμῶν προσδοκησάτω "let none of you expect" (17c3); λάβωμεν "let us take" (Apology 24b, CGCG 52.43); ἄγε δὴ ὅπως … νικήσομεν "so now, mind that we win" (Ion 530b2): “consider (imperative)” L; “let … expect (third person)” L; “let us take (hortatory)” L; “come for ἄγε” L; “see that / mind that for ὅπως + future” L; “Just, please (softeners)” S. (S 1797, 1835, 1920, 2213)  
Links: "let" and "us" go to the verb. ὅπως takes "see that" or "mind that" (the ὅπως clause once hung on σκόπει 'see to it'). A softener with no Greek is Supplied on the verb, with a note.
  
John: "Just" Supplied for ἐννόησον, with a note (10a1, 2026-12-15).
  
Check: "let" in the unit of a third-person imperative or first-plural subjunctive is Literal.

**Periphrastic tense: participle + εἰμί** `verb-periphrastic` · hard  
γιγνόμενόν ἐστι "it is in a state of becoming" (Euthyphro 10c2); φερόμενόν ἐστιν "is a carried thing" (10b2): “is becoming / is being carried” L; “in a state of” Lo; “carried (in "a carried thing")” L; “a … thing (with a predicate participle)” Lo. (S 1961, 1962, 2050)  
Links: εἰμί takes is/are; the participle takes its own English, and any noun the English makes of it (see ptc-substantive).
  
John: "in a state of" Loose (10c2.3, 10c3.0); "a thing" Loose (10b2.0, 10b7.3 and others). GUIDE-BRIEF: "in a state of" likely to stay.
  
**For John:** On "a thing" only. Here the participle is a predicate without the article, so Smyth 2050a ('substantives … must often be used to translate such participles') applies less directly than in ptc-substantive. Smyth 1961 says the periphrasis is used 'especially when the participle has an adjectival character'. Question: when Plato treats the participle as a class ('a carried thing'), is "a thing" Literal as with the article, or Loose?

## Participles

**Circumstantial participle: time, cause, condition, concession, manner, means, purpose** `ptc-circumstantial` · hard  
ἔτη γεγονὼς ἑβδομήκοντα "although I am seventy years old" (Apology 17d2); Ταῦτα εἰπὼν ἀπῄει "when he had said this, he departed" (GMT 833); λῃζόμενοι ζῶσι "they live by pillaging" (Smyth 2063): “when he had said / having said / on saying / after saying” L; “because / since” L; “if” L; “although / though” L; “by pillaging” L; “with (ἔχων, φέρων, χρώμενος)” L; “to ransom (future participle of purpose)” L; “at last (τελευτῶν)” L; “he said this and departed (separate finite verb)” L. (S 2054, 2060, 2061, 2062, 2063, 2064, 2065, 2066, 2067, 2069; CGCG 52.29, 52.34, 52.42; GMT 832, 833, 835, 836, 838, 840, 841, 842, 844)  
Links: The conjunction the English adds (when, because, if, although, by, and) renders the participle's relation and goes to the participle. It is Literal although the relation comes from context (Smyth 2069): the grammars list these renderings, including a separate finite verb (Smyth 2054a). For the pronoun subject see ptc-inf-subject.
  
John: Concessive γεγονώς "although" Literal (17d2.7, 2026-12-14; Smyth 2066).
  
Check: A conjunction (when, while, because, since, if, although, though) in the Supplied list of a participle's unit is flagged.

**Subject the English gives a participle or infinitive** `ptc-inf-subject` · hard  
ὡς δεινοῦ ὄντος λέγειν "because I was a clever speaker" (17b1); ὁμολογοίην ἂν ἔγωγε … εἶναι ῥήτωρ "I would agree that I am an orator" (17b5–6): “I in "I was" for ὄντος” Lo; “I in "that I am" for εἶναι” Lo; “you for ὑμᾶς, the subject accusative (χρῆν ὑμᾶς εὐλαβεῖσθαι, 17a6)” L. (S 1972, 1973, 2016, 2054; CGCG 51.19, 52.30; GMT 833)  
Links: If the subject is a Greek word (a subject accusative, the noun of a genitive absolute), its English goes to that word. If not, the pronoun goes to the participle or infinitive, Loose under the current ruling.
  
John: v6p rule 2 (2026-12-14): a participle or infinitive has no person ending, so the subject English gives it is Loose (ὄντος "I", 17b1; εἶναι "I", 17b6; γεγονώς "I", 17d2).
  
Check: Under the current ruling, an English personal pronoun in the Literal list of a participle's or infinitive's unit is flagged.
  
**For John:** The grammars render these as clauses with a subject: Smyth 2054a ('the force of subordinate clauses'), GMT 833 ('when he had said this'), Smyth 2016a (the infinitive 'becomes' the finite verb of the statement: Κῦρον νῑκᾶν from Κῦρος νῑκᾷ). The pronoun spells out the subject given by the participle's agreement or the infinitive's case (Smyth 1972–3). John made the infinitive's "that" and "am" Literal because they spell out that finite verb, and the pronoun spells out the same verb's subject. Question: make the pronoun Literal when the clause is the grammar's own rendering?

**Circumstantial participle with ὡς, ἅτε, καίπερ, ὥσπερ** `ptc-with-particle`  
ὡς δεινοῦ ὄντος λέγειν "because I was a clever speaker" (17b1); ὥσπερ μειρακίῳ πλάττοντι λόγους "like a youngster making up speeches" (17c5); καίπερ νεώτερος ὤν "though I am your junior" (Smyth 2083): “as if / on the ground that / in the belief that (ὡς)” L; “because (ὡς, its 'as they claim' unsaid)” L; “inasmuch as / since (ἅτε, οἷα)” L; “although / though (καίπερ)” L; “like / as if (ὥσπερ)” L. (S 2083, 2085, 2086; CGCG 52.38, 52.43)  
Links: The particle takes the conjunction; the participle keeps its verb. When the English drops ὡς's distance (the reason is someone's claim, not the speaker's), the note says so.
  
John: His rows: ὡς "because" Literal (17b1), ὥσπερ "like" Literal (17c5).
  
Check: When ὡς, ἅτε, καίπερ or ὥσπερ stands with a participle, the conjunction is in the particle's unit, not the participle's.

**Genitive absolute** `ptc-gen-abs` · phrase  
Κόνωνος στρατηγοῦντος "while Conon was in command" (Smyth 2070a); ὥσπερ ἑτέρων τούτων ὄντων κατηγόρων "as if they are other plaintiffs" (Apology 24b, CGCG 52.43): “Conon (the genitive noun)” L; “while … was in command” L; “this said (τούτων λεχθέντων)” L; “they, for a participle standing alone (GMT 848)” Lo. (S 2070; CGCG 52.32; GMT 847, 848, 850)  
Links: Phrase: the genitive noun or pronoun and its participle. The noun takes the subject; the participle takes its verb and the conjunction (when, while, since, if, although). With ὥσπερ or καίπερ the particle takes the conjunction (ptc-with-particle). A participle alone in the genitive: the pronoun as in ptc-inf-subject.

**Supplementary participle with τυγχάνω, λανθάνω, φθάνω** `ptc-supp-tynchano` · phrase · hard  
εἰ τῷ ὄντι ξένος ἐτύγχανον ὤν "if I were really a foreigner" (17d4); Ἔτυχεν ἡμῶν ἡ φυλὴ πρυτανεύουσα "our tribe happened to hold the prytany" (Apology 32b, GMT 887): “happened to be / was by chance / as it happens” L; “were (τυγχάνω left unsaid)” L; “unnoticed / secretly / without being noticed (λανθάνω)” L; “before / first (φθάνω)” L. (S 2096; CGCG 52.11; GMT 887)  
Links: Phrase: the finite verb and its participle. The participle takes the main verb; τυγχάνω takes "happen to" or "by chance", λανθάνω "unnoticed", φθάνω "before". If the English gives the finite verb nothing, it gets a note ('happened').
  
John: ἐτύγχανον ὤν one unit, Literal "I were", note 'happened to be', here simply 'were' (17d4, 2026-12-14).
  
**For John:** Smyth 2096a: the participle 'is often represented in translation by the finite verb with an adverbial phrase' ('he happened to be there, or he was there by chance'); CGCG 52.11 'as it happens'; every GMT 887 example keeps 'happened'. None gives the bare verb. Question: keep "were" Literal for the joined unit, or, with phrase and word levels, give "were" to ὤν (Literal) and leave ἐτύγχανον with a note ('happened')?

**Supplementary participle after verbs of perceiving, knowing, showing, appearing** `ptc-supp-discourse`  
ἐὰν … ἀκούητέ μου ἀπολογουμένου "if you hear me making my defence" (17c7); οἶδα αὐτὸν τοῦτο ποιήσοντα "I know that he will do this" (GMT 153); φαίνεται τἀληθῆ λέγων "he is evidently speaking the truth" (Smyth 2143): “making (-ing after a verb of perception)” L; “that he will do” L; “is evidently / plainly (φαίνομαι + participle)” L; “seems to / appears to (φαίνομαι + infinitive)” L. (S 2106, 2112, 2143; CGCG 52.8; GMT 153, 904)  
Links: In indirect discourse the participle stands for a finite verb: "that" and the auxiliaries go to the participle, as with the infinitive (inf-indirect).
  
**For John:** Not a conflict, an extension. John's "that" ruling (2026-12-14) covers the infinitive after verbs of saying and thinking. Smyth 2106 gives this participle 'the same force as the corresponding tense of the indicative or optative with ὅτι or ὡς', so the same reasoning makes its "that" Literal. Question: extend the ruling?

**Attributive and substantive participle: the participle's own English** `ptc-substantive` · phrase · hard  
τὸ φερόμενον "a thing which is carried" (Euthyphro 10b1); τὸν τἀληθῆ λέγοντα "him who speaks the truth" (17b4); τὸ φιλούμενον "that which is beloved" (10c6); λέγομέν τι φερόμενον "we speak of being carried" (10a5–6): “which is carried / who speaks” L; “a thing which … / the thing …” L; “the one who / those who” L; “a noun ("the victors", "the future")” L; “-ing / -ed as adjective ("the standing laws")” L; “being carried (gerund)” L; “of before that gerund ("speak of")” Lo. (S 2049, 2050, 2052; CGCG 52.46, 28.24)  
Links: The article is the other half's entry. The participle takes the relative and its verb ("which is carried") and the generic noun or pronoun the English needs ("thing", "one", "those"); the article and participle form a phrase. "of" that the English verb needs ("speak of") has no Greek behind it; with a genitive (τοῦ + infinitive) "of" is Literal.
  
John: "which is" Literal with a participle, Loose with an adjective (2026-12-15). "a thing" Loose in his rows (Euthyphro 10a11.0, 10b1.4, 10b2.0, 10b4.1, 10b4.7, 10b7.3, 10b8.7, 10b9.1, 10b10.2, 10b10.5, 10b11.2, 10c3.4, 10c4.1, 10c10.1, 10c11.1). "of" Loose before the gerund (10a6).
  
Check: "which is" / "who is" in a participle's unit is Literal.
  
**For John:** Smyth 2050a: 'Substantives or relative clauses must often be used to translate such participles' (τὸ μέλλον 'the future', ὁ σωθείς 'the man who has been saved'). CGCG 52.46: οἱ ἀπόντες 'the absent ones, absentees, those who are/were absent'. CGCG 28.24 n.1: 'the good thing'. So "a thing which is carried" is a standard rendering and "a thing" would be Literal. Question: reverse the 15 rows? ("of" stays Loose: no grammar lists it.)

## Infinitives

**Complementary infinitive; infinitive after adjectives** `inf-complementary`  
εἴωθα λέγειν "I have been accustomed to speak" (17c8); πειράσομαι … φράσαι "will try to speak" (Euthyphro 10a5); ἄξιόν γε ἀκοῦσαι "worth hearing" (Ion 530d6); δεινὸς λέγειν "a clever speaker" (17b1): “to speak” L; “speaking / hearing (gerund: "skilled in speaking")” L; “speaker (noun made from λέγειν)” Lo. (S 1989, 2001, 2002)  
Links: "to" goes with the infinitive. After an adjective a gerund ("worth hearing", "clever at speaking") is Literal; a noun made from the infinitive ("speaker") is Loose.
  
John: δεινὸς … λέγειν: λέγειν "speaker" Loose (17b1, 17b3, 17b4).
  
Check: An English "to" directly before the infinitive's English verb is in the infinitive's unit.

**Infinitive in indirect statement, after verbs of saying and thinking** `inf-indirect`  
πιστεύω γὰρ δίκαια εἶναι ἃ λέγω "For I trust that what I say is just" (17c2–3); ὁμολογοῦμεν τὸ μὲν ὅσιον … φιλεῖσθαι "we are agreed that the holy is loved" (Euthyphro 10e2): “that + finite verb ("that … is")” L; “to be ("I think it to be")” L; “finite verb with no "that" ("I think I understand")” L. (S 2016; CGCG 51.19)  
Links: "that" and the finite verb go to the infinitive. The verb of saying or thinking takes none of the clause.
  
John: "that" Literal for the infinitive after a verb of saying or thinking (2026-12-14; Smyth 2016a; v6p change 4).
  
Check: A "that" directly after the English of a verb of saying or thinking is not in that verb's unit.

**Object infinitive after verbs of will, asking, commanding** `inf-will` · hard  
τοῦτο ὑμῶν δέομαι … ἐᾶν "I make this request of you … that you disregard" (18a1–3); ἀξιοῖ σὲ ἀποπλεῖν "asks that you sail away" (Smyth 1991): “to disregard” L; “disregard” L; “that ("that you disregard")” Lo. (S 1991, 1992)  
Links: The infinitive takes "to", or "that" + (should, may) + verb. For "you" see ptc-inf-subject.
  
John: "that" Loose for ἐᾶν after δέομαι until he rules (18a3, 2026-12-14).
  
**For John:** Smyth 1991: the infinitive 'denotes that something should (may) be or be done'; his translations use "that" ('the king asks that you sail away', 'he entreated that they should not put him to death'); 1991a: these verbs form 'substantive clauses introduced in English by that'. So "that" is within the range, Literal. Question: extend the "that" ruling to infinitives after verbs of will and asking?

**Articular infinitive: the infinitive's own English** `inf-articular` · phrase · hard  
τὸ γὰρ μὴ αἰσχυνθῆναι "that they are not ashamed" (17b1); τὸ … τὸ σῶμα κεκοσμῆσθαι … ζηλωτόν ἐστιν "that your person should be adorned … is a matter for envy" (Ion 530b6–c1); αὐτῷ τούτῳ τῷ φιλεῖσθαι "by reason of this love" (Euthyphro 10e5–6): “being ashamed (gerund)” L; “to be ashamed” L; “that they are not ashamed” Lo; “of / by for τοῦ / τῷ + infinitive” L. (S 2025, 2026, 2034; CGCG 51.38)  
Links: The article is the other half's entry; τό and the infinitive form a phrase. The infinitive takes its verb, gerund or "to". "of" and "by" spell out the article's case. The "that" of a that-clause goes to the phrase.
  
John: "that" Loose for τὸ … αἰσχυνθῆναι until he rules (17b1, 2026-12-14).
  
**For John:** CGCG 51.38 n.1 gives the gerund as the usual English but points to its examples for others, and these render an articular infinitive with a subject as a that-clause: τοῦ τοῦτον συκοφαντεῖν 'proofs that this man is committing slander' (Dem. 36.12); τὸ Ἀρκάδας μὴ προσδεῖσθαι 'that the Arcadians should not require' (Xen. Hell. 7.4.2); τὸ πόλιν εὔνομον γίγνεσθαι 'that it is difficult for a city to become well-governed' (Pl. Leg. 712a). So "that" is within the range, Literal. Question: make it Literal here too?

**ὥστε with the infinitive or a finite verb (result)** `inf-hoste`  
ὥστε οἶμαι … ἄξιος εἶναι … στεφανωθῆναι "so that I think I deserve to be crowned" (Ion 530d7–8): “so as to / as to (+ infinitive)” L; “so that (+ finite verb)” L; “and so (with an imperative or question)” L. (S 2250, 2258, 2260, 2274, 2275)  
Links: ὥστε takes "so that", "so as to" or "and so"; the verb keeps its own English. An οὕτως or τοσοῦτος that ὥστε answers takes "so" or "such"; whether the two form a phrase, as οὕτως … ὥσπερ does, is not ruled.

## ἄν

**ἄν with the optative (potential)** `an-potential`  
ὁμολογοίην ἂν "I would agree" (17b5); οὐδὲ γὰρ ἂν δήπου πρέποι "For surely it would not be fitting" (17c4); οὐ γὰρ ἂν γένοιτό ποτε "a man can never be" (Ion 530c2); Ὁμοίως ἂν "I should do it equally well" (Ion 531a8): “would / might / could / may / can / must / should” L; “do it (verb understood from the question, sc. ἐξηγησαίμην)” S. (S 1764, 1824, 1826; CGCG 34.13)  
Links: ἄν is a unit of its own and takes the modal; the optative takes the verb. Where ἄν stands without its verb, a verb the English supplies is Supplied, with an sc. note.
  
John: His rows: ἂν "would" (17b5, 17c4), ἂν "might" (18a3).
  
Check: ἄν is never in one unit with its verb; its English, if any, is a modal (would, might, could, may, can, should, must).

**ἄν with a past indicative (unreal, past potential); ἄν repeated** `an-unreal` · hard  
Εἰ δὲ σὺ ἦσθα μάντις, οὐκ … ἠπίστω ἂν ἐξηγεῖσθαι; "And if you were a seer, would you not … know how to expound" (Ion 531b7–9); ὥσπερ οὖν ἄν, εἰ … ἐτύγχανον ὤν, συνεγιγνώσκετε δήπου ἄν μοι "just as you would, of course, if I were really a foreigner, pardon me" (17d4–5): “would / would have / could have” L; “were (imperfect in the εἰ clause)” L; “had + participle (aorist in the εἰ clause)” L. (S 1765, 1784, 2302; CGCG 34.16, 49.10)  
Links: ἄν takes "would"; the verb its own English; εἰ takes "if". When ἄν is repeated (Smyth 1765a, placed early to mark the construction) and the English has one "would", it goes to the ἄν it stands beside in the English; the other ἄν gets a note.
  
John: One English word, one unit (2026-12-15, v6p change 12).
  
Check: No English word is linked to two ἄν units.
  
**For John:** Not grammar against ruling: John's Apology rows (john-ap17.json) link "would" (word 348) to both 17d4.2 and 17d5.1, made before the one-word rule. By that rule it goes to 17d4.2 ('just as you would'); 17d5.1 gets a note. Question: move it?

## Negatives

**Negatives οὐ and μή; compound and accumulated negatives** `neg-ou-me`  
οὐκ οἶδα "I do not know" (17a2); εὐλαβεῖσθαι μὴ … ἐξαπατηθῆτε "be on your guard not to be deceived" (17a6); μηδ' ὁπωστιοῦν "not in the least" (17b2); οὐ μέντοι μὰ Δία "Not, however" (17b8): “not / no / never / nor” L; “-n't (contracted)” L; “lest / that … not / not to (μή after verbs of caution and fear)” L; “any / ever / anything (compound negative confirming a negative: οὐδεὶς οὐδέν 'no one … anything')” L; “not … not (two negatives that cancel)” L. (S 2688, 2220, 2221, 2760, 2761)  
Links: Each negative is its own unit unless it belongs to a correlative (οὔτε … οὔτε), a combination (εἰ μή "unless") or an idiom. μηδ' "not" and ὁπωστιοῦν "in the least" stay two units. A confirming compound negative takes the any- word. μὰ Δία with οὐ gets a note ('no, by Zeus').
  
John: μὰ Δία note 'no, by Zeus' (17b8); μηδ' "not" | ὁπωστιοῦν "in the least" with a note (17b2), 2026-12-14.
  
Check: A contracted -n't word is linked to the negative, not the verb.

## Particles

**μέν … δέ** `prt-men-de` · phrase · hard  
Ὅτι μὲν ὑμεῖς … οὐκ οἶδα· ἐγὼ δ' οὖν "How you … I do not know; but I" (17a1–2): “but / and” L; “while / whereas (concessive μέν clause)” L; “on the one hand … on the other” L. (S 2904, 2907)  
Links: Phrase: μέν and δέ grouped. Word level: δέ takes the connective ("but", "and"); μέν has no English of its own and the phrase note gives the contrast; where English has "on the one hand … on the other", each takes its half. A μέν with no δέ stands alone, with a note naming the unsaid contrast. With three or more clauses, the first μέν and every δέ (Smyth 2907). μὲν οὖν and δ' οὖν: prt-combination.
  
John: v6p rule 4 (2026-12-14): one unit taking the connective's English; μὲν … δ' "but" (17a1); lone μέν with a note (17b5).
  
Check: μέν and δέ in one sentence are one unit; a μέν with no δέ has a note.

**Correlatives: τε … καί, οὔτε … οὔτε, μήτε … μήτε, εἴτε … εἴτε, ἤ … ἤ, πότερον … ἤ** `prt-correlative` · phrase  
ῥήμασί τε καὶ ὀνόμασιν "with words and phrases" (17c1); μήτε θαυμάζειν μήτε θορυβεῖν "not to be surprised or to make a disturbance" (17c9–d1); ἢ γιγνόμενόν τί ἐστιν ἢ πάσχον "either becoming or undergoing" (Euthyphro 10c6): “and / both … and” L; “neither … nor / not … or” L; “either … or” L; “whether … or” L; “or (πότερον … ἤ in a direct question; πότερον untranslated)” L. (S 2656, 2675, 2856, 2974)  
Links: Phrase: the pair grouped. Word level: each member takes its own English ("both" … "and", "neither" … "nor", "either" … "or"); where English has one word ("and", "or"), the second member takes it and the first has none. Where τε καί joins two objects of one preposition, τε καί is its own phrase inside the preposition's phrase. καί … καί 'both … and' is not on the ruled list; John's 17c8 rows keep the two καί apart.
  
John: v6p rules 4 and 8 (2026-12-14).
  
Check: τε … καί, οὔτε … οὔτε, μήτε … μήτε, εἴτε … εἴτε, ἤ … ἤ in one sentence are one unit.

**Particle combinations Smyth treats as one expression** `prt-combination` · phrase · hard  
καίτοι ἀληθές γε "and yet … truth" (17a3–4); καὶ μέντοι καὶ πάνυ "And … urgently" (17c6); καὶ δὴ καὶ νῦν "so now" (18a1); Ἀλλὰ μὲν δὴ "But" (Euthyphro 10d9): “and yet (καίτοι … γε)” L; “and what is more / And (καὶ μέντοι καί)” L; “and in particular (καὶ δὴ καί)” L; “so (καὶ δὴ καί, 18a1)” Lo; “but surely / but (ἀλλὰ μὲν δή)” L; “yes, by all means (μὲν οὖν in replies)” L. (S 2880, 2893, 2900, 2901, 2959)  
Links: The whole combination is one phrase. Where its last καί goes with the next word in English, decide by the combination first: καὶ μέντοι καί is one phrase and πάνυ stands alone. Particles Smyth gives separate force stay separate: μὲν οὖν (2901b), δ' οὖν after μέν … δέ, where οὖν gets a note (2959).
  
John: v6p rule 7; particle rulings of 2026-12-14 (καίτοι … γε "and yet"; καὶ μέντοι καί "And", πάνυ Loose "urgently"; δ' οὖν).
  
Check: καίτοι … γε, καὶ μέντοι καί, καὶ δὴ καί and ἀλλὰ μὲν δή are each one unit.

**γάρ: causal and prefatory** `prt-gar`  
πιστεύω γὰρ "For I trust" (17c2–3); ἐννόησον γὰρ τὸ τοιόνδε "Just consider this question" (Euthyphro 10a1): “for (causal)” L; “now / namely / that is (prefatory)” L; “indeed / in fact (adverbial)” L. (S 2803, 2808, 2810)  
Links: Its own unit. Prefatory γάρ is usually left out (Smyth 2808) and then gets a note ('now', introducing what follows). ἦ γάρ: prt-question; πῶς γὰρ οὔ: idiom-answer.
  
John: Prefatory γάρ gets a note (10a1.5, 2026-12-15).
  
Check: γάρ with no English has a note.

**γε** `prt-ge`  
ὥς γέ μοι δοκῶ "as it seems to me" (18a2); κεκαλλιεπημένους γε λόγους "speeches finely tricked out" (17b9); διότι γε φιλεῖται "because they love it" (Euthyphro 10d9): “at least / at any rate / even / certainly / indeed” L; “I (ἔγωγε, γε part of the word)” L. (S 2821)  
Links: Its own unit, unless part of a combination (καίτοι … γε) or an answer formula (πάνυ γε). Unrendered γε (often carried by intonation) gets a note giving its sense in context, not a label.
  
John: v6p change 6: γε notes give the sense ('at any rate', 'at least'), 17b9 and 18a2 (2026-12-14).
  
Check: γε with no English has a note containing a single-quoted sense; a note that says only 'emphasis' or 'emphatic' is flagged.

**Adverbial καί: also, too, even; καὶ αὐτός** `prt-kai`  
Οὐκοῦν καὶ φιλούμενόν τί ἐστιν "Then, too, … a thing being loved" (Euthyphro 10a10); ἐγὼ δ' οὖν καὶ αὐτὸς "but I, for my part" (17a2); Μῶν καὶ ῥαψῳδῶν ἀγῶνα "a contest of rhapsodes also" (Ion 530a5): “also / too / even” L; “for my part (καὶ αὐτός)” L. (S 2881, 2882)  
Links: Its own unit; καὶ αὐτός is a phrase (idiom). Adverbial καί with no English gets a note ('also').
  
John: καὶ αὐτός "for my part" Literal (17a2, idiom ruling 2026-12-14); καί note 'also' (10c6.1).

**Connective particles: ἀλλά, οὖν, ἄρα, δή, τοίνυν, μέντοι** `prt-connective`  
ἀτεχνῶς οὖν ξένως ἔχω "I am therefore an utter foreigner" (17d3); Οὐκ ἄρα "Then … not" (Euthyphro 10b7); Λέγε δή μοι "Now tell me" (10b1); οὐ μέντοι "Not, however" (17b8); ἀλλ' οὐ διότι φιλεῖται "and that it is not holy because it is loved" (10e3): “but / well / no, but (ἀλλά)” L; “and / not (ἀλλ' οὐ after an affirmative)” L; “therefore / then / so / accordingly (οὖν)” L; “then / so / it seems (ἄρα)” L; “now / then / indeed / just / quite (δή)” L; “well then / further / now (τοίνυν)” L; “however / yet / of course / certainly (μέντοι)” L. (S 2775, 2781, 2787, 2840, 2843, 2846, 2917, 2956, 2964, 2987)  
Links: Its own unit. With no English, a note gives its sense. In an answer, ἀλλά after Οὔκ notes 'no, but …'.
  
John: ἀλλά in Οὔκ, ἀλλά gets a note (10b3.1, 10d5.1); ἄρα 'then' note (10c9.2); ἀλλ' "and" Loose (10e3.3).
  
Check: A particle with no English has a note.
  
**For John:** Smyth 2781b: 'ἀλλ᾽ οὐ (μή) after an affirmative statement often has the force of and not … (or simply not)'. So "and" for ἀλλ' at 10e3.3 is a listed rendering, Literal; John's "not" for ἀλλ' οὐχ at 10d6.5 fits the same section. Question: reverse 10e3.3 to Literal?

**Question particles: ἆρα, ἦ γάρ, ἄλλο τι, οὐκοῦν, μῶν, πότερον** `prt-question` · hard  
ἆρα κατάδηλον "Is it clear" (Euthyphro 10b11); ἦ γάρ; "are we not?" (10e3); ἄλλο τι φιλεῖται "It is loved …, is it not" (10d2); Μῶν καὶ … τιθέασιν "Do you mean to say that … honor" (Ion 530a5): “Is it (for κατάδηλον, sc. ἐστί)” S; “is it not so? / isn't it? (ἦ γάρ)” L; “are we not? (ἦ γάρ, 10e3)” Lo; “is it not? (ἄλλο τι)” L; “then / not … then? (οὐκοῦν)” L; “surely not? / can it be that (μῶν)” L; “Do you mean to say that (μῶν)” Lo. (S 2650, 2651, 2652, 2656, 2865)  
Links: ἆρα is its own unit, with no English and a note; the English word order is not its English. πότερον belongs to πότερον … ἤ (prt-correlative). ἦ γάρ and ἄλλο τι are phrases.
  
John: ἆρα always a note and no English; at 10b11 "Is it" Supplied for κατάδηλον, sc. ἐστί (2026-12-15). ἦ γάρ "are we not" Loose (10e3.9). ἄλλο τι "is it not" Literal (10d2.0).
  
Check: ἆρα has no English and has a note.
  
**For John:** (1) ἆρα: Smyth 2650 mostly gives it no English ('am I a prophet?') but also renders ἆρ᾽ Ὀδυσσέως κλύω; 'can it be that I am listening to …?'. Question: if a translator writes "can it be that", is it Literal for ἆρα, or does 'never English' hold? (2) ἦ γάρ: Smyth 2865, 'when used alone in dialogue = is it not so?' (n'est-ce pas). A tag question fitted to the verb ("are we not?") is that rendering in English form, so Literal by the test. Question: reverse 10e3.9?

## Clauses

**Relative clauses; antecedent unexpressed; attraction** `cl-relative` · hard  
δίκαια εἶναι ἃ λέγω "that what I say is just" (17c3); φιλεῖται ὑπὸ ὧν φιλεῖται "those who love it … love it" (Euthyphro 10c10); τῶν πολλῶν ὧν ἐψεύσαντο "of the many lies that they told" (17a5): “who / which / that” L; “what (relative with its antecedent left out: 'that which')” L; “those who / he who (antecedent left out)” L; “those (ὑπὸ ὧν, 10c10)” Lo; “when for ἐν ᾧ” Lo. (S 2509, 2510, 2522)  
Links: The relative takes the relative English, and an antecedent the Greek leaves out ("those", "he", "the thing") goes with it. A preposition with its relative (ἐν ᾧ, δι' ὧνπερ) is a phrase (the other half's preposition entry). An attracted relative (ὧν for ἅ) is rendered by its sense, not its case.
  
John: ὑπὸ ὧν "who" Literal, "those" Loose (10c10.4); ἐν ᾧ "when" Loose (17a5.8).
  
**For John:** Smyth 2509 translates the omitted antecedent: (οὗτοι) ὧν κρατῶ 'those whom I command'. "those" spells out a construction the Greek has, within the range: Literal. Question: reverse 10c10.4?

**Conditional clauses** `cl-conditional` · hard  
εἰ μὲν γὰρ τοῦτο λέγουσιν "for if this is what they mean" (17b5); εἰ μὴ ἄρα "unless indeed" (17b4); ἐὰν … ἀκούητε "if you hear" (17c7); εἰ μὴ συνείη "without understanding" (Ion 530c2); ἐὰν θεὸς ἐθέλῃ "God willing" (Ion 530b4): “if” L; “unless / if not / except (εἰ μή)” L; “should (less vivid protasis: 'if you should do this')” L; “if ever / whenever (ἐάν, general)” L; “if indeed / if really (εἴπερ)” L; “without understanding (εἰ μὴ συνείη)” Lo; “willing (ἐθέλῃ in "God willing"; ἐάν with a note)” Lo. (S 2067, 2280, 2297, 2323, 2329, 2337; CGCG 49.10; GMT 841)  
Links: εἰ or ἐάν takes "if"; εἰ μή "unless" is a phrase. The mood's English (should, were, had) goes to the verb. ἄν in the apodosis is its own unit (an-potential, an-unreal).
  
John: εἰ μή "unless" one unit (17b4.1).

**Temporal clauses; conjunctions with ἄν** `cl-temporal`  
ἐπειδὰν μηδ' ὁπωστιοῦν φαίνωμαι "when I show myself to be not in the least" (17b2–3): “when / after / since (ἐπεί, ἐπειδή)” L; “when / whenever (ἐπειδάν, ὅταν)” L; “before / until (πρίν)” L; “until / while (ἕως)” L; “English present for the subjunctive with ἄν” L. (S 2383, 2386, 2390, 2399, 2431)  
Links: The conjunction takes "when" etc.; ἄν fused in it (ἐπειδάν, ὅταν, ἐάν) has no English of its own, and "-ever" goes to the conjunction. The verb keeps its own English.

**ὅτι and ὡς: 'that', 'because'; ὅ τι 'what'** `cl-hoti`  
ἔλεγον ὡς χρῆν "they said that you must" (17a6); ὅτι ὅσιόν ἐστιν "because it is holy" (Euthyphro 10a2); Οὐκ οἶδ' ὅτι λέγεις "I don't know what you mean" (10a4): “that (dependent statement)” L; “because / since” L; “what / how (ὅ τι in an indirect question)” L. (S 2240, 2577, 2578, 2663, 2668)  
Links: Its own unit. Where English drops "that", ὅτι gets a short note ('that').

**Resumptive or anticipatory demonstrative: διότι … διὰ τοῦτο, διὰ τοῦτο … ὅτι** `cl-resumptive` · phrase · hard  
οὐκ ἄρα διότι ὁρώμενόν γέ ἐστιν, διὰ τοῦτο ὁρᾶται "Then one does not see it because it's a seen thing" (Euthyphro 10b7); τὸ μὲν ὅσιον διὰ τοῦτο φιλεῖσθαι, ὅτι ὅσιόν ἐστιν "that the holy is loved because it is holy" (10e2–3): “because (διότι, ὅτι)” L; “for this reason (διὰ τοῦτο, when the English has it)” L. (S 2240, 2533, 2578)  
Links: Phrase: the clause conjunction and the διὰ τοῦτο that resumes or anticipates it. ὅτι or διότι keeps "because"; a dropped διὰ τοῦτο gets a note giving the literal sense of the whole ('because it is seen, for this reason it is a seen thing').
  
John: Resumptive constructions fall under the idiom rule; the note gives the literal sense of the whole (2026-12-14, v6p change 9).
  
Check: A διὰ τοῦτο with no English, in a sentence with διότι or ὅτι, has a note with a single-quoted literal sense.
  
**For John:** Label, not result. Smyth treats this as ordinary syntax: 'ὅτι often follows διὰ τοῦτο … διότι stands for διὰ τοῦτο, ὅτι' (2240; 2578b); a resumptive demonstrative after a relative clause (2533a). That makes it a correlative like οὕτως … ὥσπερ (2463), and John's handling (one phrase, a note with the literal sense) fits a correlative as well. Question: file it with the correlatives and keep 'idiom' for phrases whose sense is not the sum of their words?

**Indirect questions** `cl-indirect-question`  
εἰ δίκαια λέγω ἢ μή "whether what I say is just or not" (18a4–5); καὶ ᾗ ἕτερα "and how they differ" (Euthyphro 10a8); Ὅτι … πεπόνθατε … οὐκ οἶδα "How you … have been affected …, I do not know" (17a1–2): “whether (εἰ)” L; “whether … or (πότερον … ἤ, εἰ … ἤ)” L; “what / how / who (interrogative or indefinite relative)” L. (S 2663, 2668, 2671, 2675)  
Links: The interrogative or εἰ takes its English; the verb keeps its own.
  
John: Ὅτι "How" Literal (17a1.0).

**Purpose clauses; μή after verbs of fearing and caution** `cl-purpose` · hard  
γράφω ἵνα ἐκμάθῃς "I write that you may learn" (Smyth 2196); εὐλαβεῖσθαι μὴ ὑπ' ἐμοῦ ἐξαπατηθῆτε "be on your guard not to be deceived by me" (17a6): “in order that / so that / that (ἵνα, ὅπως)” L; “may / might (subjunctive, optative)” L; “to ("to learn" for ἵνα ἐκμάθῃς)” L; “lest / that … not / not to (μή)” L; “to be deceived (subjunctive as English infinitive)” L. (S 2065, 2193, 2196, 2201, 2220, 2221; GMT 840)  
Links: ἵνα or ὅπως takes the conjunction (or "to"); the verb takes may/might and its own English. ἵνα 'where' (17c9) is local, not purpose (Smyth 2201a).
  
John: μή "not", ἐξαπατηθῆτε "to be deceived" Literal (17a6).

**Comparative clauses: ὡς, ὥσπερ; οὕτως … ὥσπερ** `cl-comparison` · phrase  
ὥσπερ ἐγὼ λέγω "as I say" (17b6–7); Καὶ τοῦτο ἄρα οὕτως ἔχει ὥσπερ τὰ πρότερα "And is this case like the former ones" (Euthyphro 10c9); ὥσπερ οὖν ἄν … καὶ δὴ καὶ νῦν "just as … so now" (17d4–18a1): “as / just as / like” L; “like / so … as (οὕτως … ὥσπερ)” L; “is (ἔχει with οὕτως: ἔχω + adverb for εἰμί + adjective)” L. (S 1438, 2462, 2463)  
Links: Phrase: οὕτως … ὥσπερ grouped. Word level: ὥσπερ takes "like" or "as", οὕτως takes "so" where the English has it, else no English of its own; a verb between them (ἔχει "is") is its own word. ὥσπερ with a participle: ptc-with-particle.
  
John: οὕτως … ὥσπερ one unit, Literal "like"; ἔχει alone "is" (10c9, 2026-12-15; v6p change 13).
  
Check: οὕτως and a following ὥσπερ in one sentence are one unit; a verb between them is not in it.

## Idioms

**Idioms** `idiom-unit` · phrase · hard  
ὀλίγου "almost" (17a3); ὡς ἔπος εἰπεῖν οὐδέν "there is hardly a word" (17a4); ἔχει … οὑτωσί "the fact is that" (17d1); δῆλον γὰρ ὅτι "for obviously" (Ion 530d4); Τὸν Ἴωνα χαίρειν "Welcome, Ion" (Ion 530a1): “almost (ὀλίγου), for my part (καὶ αὐτός), little or nothing (ἤ τι ἢ οὐδέν)” L; “evidently / obviously / of course (δῆλον ὅτι)” L; “hardly (ὡς … εἰπεῖν with οὐδέν)” Lo; “the fact is that (ἔχει … οὑτωσί)” Lo; “Welcome (χαίρειν, greeting infinitive)” L. (S 1942, 2013, 2585, 2856)  
Links: One phrase. A word in it with its own English keeps it (ἔπος "word"). A standard English equivalent is Literal; English that recasts the idiom together with neighbouring words is Loose. Every idiom gets a note with its literal sense, even when it has English: ὀλίγου (sc. δεῖν) 'by a little', that is, 'almost'.
  
John: Idiom rule, all four parts (2026-12-14, v6p change 7).
  
Check: Every idiom unit has a note with a single-quoted literal sense.

**Answers in dialogue** `idiom-answer` · phrase · hard  
Πάνυ γε. "Certainly." (Euthyphro 10b6); Πῶς γὰρ οὔ; "Of course." (10a12); Ἔγωγε. "I agree." (10c5); Ἔοικεν. "I think so." (10d8); Οἶμαι ἔγωγε καὶ πολλά. "Yes, I think there are many such cases." (Ion 531a6): “Certainly / Yes / Yes, by all means (πάνυ γε, πάνυ μὲν οὖν)” L; “Yes (ναί)” L; “Of course / Why not? (πῶς γὰρ οὔ)” L; “I do / I (ἔγωγε)” L; “agree in "I agree" (from the question's συγχωρεῖς)” S; “So it seems (ἔοικεν)” L; “I think so (ἔοικεν)” Lo; “Obviously / Necessarily (ἀνάγκη)” L. (S 2680, 2901)  
Links: A fixed formula (πάνυ γε, πάνυ μὲν οὖν, πῶς γὰρ οὔ, ἀληθῆ λέγεις) is one phrase with phrase-level English. English that repeats a word of the question is Supplied on the answer word, with an sc. note.
  
John: Πάνυ γε "Certainly", Πῶς γὰρ οὔ "Of course" one unit; Ἔγωγε "I" Literal, "agree" Supplied (10c5); Ἔοικεν "I think so" Loose (10d8). Answers carrying words over from the question: open, John unsure (2026-12-14).
  
**For John:** Open question, no ruling. Smyth 2680a–c counts a repeated verb, or ἔγωγε alone, as the answer 'yes' ('I do say so'). Two readings: (a) words taken from the question are Supplied with sc., as "Is it" for κατάδηλον; (b) the English answer is the standard rendering of the formula, so Literal at phrase level. "Yes" before a repeated verb (Ion 531a6) is the same question.

**ὃ βούλομαι λέγειν 'what I mean'** `idiom-boulomai` · hard  
ἆρα κατάδηλον … ὃ βούλομαι λέγειν; "Is it clear … what I am trying to say?" (Euthyphro 10b11–c1): “what I mean” L; “what I wish / want to say” L; “am trying (βούλομαι)” L. (S 1992)  
Links: John's rows keep ὅ, βούλομαι and λέγειν as word units: "what", "I am trying", "to say".
  
John: "am trying" Literal, the standard English for 'what I mean' (2026-12-14; GUIDE-BRIEF 2026-12-15).
  
**For John:** No grammar lists 'try' for βούλομαι (Smyth 1992a: 'wish, will'). If ὃ βούλομαι λέγειν is an idiom ('what I mean'), "what I am trying to say" is a standard English equivalent and Literal at phrase level (v6p rule 6). Word by word, "am trying" is outside βούλομαι's range and would be Loose. Question: make it a phrase with "am trying to say" Literal for the phrase, or keep word units with "am trying" Literal?

## Unit rules

**Two levels: phrase and word** `unit-phrase-word` · phrase  
ὑπὸ τῶν ἐμῶν κατηγόρων "by my accusers": ὑπό "by", ἐμῶν "my", κατηγόρων "accusers" (17a1–2); ὡς ἔπος εἰπεῖν οὐδέν "there is hardly a word": ἔπος "word", the phrase "there is hardly a" (17a4): “English that renders only the phrase as a whole ("there is hardly a")” Lo. (S )  
Links: A phrase (correlative pair, particle combination, idiom, preposition + object, vocative, genitive absolute, τυγχάνω + participle, answer formula, resumptive pair) groups its words. Each word keeps the English that renders it alone; English that renders only the phrase as a whole is the phrase's own, with its own call. A word with no English of its own needs no note when the phrase's note covers it.
  
John: Two-level alignment, phrase and word (2026-12-15; build_twolevel.py on Apology 17a1–6).
  
Check: No English word is both phrase-level and word-level; no Greek word is in two phrases.

**One English word, one unit; a Greek word repeated where the English has it once** `unit-one-word`  
εἴ τι γίγνεται ἤ τι πάσχει "if anything becomes or undergoes" (Euthyphro 10c1); λέγεται καὶ πιστεύεται "people say and believe it": “anything (first τι)” L; “people (first verb only)” S. (S )  
Links: An English word is in one unit only. A subject the English supplies for two verbs goes to the first. When the Greek repeats a word the English gives once, the English goes to the Greek word it stands beside in the English; the other gets a note.
  
John: 2026-12-15, v6p change 12 ('it gets messy otherwise').
  
Check: No English word index appears in two units' lists.

**Every Greek token and every English word accounted for** `unit-every-word`  
[ΣΩ.] … [Socrates.] speaker labels are not tokens or words (prompt_v6p TURNS): “English that serves no single Greek word: the 'free' list, with a note” S. (S )  
Links: Each Greek token is in one unit. Each English word is in one unit's Literal, Loose or Supplied list, or in 'free' with a note. A unit with no English has a note saying what the word means and does.
  
John: v5p aim (2026-12-13): a reader should see why English has no Greek and why Greek has no English.
  
Check: Every token in one unit; every English word in one list; a unit with no English and no note is flagged; the checker reports how many units it examined.

**Supplied against Loose; Supplied always with a note** `unit-supplied`  
ἐμαυτοῦ "my own identity": "identity" Loose (17a3); εἰσόμεθα "We shall know … about this": "about this" Supplied (Euthyphro 10a1); κατάδηλον "Is it clear": "Is it" Supplied, sc. ἐστί (10b11): “English spelling out the Greek form (person ending, tense, case, the infinitive's "that")” L; “English spelling out the sense of a Greek word that is there” Lo; “content from context, or a word the Greek leaves understood” S. (S )  
Links: Supplied is only for English with no Greek word behind it. A word the Greek leaves understood is Supplied, and the note names it with sc.
  
John: Step 0 changes 1–2 (2026-12-15); v6p change 5 ("identity", 2026-12-14).
  
Check: Every unit with a Supplied word has a note.

**Omitted clauses; two clauses paraphrased by one word** `unit-omitted-clause` · phrase  
ὡς σὺ λέγεις, left out by Fowler (Euthyphro 10d13); οὐκ ἄρα τὸ θεοφιλὲς ὅσιόν ἐστιν … οὐδὲ τὸ ὅσιον θεοφιλές "are not identical" (10d12–13): “identical (for ὅσιόν … οὐδὲ … θεοφιλές)” Lo. (S )  
Links: A clause the English leaves out entirely is one unit with one note; if any of its words has English, its words are units as usual; a longer omission is split at its clauses. When one English word paraphrases two clauses, the Greek words it stands for are one unit, Loose for that word, and the note gives both clauses.
  
John: v6p change 14 (2026-12-15).
  
Check: Adjacent units with no English and the same note are flagged for joining.

**Note style** `unit-note-style`  
ὀλίγου (sc. δεῖν) 'by a little', that is, 'almost'; τὰ τοιαῦτα 'such things' has no noun; Fowler adds "expressions": . (S )  
Links: Greek bare; its meaning in single quotes right after it, no comma; the translator's English in double quotes; sc. for an understood word; (Smyth N). A short plain sentence that names the English word and says what it does. No bare tags ('emphasis not expressed', 'noun the Greek implies'), and not just 'not rendered': give the word's meaning and job.
  
John: v6p changes 10–11 (2026-12-14).
  
Check: No Greek inside quotation marks; Smyth cited as (Smyth N); notes containing 'not expressed', 'not rendered', 'left out' or 'emphasis' with no single-quoted gloss are flagged.
