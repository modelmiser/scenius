# Fact-check of chapter-v4.md (the general discussion, Brussels, October 1927): third pass

Checked December 15, 2026. Scope: only the wording that is new or changed in
`chapter-v4.md` against `chapter-v2.md`. Unchanged wording was not re-checked. Accuracy
only; the prose is not reviewed. No other file was edited. Nothing was committed.

Line numbers are those of `chapter-v4.md`. "FC2" is `factcheck-v2.md`. "BV p." and
"PROC p." are printed pages of the preprint, read in this session. Every suggestion of
mine below is an unchecked claim until someone reads it against the page I cite.

## How the changed wording was found

Each file was joined into one line per paragraph. Then
`git diff --no-index --word-diff` of version 2 against version 4. The same was done for
version 3 against version 4, to confirm the header's "three small corrections". (The
`fmt -w 100000` form in the brief fails here: fmt rejects that width.)

## What I opened

| Source | Reached | How it was read |
|---|---|---|
| Bacciagaluppi and Valentini, arXiv quant-ph/0609184 | Yes, HTTP 200, 553 pages | Downloaded afresh. The text layer drops the letter "c", so pages were rendered at 200 dpi and machine-read (OCR). Read this way: preface pp. vii–x; BV pp. 3, 6–12, 15–24 and the chapter 1 endnotes; pp. 32, 93–94, 269–270; PROC pp. 281–282, 409, 435, 441–443, 476–478 (part), 485–490, 494–498. One page viewed as an image by eye: BV p. 93, to see where footnote mark b sits. Speaker headings for the general discussion were tallied from the text layer and the OCR |
| NOBEL biographical pages for Langmuir and Compton | Yes, 200 each | Page text, for "General Electric" and "Arthur" |
| `README.md`, `MISFITS.md`, `dossier.md` (section 1g and the rows on the photograph, the film and hydrogen), `factcheck-v2.md` (whole), `chapter-v3.md` | Local files | |
| Incumbent cells of `minton-1941/chapter-v6.md`, `seattle-1991/chapter-v5.md`, `homebrew-1975/chapter-v4.md` | Local files | For one cross-chapter sentence |

## What I could not open, or did not re-open

Nothing refused me. No paywall or login was met. These were **not re-opened**, so rows
that rest on them are checked only against FC2's detail rows:

- DAHN25, SCHOEN, HOWARD04, BOHR49, BORN75, RAC-IEB, AASERUD85, EB26. This covers
  rows 7, 56, 87 and part of 96 below.
- Anything in French, German or Dutch. Kramers's letter of March 28, 1928 (in Dutch),
  which holds the words "Nr. 18-23", was not seen. It is known only through BV's notes.
- The photograph and the film.
- BV p. 13 (Kramers as Bohr's collaborator) and BV pp. 153, 248–254, 268, 271–272. The
  changed wording that touches them was read against FC2 only.
- The full Ehrenfest letters; Heisenberg 1967; Bohr 1949 in the original.

Scratch files are in `scratch/fc3/` and
`scratch/dl/`. They will not survive a reboot.

## Counts

| Verdict | Count |
|---|---|
| FAITHFUL | 90 |
| OVERSTATED | 12 |
| WRONG TAG | 1 |
| MISREAD | 2 |
| NOT SUPPORTED | 0 |
| **Total changed claims** | 105 |

Eight of the FAITHFUL rows carry a note that leads to a small correction in Part 3
(rows 5, 18, 20, 35, 44, 62, 69, 71).

The three findings that matter most:

1. **Bohr's suggested cut is still misread (rows 30–31).** Both of BV's notes say he
   suggested leaving out the *whole* discussion after Born and Heisenberg's report, not
   its end. FC2 suggested "the end" and version 3 took that wording in unchecked.
2. **The closing paragraph's bracket says more than the quotation (row 100).** The
   editors link the replaced text to the view that Bohr "played a central role at the
   conference". They do not link it to the story of a duel that Bohr won.
3. **A new error made by joining two corrections (row 11).** "Out of it" now points at
   the first form of the theory. One of the two hydrogen papers used the second form.

---

## Part 1. Claim table

### Header and limits (lines 1–25)

| # | Changed wording (line) | Rests on | Verdict | Note |
|---|---|---|---|---|
| 1 | Outside resources is row 12, "added to the project's list on 2026-12-14" (3–4) | README, "History of this file" | FAITHFUL | |
| 2 | "three small corrections from a read-back on 2026-12-15" (5) | Diff of version 3 against version 4: the kind of occasion (84–87); "could meet" (308); the Rules cell's 1921 exception | FAITHFUL | Three, besides the row move and its two follow-ons (Slack cell, "Four things"). |
| 3 | "243 claims checked in version 2; 66 needed correction" (6) | FC2 counts: 47 + 4 + 8 + 7 = 66 | FAITHFUL | |
| 4 | "191 claims, 56 needing correction; 18 errors listed in the research file" (7–8) | FC2 rows 1–2 | FAITHFUL | |
| 5 | "The wording new in version 3 has not had its own check." (9) | True until this file | FAITHFUL | Now out of date. Version 5 should say this file checked it. |
| 6 | Quotations are in the editors' English, "except Dirac's, which is his own English, and Bohr's reply to Einstein, which is another editor's reconstruction from notes" (18–20) | PROC p. 490 note a: "Here we mostly follow the English version from Dirac's manuscript"; PROC p. 487 note: "a reconstruction of Bohr's remarks from notes by Verschaffelt ... interpolations in square brackets are by the editor of Bohr (1985), J. Kalckar" | FAITHFUL | The editors say "mostly". |

### What this is about (lines 27–97)

| # | Changed wording (line) | Rests on | Verdict | Note |
|---|---|---|---|---|
| 7 | "The model was Niels Bohr's, of 1913, as refined by Arnold Sommerfeld and others. [D]" (32–33) | FC2 row 11 (DAHN25; SCHOEN). BV p. 94: "the old Bohr-Sommerfeld theory" | FAITHFUL | DAHN25 and SCHOEN not re-opened. |
| 8 | "so the model worked for little beyond the lightest. [the gloss is ours and unchecked]" (35–37) | Labeled as unchecked | FAITHFUL | Still unchecked as physics. |
| 9 | "Two of its makers described the first step:" (41) | PROC p. 409, read: "After innumerable attempts ... one returned to the direct description of the phenomenon on the basis of its simplest empirical laws (Heisenberg [1])" | FAITHFUL | |
| 10 | "the first form of it gave up picturing the paths" (45) | Same; the chapter's own bullets | FAITHFUL | |
| 11 | "Two people got the spectrum of the lightest atom, hydrogen, out of it by calculation; their papers reached the journals in January 1926." (46–48) | Dossier line 307: "Pauli did this with the matrix method (received January 17, 1926), and Schrödinger with his wave equation (received January 27, 1926)"; FC2 row 18 | MISREAD | The dates are now right. But the sentence before now ends on "the first form of it", so "out of it" reads as matrix mechanics. Schrödinger's paper used the second form. Two fixes were joined and made a new error. |
| 12 | "For a single event it gave only odds, or said nothing at all." (52) | PROC p. 486, Einstein's two conceptions | FAITHFUL | It is a summary of rows 13–14, and so is Einstein's framing, not a neutral fact. |
| 13 | "On one, the theory says nothing about a single electron and describes only a great many together." (54–55) | PROC p. 486: "The theory gives no information about individual processes, but only about the ensemble of an infinity of elementary processes" | FAITHFUL | |
| 14 | "On the other, it gives for each spot on the film the chance that this electron is found there, and that is all it gives. [D]" (55–57) | PROC p. 486: "The theory claims to be a complete theory of individual processes"; \|ψ\|² "expresses the probability that at a given instant the same particle is present at a given point ... Here, the theory refers to an individual process and claims to describe everything that is governed by laws." PROC p. 487: "The second conception goes further than the first" | OVERSTATED | "That is all it gives" is not in Einstein's text. His second reading says the theory *claims to be complete*, and that it gives more than the first reading (conservation laws for single events, the straight tracks). The chapter's words turn a claim of completeness into a limit. |
| 15 | "On a modern reading of it, chance comes in only because nobody knows where the particles started. [D for the theory; R for the last sentence.]" (72–74) | BV p. 32: "it is now generally agreed that, with appropriate initial conditions, quantum physics may be accounted for by the deterministic dynamics" | FAITHFUL | The source says "with appropriate initial conditions". "Nobody knows where the particles started" is the writer's gloss on that. |
| 16 | "What each form said was happening differed plainly." (79–80) | The three bullets above it | FAITHFUL | A summary of the chapter's own bullets. No source says "plainly". |
| 17 | "In this project's terms the occasion is a gathering" (84–85) | README, "Rules of the form" | FAITHFUL | |
| 18 | "chosen because, of the occasions the researcher weighed, it has the most named speech written down near the time" (87–89) | Dossier 1g: nine candidates; "It is the only occasion with named speech from many people written down at the time"; of Como, "The Como proceedings were not looked for; this is a gap in my search, not a finding" | FAITHFUL | Two things still left out. The Como record was not looked for. And the printed speech was drafted and edited over thirteen months, which "near the time" hides. |

### How the room came to exist (lines 99–149)

| # | Changed wording (line) | Rests on | Verdict | Note |
|---|---|---|---|---|
| 19 | "For 1927 its scientific committee chose the subject and the guests, and the guests' travel within Europe was paid. [D]" (102–103) | BV pp. 10, 18, 20 | FAITHFUL | |
| 20 | "It was decided to invite Einstein to the 1924 meeting. In August 1923 he wrote to Lorentz that he would not take part while German scientists were excluded, and asked that no invitation be sent. [D]" (109–112) | BV p. 7: he "wrote to Lorentz that he would not participate in the Solvay conference because of the exclusion of the German scientists, and that he should please make sure that no invitation was sent". Note a: Van Aubel "objected strongly in 1923 to the possibility of Einstein being invited to the fourth Solvay conference, and resigned when it was decided to invite him". Endnote: "Einstein to Lorentz, 16 August 1923" | FAITHFUL | The two sentences read as decision first, letter second. BV do not give the order. |
| 21 | "Germany was expected to join the League of Nations, and did so that September." (115) | BV p. 8: "was going to join the League of Nations, but the details of the negotiations were problematic"; note a: "eventually joined the League in September 1926" | FAITHFUL | |
| 22 | "without going back to the committee, since both names were on a list it had drawn up" (135–136) | BV p. 12, Lorentz to Lefébure, August 27, 1927: "I need not consult the scientific committee because Mr Dirac and Mr Pauli were both on a list that we had drawn up last year" | FAITHFUL | The reason is Lorentz's own, in his own letter. |
| 23 | "In August 1927 Lorentz wrote ... and ... invited two of them" (133–137) | BV p. 12: "in late August, Lorentz decided ..."; "Lorentz invited Pauli on 5 September 1927 ... and Dirac sometime before 13 September 1927" | OVERSTATED | The letter is of August. The invitations went in September. The sentence gives one date for both. FC2 row 56 noted this and it was not taken up. |
| 24 | "The week before the conference he also invited Irving Langmuir" (137–138) | BV p. 18: "the week before the conference started, Lorentz extended the invitation to Irving Langmuir, who would happen to be in Brussels at the time" | FAITHFUL | |
| 25 | "of the General Electric research laboratory" (138) | NOBEL (Langmuir), opened: "entered the Research Laboratory of the General Electric Company at Schenectady" in 1909; PROC p. 282: "Professor I. Langmuir, of Schenectady" | FAITHFUL | Reference-grade, as for the other posts. Not in BV. |
| 26 | "who was visiting Europe" (138–139) | PROC p. 282: "visiting Europe, attended the meetings as a guest" | FAITHFUL | |
| 27 | "Kamerlingh Onnes" and "van Aubel" without first names (116, 146) | BV p. 8; PROC p. 282 | FAITHFUL | |

### How the record was made (lines 151–177)

| # | Changed wording (line) | Rests on | Verdict | Note |
|---|---|---|---|---|
| 28 | Kramers, "a collaborator of Bohr's, who also edited Bohr's own contributions to the earlier discussions" (159–160) | BV p. 23: "Bohr wanted Kramers's advice and help with the discussion contributions, and travelled to Utrecht for this purpose ... Kramers sent Verschaffelt the edited version of Bohr's contributions to the discussion after Compton's report ... and after Born and Heisenberg's report" | OVERSTATED | The source says Kramers gave advice and help and sent the edited version in. It does not say he did the editing. The wording is FC2's suggestion (row 66), taken in unchecked. |
| 29 | "Two things were changed on the way." (164) | BV pp. 22–24 | FAITHFUL | |
| 30 | "A third change was proposed and not made." (169) | BV p. 23 note c; BV p. 93 note b; PROC pp. 441–443 | OVERSTATED | A discussion is printed. That nothing was dropped from it is not shown. FC2 row 72 itself said "not made, or not in full". The same note names a second proposed cut, "Fowler's remark 9", which the chapter lists as not settled. So "not made" is too flat. |
| 31 | "Bohr suggested leaving out the end of the discussion that followed Born and Heisenberg's report" (169–170) | BV p. 23 note c, Kramers: Bohr suggested to "omit the whole final Born-Heisenberg discussion (Nr. 18-23)". BV p. 93 note b: "Bohr suggested to omit this entire discussion from the published proceedings." The mark b stands at the end of the paragraph that begins "The discussion is comparatively brief" (page viewed as an image) | MISREAD | Both notes say "whole" and "entire". Neither says "the end". FC2 took "this entire discussion" to mean the last few contributions because the mark follows the sentence about them. The plainer reading is the whole discussion after the report. One thing supports that: the printed discussion has six contributions (Dirac, Lorentz, Born, Dirac, Born, Bohr; PROC pp. 441–443), and "Nr. 18-23" is six numbers. That match is my observation and unchecked; the letter was not seen. |
| 32 | "which includes a remark of his own" (170–171) | PROC p. 443: "Mr Bohr. — The issue of the meaning of the arbitrary phases, raised by Mr Lorentz, is of very great importance" | FAITHFUL | BV p. 23: Kramers sent in the edited text of this very remark in the letter that passes on the suggestion to omit it. |
| 33 | "It is printed all the same. [D]" (171) | PROC pp. 441–443 | FAITHFUL | True of what is printed. See row 30 for the limit. |
| 34 | "notes by the secretary and by two participants, Kramers and O. W. Richardson" (174–175) | PROC p. 478 note: "notes (taken by Kramers and by Verschaffelt) in the Bohr archives"; "notes on the general discussion taken by Richardson". BV p. 23: "Some notes by Richardson also relate to Bohr's contributions". PROC p. 281: "O. W. Richardson, of London" | FAITHFUL | |
| 35 | "A group photograph was taken" (176) | BV p. 3: "Heisenberg, upon receipt of the conference photograph". Dossier 1.15 has "group" from a web caption marked "pointer" | FAITHFUL | BV has "the conference photograph". "Group" rests on a caption nobody checked. The sentence has no tag. |
| 36 | "Langmuir is reported to have shot a short film" (176–177) | BV p. 18 note: "To Langmuir we owe a fascinating 'home movie' of the conference" | OVERSTATED | "Short" is in nothing opened. The dossier (1.17) says its length was not found. |

### The occasion (lines 179–286)

| # | Changed wording (line) | Rests on | Verdict | Note |
|---|---|---|---|---|
| 37 | "The list of 29 places five of them in German cities: Göttingen, Berlin, Hamburg and Leipzig. [D; the count is ours.]" (186–187) | PROC p. 281, recounted: Born "of Göttingen", Debye "of Leipzig", Einstein "of Berlin", Pauli "of Hamburg", Planck "of Berlin" | FAITHFUL | Five people, four cities. Heisenberg is listed "of Copenhagen". |
| 38 | "the two reports on experiment, by W. L. Bragg and Arthur Compton" (190) | BV p. 20; BV p. 12, Compton: "seen from the experimental viewpoint"; NOBEL (Compton): "Arthur H. Compton" | FAITHFUL | "Arthur" is not in BV; it is on the reference page. |
| 39 | The report "said in its conclusion: 'we consider quantum mechanics to be a closed theory [geschlossene Theorie] ...'" (199–202) | PROC p. 435, word for word; BV p. 93: "The conclusion discusses quantum mechanics as a 'closed theory'" | FAITHFUL | The quotation starts mid-sentence. The cut front half limits the claim: "while we consider the last-mentioned enquiries, which relate to a quantum mechanical treatment of the electromagnetic field, as not yet completed [unabgeschlossen], we consider ...". The sense is not reversed. The Stakes cell's "the claim to have finished the theory" leans on the cut form. |
| 40 | "And Einstein had withdrawn his report." (202) | BV p. 15 | FAITHFUL | |
| 41 | "an instrument the record calls the Wilson cloud chamber" (225–226) | PROC p. 487: "the Wilson [cloud] chamber" | FAITHFUL | One word of the name is the editors' bracket. |
| 42 | "C. T. R. Wilson is on the conference list." (226–227) | PROC p. 281 | FAITHFUL | |
| 43 | "Dirac, 25, is printed after two further speakers." (253) | Headings: Lorentz (PROC p. 488), Pauli (p. 489), Dirac (p. 490) | FAITHFUL | Holds counted from Einstein or from Bohr's noted reply. |
| 44 | Lorentz: "There is then, it seems to me, a fundamental difference of opinion on the subject of the meaning of these choices made by nature." He goes on: "It is then indeterminism that you wish to erect as a principle." [D] (263–265) | PROC p. 496. Both sentences word for word. Between them, a new paragraph and one sentence: "To admit the possibility that nature makes a choice means, I think, that it is impossible for us to know in advance how phenomena will take place in the future." After them: "According to you there are events that we cannot predict, whereas until now we have always assumed the possibility of these predictions." | FAITHFUL | One sentence is cut and the cut is not marked. It does not reverse the sense. It does carry the step: "then" in the second quotation points back to it. The sentence after the second quotation does not change it either. |
| 45 | "Much of the rest of the printed discussion concerns photons and de Broglie" (267) | BV preface p. x: "of the 42 pages of general discussion, 15 contain discussion of de Broglie's theory" | FAITHFUL | |

### The scene behind the room; After (lines 288–354)

| # | Changed wording (line) | Rests on | Verdict | Note |
|---|---|---|---|---|
| 46 | "Inside two of the towns people could meet without arranging to." (308) | FC2 rows 131–132, 240 | FAITHFUL | |
| 47 | "Two of them put their dislike in writing." (321) | BV p. 142, by FC2 rows 136–138 | FAITHFUL | |
| 48 | "to three of his students and associates in Leiden" (328) | BV p. 270: "a letter to his students and associates in Leiden"; endnote: "Ehrenfest to Goudsmit, Uhlenbeck and Dieke, 3 November 1927" | FAITHFUL | |
| 49 | Heisenberg 1929, tag [D] added (341–342) | BV pp. 24, 269 | FAITHFUL | |
| 50 | Langevin "is reported to have called it later ... [R]" (342–343) | BV p. 24: "also described (by Langevin)"; endnote 100: "Quoted in Pelseneer, p. 50"; preface p. vii: "As Langevin later remarked" | FAITHFUL | |
| 51 | "revived in 1952 by a physicist named Bohm" (347) | BV p. 32: "elaborated by Bohm 25 years later (Bohm 1952a,b)" | FAITHFUL | |

### What is commonly said; Not settled (lines 356–421)

| # | Changed wording (line) | Rests on | Verdict | Note |
|---|---|---|---|---|
| 52 | "The record of the general discussion holds one exchange between them, and only half of it is printed." (358–360) | PROC pp. 485–488 and note | FAITHFUL | |
| 53 | "Bohr's reply ... survives in the secretary's notes." (360–361) | PROC p. 487 note | FAITHFUL | More exactly, in a 1985 reconstruction from them, as line 20 says. |
| 54 | "by one witness, Ehrenfest, in his letter of November 3" (363) | BV p. 270 | FAITHFUL | |
| 55 | "Bohr's own remarks were never supplied and were replaced at his request" (367–368) | BV p. 16 note: "he was unable to prepare an edited version of his comments in time"; BV p. 23 | FAITHFUL | Here "the sessions" keeps it to the general discussion. Compare row 98. |
| 56 | "Don Howard, a philosopher of science, finds, 'so far as I have been able to determine', that Heisenberg first used the term ..." (387–389) | FC2 row 162 | FAITHFUL | HOWARD04 not re-opened. |
| 57 | "What two of them did claim in Brussels, in writing" (389–390) | PROC p. 435 | FAITHFUL | |
| 58 | "A fifth claim is one that this chapter's main source was written against" (398) | BV preface p. viii: "Even the well-known exchange between Pauli and de Broglie has been widely misunderstood" | FAITHFUL | |
| 59 | "What Bohr said in his main statement, beyond fragments in other people's notes." (409–410) | PROC p. 478 note: "particularly fragmentary" | FAITHFUL | |
| 60 | "What 'Fowler's remark 9' was, which Bohr also suggested leaving out, and whether it was left out." (411–412) | BV p. 23 note c | FAITHFUL | |

### Driver sheet (lines 430–443), changed clauses only

| # | Cell and words | Rests on | Verdict | Note |
|---|---|---|---|---|
| 61 | Incumbent: the model "which two of its makers say was given up after 'innumerable attempts'" | PROC p. 409: the attempts "had proved inadequate, one returned to the direct description" | FAITHFUL | "Given up" is a fair short form of "one returned to". |
| 62 | Incumbent: "Bohr, whose model the older theory was, is printed and noted on the side of the new one." | Printed: PROC p. 516, Born: "Mr Bohr and I are of the opinion"; PROC p. 489, Pauli: "I am wholly of the same opinion as Mr Bohr". Noted: PROC p. 488: "Understand same view is held by Born and Heisenberg" | FAITHFUL | **Only in the sheet.** The history quotes none of these three. Line 384 has Born "contradicting Schrödinger" and leaves out the words "Mr Bohr and I". |
| 63 | Incumbent, evidence: "R for the reading of sides, which is ours" | | FAITHFUL | |
| 64 | Shelter: "no reporter appears in what was read; the source mentions observers and does not name them" | BV p. 18: "Both the number of actual participants and of observers was to be kept limited" | OVERSTATED | The source mentions observers once, in the plan of April 1926 ("was to be kept"). It does not say any came. The proceedings name five people who "attended" as guests or as the family's man (PROC pp. 281–282). **Only in the sheet:** the word "observers" is nowhere in the history. |
| 65 | Shelter: "A printed record the speakers could revise, and for which one did not supply his text." | BV p. 23 | FAITHFUL | |
| 66 | Shelter: "Shelter from critics: none shown." | Absence | FAITHFUL | |
| 67 | Slack: "university posts. Pay and terms not found. The fellowships are entered under Outside resources." | Lines 301–306 | FAITHFUL | |
| 68 | Rules: "invited no Germans or Austrians in 1921, with one exception, and no Germans took part in 1924" | BV p. 7 | FAITHFUL | |
| 69 | Rules: "Five of the 29 are listed from German cities." Evidence: "That each of the five could not have come earlier is not shown" | Row 37. BV p. 7 note a: it was decided to invite Einstein in 1923 | FAITHFUL | For one of the five the opposite is shown, in the chapter's own line 109: Einstein was to be invited in 1924 and asked not to be. |
| 70 | Tools: "stenographed notes, it appears, typed and sent to speakers" | BV p. 23 | FAITHFUL | |
| 71 | Tools: "reports sent out before the meeting" | BV p. 19: "managing to mail on time to the participants at least Compton's and Born and Heisenberg's reports, if not all of them" | FAITHFUL | The history (line 198) has one report sent. The plural is **only in the sheet**. |
| 72 | Tools: "a camera and, by report, a film camera"; "the Wilson cloud chamber" | Lines 176–177, 226 | FAITHFUL | |
| 73 | Density: "letters and visits, some on outside money; no chance meeting between towns was found" | Lines 311–319 | FAITHFUL | An absence, and said as one. |
| 74 | Density: "the guests in one hotel for the week. By one account of about forty years later, talk went on at the hotel breakfast, on the walk and at supper." | BV p. 20; BV p. 270, Heisenberg 1967, read: "at breakfast in the hotel ... walked together from the hotel to the conference building ... at the supper table" | FAITHFUL | The same account has a fourth setting, "at lunch time ... between Bohr and the others from Copenhagen". |
| 75 | Density, evidence: "D for Copenhagen and the hotel. R for the seminar and the later account" | | FAITHFUL | |
| 76 | Filter: "a first list by the chairman, comments from one adviser, then the committee's decision" | BV pp. 17–18 | FAITHFUL | |
| 77 | Filter: "three names added late by the chairman, two of them from the committee's own list" | BV pp. 12, 18 | FAITHFUL | "A list that we had drawn up last year" is Lorentz's own description. |
| 78 | Filter: "Two participants had called the theory 'closed'" | PROC p. 435 | FAITHFUL | |
| 79 | Connectors: "Fowler: Heisenberg's proofs to Dirac in Cambridge." | Line 296 | FAITHFUL | |
| 80 | Stakes: "for Einstein, his standing in a field he said he had not kept up with" (tag D) | He said so: PROC p. 485, "I have not entered deeply enough into the essence of quantum mechanics"; BV p. 15, "I have not been able to participate as intensively in the modern development of quantum theory as would be necessary". That his standing was at stake: nothing | WRONG TAG | D covers only "he said he had not kept up". That his standing was what he stood to lose is the writer's inference, so R. The README asks for stakes "from their own words"; no word of his about standing was read. **Only in the sheet:** the history never says his standing was at stake. |
| 81 | Stakes: Ehrenfest: "pro Bohr and contra Einstein". (tag D) | BV p. 270: "I am almost without reservation pro Bohr and contra Einstein" | OVERSTATED | "Between two friends" is gone, as FC2 row 206 asked. The cut before the hedge is still there. The cell says more than the sentence it is cut from. |
| 82 | Record: "the secretary's and two participants' notes" | Row 34 | FAITHFUL | |
| 83 | Record: "note-takers whose employer is not shown, then for the most part the speakers themselves, then two editors" | BV p. 23 | FAITHFUL | |
| 84 | Record: "One speaker's text was never supplied and was replaced at his request." | BV pp. 16, 23–24 | FAITHFUL | |
| 85 | Outside resources, room: "an industrialist's endowment paid the guests' travel and hospitality" (tag D) | BV p. 20: "The participants were guests of the administrative commission and all travel expenses within Europe were met"; BV p. 6: the institute "which Solvay had endowed for thirty years"; BV p. 20: "a dinner invitation from Armand Solvay" | OVERSTATED | Three faults. "Within Europe" is dropped; the history has it (line 103), and two of the guests came from America. No source read says the endowment was the payer; that is a short inference (FC2 row 223 said so), so not plain D. And "hospitality" is **only in the sheet**: the history says who stayed and ate where, not who paid. |
| 86 | Outside resources: "Who paid for the note-takers and the volume is not shown." | Absence | FAITHFUL | |
| 87 | Outside resources, scene: "a Rockefeller board granted $40,000 to Bohr's institute and paid for fellowships; a banker paid for one assistantship" | Lines 315–319; FC2 rows 134–135 | FAITHFUL | RAC-IEB and SCHOEN not re-opened. |

### Luck (lines 445–451)

| # | Changed wording | Rests on | Verdict | Note |
|---|---|---|---|---|
| 88 | "Lorentz died before the editing was done, and at least two of his remarks were completed by another hand. [D]" | BV p. 22: "died suddenly on 4 February, before the editing work was complete"; BV p. 23: Kramers "specifically completed two of Lorentz's contributions" | FAITHFUL | The source says two. The README wants luck to have "changed the outcome"; the note does not say what this changed. |
| 89 | "Einstein's withdrawal of his report, and the death that opened a committee seat for him, are entered as colour: nothing read shows either changed the outcome." | BV p. 8: Lorentz "hoped this would encourage the German scientists to accept the invitation"; BV p. 18: Einstein "suggested Fermi or Langevin as possible substitutes"; BV p. 16: the final programme has no report in its place | FAITHFUL | An absence in what was read, and said as one. The one thing read is Lorentz's hope, not a result. |

### What has no row (lines 453–477)

| # | Changed wording | Rests on | Verdict | Note |
|---|---|---|---|---|
| 90 | "Four things are logged in the project's `MISFITS.md`" | Four rows in the file | FAITHFUL | |
| 91 | "in its conclusion calls it 'a closed theory'" | Row 39 | FAITHFUL | |
| 92 | "the thinness of theoretical physics in France, beside which de Broglie worked alone; nobody is shown moving in" | BV p. 32, read: "there was very little activity in theoretical physics ... All this seems to have suited de Broglie's rather solitary temperament" | FAITHFUL | Still stated here first. The history has only "worked essentially alone in Paris". |

### What the sheet shows (lines 479–509)

| # | Changed wording | Rests on | Verdict | Note |
|---|---|---|---|---|
| 93 | "No verdict is printed, and two participants had called the theory closed in writing before the discussion." | PROC pp. 435, 519; BV p. 19 | FAITHFUL | |
| 94 | "The story of the week as a duel that Bohr won is not in the printed record." | BV p. 270: "the published proceedings (in which Bohr and Einstein are mostly silent)"; PROC pp. 476–519 | FAITHFUL | An argument from what a record leaves out. The next sentences say who shaped the record, as the rule asks. |
| 95 | "It comes from one letter written five days later by a witness who declares for Bohr" | BV p. 270, the Ehrenfest extract; "This letter has often been taken as representative of the conference" | FAITHFUL | |
| 96 | "and from Bohr's and Heisenberg's accounts of 22 and about 40 years later" | BV p. 269: "it seems rather clear that the standard (and unbalanced) version of events was propagated in particular by Bohr and Heisenberg, especially through their writings decades later"; BV p. 270: Heisenberg "some 40 years later": "a duel between Einstein and Bohr" | OVERSTATED | "It comes from" is stated flat. It is the main source's judgment, hedged there ("it seems rather clear", "in particular"). No popular account was opened (line 96), so the project cannot say on its own where the story comes from. The bracket at the end covers only the last sentence. |
| 97 | "The printed record was made from stenographed notes, for the most part by its speakers, and by an editor" | BV p. 23: "stenographed notes appear to have been taken ... From these, Verschaffelt then edited the final version, with some help from Kramers" | OVERSTATED | The hedge "appear" is kept at lines 156, 436 and 441 and dropped here. "An editor" here is "two editors" in the Record cell. |
| 98 | "and Bohr's own remarks are not in it" | BV p. 269: "to replace his remarks in the general discussion". BV p. 23: Bohr's contributions after Compton's report and after Born and Heisenberg's report are printed (PROC p. 443 read) | OVERSTATED | "It" is the printed record of the week. Bohr's remarks in the general discussion are missing from it. His remarks in earlier discussions are in it, as line 160 of the chapter says. |
| 99 | The editors "say that the paper printed in their place 'has no doubt contributed to the common view that Bohr played a central role'" | BV p. 269, read: "This misunderstanding seems to have arisen because, at Bohr's request, a translation of his Como lecture appears in the published proceedings, to replace his remarks in the general discussion; and this has no doubt contributed to the common view that Bohr played a central role at the conference, when in fact it is clear from the proceedings that at the official meetings both he and Einstein played a rather marginal role." | FAITHFUL | Word for word. "This" in the source is the Como paper standing in the volume at Bohr's request, so the chapter's subject is fair. The quotation is cut before "at the conference, when in fact ...". The rest does not reverse it; it sharpens it. |
| 100 | "[D that they say so. That judgment is the main source's, and it is the only link found between the editing of the record and the later story.]" | Same passage | OVERSTATED | The summary says more than the quotation. "The later story" in this paragraph is the duel that Bohr won. The editors link the replaced text to two other things: the mistaken belief that the general discussion followed "Bohr's report", and the view that Bohr "played a central role at the conference". They do not link it to the duel or to who won. The duel story they put down to the Ehrenfest letter and the two late accounts. |
| 101 | "contact was by letter and visit, and some of the visits were paid for by a foundation" | Lines 311–319 | FAITHFUL | |
| 102 | "In the earlier chapters the participants are on record as leaving something, disliking it or being shut out of it." | Incumbent cells: Minton's v6, "Clarke fired, Hill's band failed"; Homebrew v4, "As buyers the members are on record as shut out"; Seattle v5, "a move toward pop, which Cobain was saying openly" | FAITHFUL | Checked against the three cells only. Seattle is the weakest fit: a move away, said openly. |
| 103 | "Bohr, whose model the older theory was, took the side of the new. [R, our reading.]" | Row 62 | FAITHFUL | |
| 104 | Density paragraph, with "[R for Göttingen.]" and "[R]" | Rows 73–75 | FAITHFUL | |
| 105 | "those of its makers whose posts were found held university posts" | Lines 301–306 | FAITHFUL | |

Rows 63 and 75 are evidence-column notes and row 104 repeats rows 73–75. All 105
rows are counted.

---

## Part 2. The chapter against the README rules (changed wording only)

**Facts stated first or only in the driver sheet.** Five:

1. Bohr "is printed ... on the side of the new one" (Incumbent). The printed words are
   Born's "Mr Bohr and I are of the opinion" (PROC p. 516) and Pauli's (p. 489). Neither
   is in the history. Row 62.
2. "The source mentions observers" (Shelter). Row 64.
3. Einstein's "standing" as what he stood to lose (Stakes). Row 80.
4. That the endowment paid for "hospitality" (Outside resources). Row 85.
5. "Reports", plural, sent out before the meeting (Tools). Row 71.

Also first stated after the history: the thinness of theoretical physics in France
(row 92). FC2 raised it and it stands.

**A summary that says more than the quotation under it.** Three: row 14 ("and that is
all it gives"), row 100 (the bracket on the closing quotation), row 81 ("pro Bohr and
contra Einstein" without "almost without reservation").

**A quotation cut where the next sentence changes its meaning.** None found in the
changed wording. Three cuts were read through:

- The closing quotation (row 99). The words after the cut do not reverse it.
- Lorentz's two sentences (row 44). One sentence is cut between them and the cut is
  not marked. The sense holds.
- "closed theory" (row 39). The front of the sentence is cut. It limits the claim and
  does not reverse it.

**An argument from what a record leaves out that does not say who shaped the record.**
None found in the changed wording. Row 94 says who shaped it. Rows 66, 73 and 89 are
absences in what was read and say so.

**Fact-checker's wordings taken in unchecked.** Two came through from FC2 and are
wrong or too strong: "the end of the discussion" (row 31; FC2 rows 69 and 72) and "who
also edited Bohr's own contributions" (row 28; FC2 row 66). A third, FC2's rewritten
closing paragraph, came through nearly word for word and holds except at rows 96–98
and 100, where the chapter's own additions or FC2's own short cuts say too much.

---

## Part 3. Corrections, with exact replacement wording

Most serious first. Each replacement is my suggestion and is unchecked until read
against the page cited.

1. **Bohr's suggested cut (lines 169–171; rows 30–31).** Replace
   "A third change was proposed and not made. Bohr suggested leaving out the end of the
   discussion that followed Born and Heisenberg's report, which includes a remark of his
   own. It is printed all the same. [D]" with:
   "A third change was proposed. Bohr suggested leaving out the whole discussion that
   followed Born and Heisenberg's report, which includes a remark of his own. A
   discussion of that report is printed all the same. [D]" (BV p. 23 note c; p. 93
   note b; PROC pp. 441–443.)

2. **The closing bracket (lines 489–491; row 100).** Replace
   "[D that they say so. That judgment is the main source's, and it is the only link
   found between the editing of the record and the later story.]" with:
   "[D that they say so. That judgment is the main source's. It links the editing of
   the record to the view that Bohr was central at the conference. Nothing read links
   it to the story of a duel.]" (BV p. 269.)

3. **Where the duel story comes from (lines 483–485; row 96).** Replace
   "It comes from one letter written five days later by a witness who declares for
   Bohr, and from Bohr's and Heisenberg's accounts of 22 and about 40 years later." with:
   "The sources found for it are one letter written five days later by a witness who
   declares for Bohr, and Bohr's and Heisenberg's accounts of 22 and about 40 years
   later. The main source says the story was spread "in particular" by those two."
   (BV pp. 269–270.)

4. **The record and Bohr's remarks (lines 485–487; rows 97–98).** Replace
   "The printed record was made from stenographed notes, for the most part by its
   speakers, and by an editor, and Bohr's own remarks are not in it." with:
   "The printed record was made, it appears, from stenographed notes, for the most part
   by its speakers, and by two editors, and Bohr's remarks in the general discussion
   are not in it." (BV p. 23; p. 269.)

5. **Hydrogen (lines 46–48; row 11).** Replace
   "Two people got the spectrum of the lightest atom, hydrogen, out of it by
   calculation; their papers reached the journals in January 1926." with:
   "Two people got the spectrum of the lightest atom, hydrogen, by calculation, one
   with this first form and one with the second form described below; their papers
   reached the journals in January 1926." (Dossier line 307; SCHOEN, by FC2 row 18.)

6. **Einstein's second reading (lines 55–57; row 14).** Replace
   "On the other, it gives for each spot on the film the chance that this electron is
   found there, and that is all it gives. [D]" with:
   "On the other, it gives for each spot on the film the chance that this electron is
   found there, and it claims to be a complete account of the single event. [D]"
   (PROC p. 486: "claims to be a complete theory of individual processes".)

7. **Stakes cell, Einstein (line 440; row 80).** Either cut the clause, or replace
   "for Einstein, his standing in a field he said he had not kept up with" with:
   "Einstein said he had not kept up with the field; what he stood to lose is not on
   record", and change the cell's tag to "D for the words quoted. R for any reading of
   what was at stake". If the clause stays as it is, say it once in the history first.

8. **Stakes cell, Ehrenfest (line 440; row 81).** Replace
   'Ehrenfest: "pro Bohr and contra Einstein".' with:
   'Ehrenfest: "almost without reservation pro Bohr and contra Einstein".' (BV p. 270.)

9. **Outside resources cell (line 443; row 85).** Replace
   "an industrialist's endowment paid the guests' travel and hospitality" with:
   "the guests' travel within Europe was paid, and they were guests of the institute's
   administrative commission; the institute ran on an industrialist's endowment", and
   change the tag to "D. That the endowment was the payer is our inference". (BV pp. 6,
   20.) Add the words "guests of the administrative commission" to the history at
   line 103 so that the sheet does not state it first.

10. **Shelter cell (line 433; row 64).** Replace
    "the source mentions observers and does not name them" with:
    "the plan of 1926 speaks of keeping the number of observers small; whether any came
    is not shown". (BV p. 18.) Say the same once in the history, or cut it from the
    sheet.

11. **Kramers and Bohr's text (lines 159–160; row 28).** Replace
    "who also edited Bohr's own contributions to the earlier discussions" with:
    "who also helped Bohr with his contributions to the earlier discussions and sent
    the edited text in". (BV p. 23.)

12. **Bohr's side, in the history (line 384; row 62).** So that the Incumbent cell does
    not state it first, replace
    "and Born is printed as contradicting Schrödinger. [D]" with:
    'and Born is printed as contradicting Schrödinger, in the words "Mr Bohr and I are
    of the opinion". [D]' (PROC p. 516.)

13. **Lorentz's August letter (lines 133–137; row 23).** Replace
    "and, without going back to the committee, since both names were on a list it had
    drawn up, invited two of them" with:
    "and that he need not go back to the committee, since both names were on a list it
    had drawn up. In September he invited two of them". (BV p. 12.)

14. **Lorentz's two sentences (lines 264–265; row 44).** Replace
    'He goes on: "It is then' with 'A sentence later: "It is then'. (PROC p. 496.)

15. **Small ones.**
    - Line 177 (row 36): "a short film" → "a film".
    - Line 176 (row 35): "A group photograph was taken" → "A conference photograph was
      taken" (BV p. 3).
    - Line 198 or line 436 (row 71): make them agree. Either "reports sent out" → "a
      report sent out" in the Tools cell, or in the history "Born and Heisenberg's
      written report, sent to the participants beforehand" stays and the cell follows it.
    - Line 435, evidence column (row 69): "That each of the five could not have come
      earlier is not shown" → "That any of the five could not have come earlier is not
      shown; one, Einstein, was to be invited in 1924".
    - Lines 87–89 (row 18): after "near the time" add ", though it was edited for
      thirteen months; the record of the Como meeting of September 1927 was not looked
      for".
    - Lines 109–110 (row 20): "It was decided to invite Einstein to the 1924 meeting."
      → "In 1923 it was decided to invite Einstein to the 1924 meeting; the order of
      that decision and his letter is not given."
    - Line 9 (row 5): the header should now say that the wording new in versions 3 and
      4 was checked in `factcheck-v3.md`.

## Counts by verdict

| Verdict | Count |
|---|---|
| FAITHFUL | 90 |
| OVERSTATED | 12 |
| WRONG TAG | 1 |
| MISREAD | 2 |
| NOT SUPPORTED | 0 |
| **Total** | 105 |

OVERSTATED: rows 14, 23, 28, 30, 36, 64, 81, 85, 96, 97, 98, 100. MISREAD: rows 11,
31. WRONG TAG: row 80. On a stricter reading rows 18 and 69 would be OVERSTATED too;
they are counted FAITHFUL with a fix.

## What I could not check

- **Whether "Nr. 18-23" is the whole printed discussion on PROC pp. 441–443.** Six
  numbers and six printed contributions match. The Dutch letter was not seen. So
  correction 1 rests on BV's two notes, which both say "whole" or "entire".
- **Whether anything was dropped from that discussion, and what "Fowler's remark 9"
  was.**
- **Sources not re-opened** (listed at the top). Rows 7, 56 and 87 rest on FC2's
  detail rows alone. Row 96's "22 years" and what Bohr's 1949 account says about a
  winner were not re-read.
- **The first names "Niels", "Arnold" and "Arthur"** are from reference pages or FC2's
  quotations, not from BV. "Arthur" was confirmed on the NOBEL page. The other two were
  not re-opened.
- **The physics of the glosses** (helium; the modern reading of the pilot wave; my
  own replacement in correction 6). Checked against the sources' words only.
- **Page images.** One page was viewed by eye (BV p. 93). The rest was machine-read
  from page images made in this session. A misread letter or a dropped footnote mark is
  possible. Footnote marks are dropped by the OCR as a rule, which is why p. 93 was
  viewed.
- **Unchanged wording.** Not in scope. FC2's corrections to wording that version 4
  left alone were not audited, except where a changed clause touched them (row 81).
