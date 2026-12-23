# Fact-check: `draft-v1.md` (Brussels 1927, the general discussion)

Checked 2026-12-14 against `dossier.md` (Pass A) and against re-opened sources (Pass B).
Accuracy only; prose not reviewed. The draft and the dossier were not edited.
Line numbers are those of `draft-v1.md`. Source keys and row numbers are the dossier's.
"BV p." is the printed page of Bacciagaluppi and Valentini; the PDF page is that plus 18
(confirmed: printed p. 281 is PDF page 299).

## How Pass B sources were reached (read this before trusting a verdict)

- **BV / PROC (arXiv quant-ph/0609184), downloaded and read directly.** The dossier says
  the preprint "has no usable text layer". The file arXiv serves today (553 pages, produced
  by Ghostscript on November 26, 2024) **does have a text layer**. It drops every letter
  "c" and the "fi"/"ff" ligatures ("physi s onferen e", "di ulties"), but it is continuous
  and searchable. Three grades are used below:
  - **image**: I rendered the page and looked at it. Thirteen pages: BV pp. 8, 9, 20, 21,
    22, 23, 270; PROC pp. 281, 485, 488, 494, 496, 501.
  - **text layer**: read in the PDF's own text, mentally restoring the dropped letters. Used
    for the whole of chapter 1 with its archival endnotes (pp. 3–29), the whole general
    discussion with its endnotes (pp. 476–522), and searched passages elsewhere (preface;
    pp. 31, 94, 141–142, 145, 248–254, 268–273, 279–280, 399, 407–409, 435–436, 441, 471).
    Where a text-layer reading was also checked on an image, the two agreed every time.
  - **not read**: the rest of the book.
- **Downloaded and read as page text, no summarizing tool in between:** EB26 (Physics
  Today reprint), BOHR49 (the marxists.org transcription), DAHN25, HOWARD04 (PDF text),
  AASERUD85 (PDF text, two-column and partly scrambled), RAC-IEB, RAC-PHYS, SCHOEN (PDF
  text), BORN75 (PDF text), LEIDEN, and nine NOBEL pages (Lorentz, Bohr, Born, Heisenberg,
  Pauli, Dirac, Schrödinger, de Broglie, Einstein). Every one returned HTTP 200.
- **Not attempted:** the AIP oral histories and the Einstein Papers (the dossier records a
  403 and a subscription wall; I did not retry), the French proceedings, UNLV, Wikipedia,
  the photograph, the film, and the NOBEL pages for the other eight participants.
- **No source refused me.** "COULD NOT OPEN" below therefore means a source that exists
  only behind BV's extract or that I did not attempt, and each such row says which.
- Arithmetic (weekdays, ages, intervals, distances) was redone by script, not by hand.
- Page images are in `scratch/bv/img/` (a session
  directory; it will not survive a reboot).

## Counts

**Pass A (191 claims):** FAITHFUL 135 · OVERSTATED 44 · WRONG TAG 4 · MISREAD 2 · NOT IN DOSSIER 6

**Pass B (84 checks):** CONFIRMED 66 · WRONG 14 · COULD NOT OPEN 4

In Pass B, "WRONG" covers three kinds, and each row says which: the dossier's wording says
more than the page (6: B1, B23, B29, B44, B51, B80), the dossier left out a sentence or note
on the same page that changes the claim (3: B15, B39, B40), or a plain slip of arithmetic,
page number or transcription (5: B5, B24, B42, B49, B71). In no case
were quoted words invented.

---

## Pass A: draft against dossier

A verdict here is against the dossier only. Where the draft is faithful to a dossier row
that is itself wrong, the verdict is FAITHFUL and the note points to Pass B.

### Header and "What this is about" (lines 1–69)

| # | Draft words (line) | Dossier row | Verdict | Note and fix |
|---|---|---|---|---|
| A1 | Tag definitions; "Remembered speech is [R] even when the wording is exact" (3–6) | 0 | FAITHFUL | |
| A2 | Limit 1: one book, "read from a free preprint by machine recognition of page images"; nobody saw the French volume, an archive or a letter in its original; quotations are the editors' English "unless marked" (8–13) | 0 | FAITHFUL | See B1: the preprint has a text layer. Three things are not translations from the printed French and could be marked: Dirac's statement (his English), the first four paragraphs of Einstein's (from his German manuscript), and Born and Heisenberg's report (from their German typescript, PROC p. 407 note, text layer). |
| A3 | Limit 2: the book argues a case (14–15) | 0 | FAITHFUL | |
| A4 | Limits 3 and 4: interviews and Einstein's papers not opened; photograph and film not looked at (15–17) | key; 8a | FAITHFUL | |
| A5 | "By the early 1920s physicists pictured an atom as electrons circling a nucleus on certain allowed orbits ... adding special rules to ordinary mechanics. [D]" (21–23) | 3b, first bullet | FAITHFUL | The dossier marks this as its own paraphrase and gives no date; "By the early 1920s" is the draft's. The passage is on BV p. 94, not pp. 96–97 (B62). |
| A6 | "This worked for hydrogen." (23) | none | NOT IN DOSSIER | Inferred from the next quotation. Cut, or keep only the quotation. |
| A7 | "could not accurately model the spectra of anything heavier than ionized helium" [D] (23–25) | 3b; DAHN25 | FAITHFUL | Word for word. |
| A8 | Light as wave in some experiments, particles in others [D] (25–27) | 3b, fourth bullet | FAITHFUL | The dossier calls this a paraphrase of BV p. 13. A closer support is Compton's own words quoted on BV p. 12 (text layer): Bragg "has just discussed a whole series of radiation phenomena in which the electromagnetic theory is confirmed"; Compton was left "pleading the opposing cause". |
| A9 | "Between July 1925 and March 1927 a new theory replaced the old one." (29) | sec. 3 | OVERSTATED | The two dates are the received dates of two papers (July 29, 1925; March 23, 1927). No row says the old theory was "replaced" by March 1927, and de Broglie's fuller theory is May 1927. "Between July 1925 and spring 1927 the papers that made the new theory appeared" (sec. 3). |
| A10 | "It stopped trying to picture orbits and worked from what can be measured. [D]" (30–31) | 3b; I1 | FAITHFUL | |
| A11 | "It gave the hydrogen spectrum by calculation. [D]" (31) | 3b; SCHOEN | FAITHFUL | |
| A12 | "In the words of one of its makers, 'the only information given by the theory is that the probability' of each outcome is such-and-such. [D]" (32–34) | 1.28; 3b | FAITHFUL | The speaker is Dirac, in the general discussion. Fragment exact. |
| A13 | Three forms were presented at the meeting (36–37) | 3b table | FAITHFUL | |
| A14 | Matrix mechanics bullet [D] (39–43) | 3b table | FAITHFUL | "No picture of what an electron does between measurements" is the researcher's plain-words gloss, not a quotation. |
| A15 | Wave mechanics bullet; "Schrödinger hoped the waves were the whole story" [D] (44–46) | 3b table | FAITHFUL | Same caution: a paraphrase of BV pp. 139–146. |
| A16 | Pilot-wave bullet [D] (47–49) | 3b table | FAITHFUL | Paraphrase of BV pp. 30–33. |
| A17 | "In spring 1926 three people showed independently that the first two give the same results." [D] (51–52) | 3b; sec. 3 | OVERSTATED | The dossier marks the strong form DISPUTED. BV's verb is "clarified" (p. 141, text layer), and Eckart "submitted his paper in June 1926" (DAHN25). "In the first half of 1926 three people argued independently that ..." |
| A18 | "Historians now judge those proofs incomplete." (52) | 3b | OVERSTATED | The quotation covers two of the three: "both Eckart's and Schrödinger's proofs were incomplete" (DAHN25). Nothing is said of Pauli's letter. One source. |
| A19 | Agreement on the mathematics did not bring agreement on meaning (53) | 3b; BV p. 94 | FAITHFUL | |
| A20 | "twenty-nine people met for six days in Brussels ... invitation-only ... paid for from the fortune of the industrialist Ernest Solvay. [D]" (55–57) | 1.1, 1.11, 1.13 | OVERSTATED | This uses the list of the week as a statement of who met, and for how long. By the editors' schedule most were in Paris on Thursday (1.8). "The proceedings name 29 people as taking part in a conference dated October 24 to 29" (PROC pp. 281–282). |
| A21 | The general discussion "held by the best reconstruction" on Friday afternoon and Saturday morning (57–59) | 1.7 | FAITHFUL | It is the only reconstruction in the dossier, and its authors call it "tentative". Drop "best". |
| A22 | A sample, which "fits that term badly in one way" (59–61) | sec. 1 "Kind of night"; N1 | FAITHFUL | |
| A23 | "It was the only time the rival versions were argued side by side in front of nearly everyone concerned." (61–62) | sec. 1 "Kind of night" | OVERSTATED | The dossier asserts "the first and only time ... before the whole cast" with no source. BV's preface says only that three theories "were presented and discussed on an equal footing" (text layer). "Nearly everyone concerned" is contradicted by the dossier's own 2c (Jordan, Sommerfeld, von Neumann, Eckart absent) and by line 82–83 (no record of who was in the room). No row shows there was no other such occasion; Como (September 1927) was not researched (1g). Replace with BV's sentence, attributed. |
| A24 | The four claims of the usual telling (64–69) | 5.1, 5.2, 5.3, 5.5 | FAITHFUL | |

### "One occasion" (lines 71–171)

| # | Draft words (line) | Dossier row | Verdict | Note and fix |
|---|---|---|---|---|
| A25 | "held its sessions in Brussels on the premises of the institute from 24 to 29 October 1927" [D] (73–74) | 1.1 | FAITHFUL | Word for word (image). |
| A26 | The institute was housed in the Institute of Physiology in the Parc Léopold [D] (74–75) | 1.2 | FAITHFUL | |
| A27 | Nothing names the room "beyond the fact that it had a blackboard" (75–76) | 1.3, 1.31 | FAITHFUL | The blackboard itself rests on the report tagged [R] at line 171. Say so here. |
| A28 | "The guests slept at the Hôtel Britannique and ate at the institute, where catering had been arranged for 50 to 55 people. Their travel within Europe was paid. [D]" (76–78) | 1.2, 1.4, 1.5 | OVERSTATED | The quotation is a plan and is partial: "Other meals were going to be taken at the institute". Heisenberg's memory (1.42) has breakfast "in the hotel". "They stayed at the Hôtel Britannique; other meals were to be taken at the institute, where catering for 50–55 had been arranged" (BV p. 20). |
| A29 | "The proceedings name 29 people. One was a woman, Marie Curie. [D]" (80) | 1.11, 1.18 | FAITHFUL | Recount: 1 + 22 + 1 + 3 + 1 + 1 = 29. Holds. |
| A30 | Lorentz, 74, "a Dutch physicist who had chaired every one of these conferences since the first in 1911" [D] (80–82) | 2a; C1(c); timeline 1911 | FAITHFUL | The dossier asserts this at C1(c) but quotes nothing that says "every". The support is in a source it cites elsewhere: "Until his death he was Chairman of all Solvay Congresses" (NOBEL, Lorentz). Age holds. |
| A31 | "That list is for the week. No record says who sat in the room on Friday or Saturday." (82–83) | 1.13 | FAITHFUL | "No record read". |
| A32 | "Nineteen people are printed as speaking in the general discussion; Curie is not among them. [D]" (83–84) | 1.14, 1.18 | FAITHFUL | Recounted from the speaker headings, pp. 476–519: 19. Holds. Curie does speak earlier in the week (B7). |
| A33 | Five reports, three on the new theory, with days [R] (86–89) | 1.7 | FAITHFUL | |
| A34 | Thursday in Paris, back Friday morning [R] (89–90) | 1.7, 1.8 | FAITHFUL | |
| A35 | "one letter of the time speaks of a general discussion 'of Thursday'" (90–92) | 1.8 | OVERSTATED | The dossier gives the letter no date. BV's endnote does: "Kramers to Verschaffelt, 23 March 1928" (BV p. 29, note 83, text layer). That is five months later, written during the editing. "A letter of March 1928 from Kramers to the secretary". |
| A36 | "Three languages were probably in use." under [D] (94) | 1.36 | WRONG TAG | Dossier: RECONSTRUCTED (the editors' "presumably"). Split the tag. |
| A37 | "Lorentz interpreted. [D]" (94) | 1.38 | FAITHFUL | |
| A38 | Lorentz's opening, three quotations [D] (96–100) | 1.23 | FAITHFUL | Word for word; the first two sentences are consecutive in the source, so "he said" between them cuts nothing. |
| A39 | His closing questions [D] (100–102) | 1.23 | FAITHFUL | |
| A40 | Bohr, 42; the one printed line [D] (104–106) | 1.34 | FAITHFUL | The 1928 volume adds "(see the preceding article)" (PROC p. 478 note). |
| A41 | Born, 44; the cloud-chamber puzzle "credited to Einstein" [D] (108–112) | 1.24 | FAITHFUL | |
| A42 | Einstein, 48; "the one long statement of his that is in the record"; opening sentence [D] (114–117) | 1.25 | FAITHFUL | The opening as quoted is from the German manuscript. The printed French reads "I must apologise for not having gone deeply into quantum mechanics" (dossier 1.25 note; image p. 485). |
| A43 | Paraphrase of the argument; "assumes an entirely peculiar mechanism of action at a distance" [D] (117–121) | 1.25 | FAITHFUL | |
| A44 | "I think that Mr de Broglie is right to search in this direction." [D] (121–123) | 1.25 | FAITHFUL | |
| A45 | "The first four paragraphs survive in his own German manuscript." (123–124) | 1.25 | FAITHFUL | Add what follows from it: the manuscript ends at "what happens at P" (image p. 485), so the two quotations in A43 and A44 are **not** from the manuscript. They are the printed French in the editors' English. |
| A46 | "The statement says nothing about dice or God. [D]" (124) | 1.25 | FAITHFUL | I read the whole statement (pp. 485–487): nothing on dice, God or the uncertainty relations. |
| A47 | Bohr's reply from "notes taken by the conference secretary", two quotations, with the tag note (126–132) | 1.26 | FAITHFUL | The text is a 1985 editor's reconstruction from those notes, with his insertions in brackets; there is a "...." gap and two sentences between the draft's two quotations (image p. 488). "And:" is honest. |
| A48 | "Paul Dirac, 25, read a statement that survives in his own English." (134) | 1.28 | OVERSTATED | Nothing says he read it out. "Dirac's contribution survives in his own English manuscript" (1.28). |
| A49 | "'Mr Bohr's remarks of yesterday', which is the only firm evidence that the discussion ran over two days. [D]" (135–136) | 1.9 | OVERSTATED | "Only" is the draft's. The dossier has BV calling it "clear ... from the fact that"; it does not say there is no other evidence. "which is the evidence the editors give". |
| A50 | The result that happens "must be regarded as chosen by nature" [D] (136–138) | 1.28 | FAITHFUL | **But see B15.** That sentence is in Dirac's manuscript only; BV's endnote 23 says "This sentence does not appear in the French." It is in the same position as "of yesterday". Quote the next sentence, which is in both: "One may say that nature chooses which ψn it is to be". |
| A51 | Heisenberg, 25; two quotations [D] (140–142) | 1.29 | FAITHFUL | |
| A52 | Lorentz "closed that part", quotation [D] (144–146) | 1.30 | FAITHFUL | |
| A53 | Kramers's question; de Broglie: "does not allow one to predict" [D] (148–150) | 1.32a | FAITHFUL | |
| A54 | Einstein's short question; "It is his only other printed contribution." [D] (150–152) | 1.32b | FAITHFUL | The dossier limits this to the general discussion. It holds for the whole volume as BV translate it (B20). |
| A55 | Pauli, 27; objection; "De Broglie answered in the same session" [D] (154–156) | 1.32; 5.4(b) | OVERSTATED | The draft follows 5.4(b), but the dossier's own 1c says which remarks fell in which session is not recorded. "De Broglie's reply is printed directly after it" (PROC p. 511). |
| A56 | Lorentz: "The question is to know what a particle should do ..." [D] (157–158) | 1.32 | FAITHFUL | |
| A57 | Schrödinger, 40: combining waves with point particles, "as de Broglie did", was "simply a provisional manner ..." [D] (160–162) | 1.32d | OVERSTATED | Schrödinger names no one: "the compromise proposed from different sides". Einstein had backed the same direction. Drop "as de Broglie did". |
| A58 | Last printed words Born's; no closing speech, vote or agreed statement [D] (162–164) | 1.32e; F6 | FAITHFUL | "None is printed". BV p. 21 note: the final session "also included a homage to Ernest Solvay's widow", so the printed discussion is not the whole of the last session. |
| A59 | Ehrenfest and the Tower of Babel; reporter "may not have been in the room" [R] (166–171) | 1.31 | FAITHFUL | The draft starts the quotation at "And the Lord said", which is fair. BV place it "On the last day of the conference" (p. 21) and "during the 'general discussion'" (preface). |

### "How the record was made" and "How the room came to exist" (lines 173–221)

| # | Draft words (line) | Dossier row | Verdict | Note and fix |
|---|---|---|---|---|
| A60 | "Stenographers took notes." [D] (175) | 1.33 | FAITHFUL | **But see B29.** BV: "stenographed notes appear to have been taken". The dossier dropped the hedge. "Stenographers' notes appear to have been taken". |
| A61 | Speakers "mostly used them to draft what they wished to have said" (175–176) | 1.33 | OVERSTATED | Imputes a motive. Quotation: "for the most part used them to prepare drafts of their contributions". |
| A62 | The secretary edited, with help from Kramers; the notes are lost [D] (176–177) | 1.33 | FAITHFUL | |
| A63 | Bohr did not finish editing his remarks in time (179) | 1.34 | FAITHFUL | |
| A64 | The Como paper; "six weeks before the conference" [D] (179–181) | 1.34; timeline | FAITHFUL | September 16 to October 24 is 38 days (five and a half weeks); to Friday, October 28, exactly 42. "Six weeks before the general discussion" is exact. The footnote says "essentially the reproduction of a talk", which is closer than "based on". |
| A65 | He asked for exchanges between others to be left out [D] (181–182) | 1.35 | FAITHFUL | Rests on Kramers's report of Bohr's suggestion. Whether it was done is unknown; the draft does not say it was. |
| A66 | Lorentz died February 4, 1928, "so his printed remarks were tidied by others" [D] (182–183) | 1.35a; 1.23; 1.32c | OVERSTATED | Shown for two contributions only: BV p. 23, Kramers "specifically completed two of Lorentz's contributions"; PROC endnote 40, "this and the preceding contribution by Lorentz". "so he did not see the final text, and at least two of his remarks were completed by Kramers". |
| A67 | Published in Paris, in French, early December 1928 [D] (184) | timeline; BV p. 24 | FAITHFUL | |
| A68 | Institute endowed 1912 "for thirty years"; a committee chose subject and guests [D] (188–189) | timeline; R2 | FAITHFUL | |
| A69 | "'No Germans or Austrians were invited' in 1921, and none took part in 1924." (191–192) | R1 | OVERSTATED | For 1924 the quotation is "no Germans participated". "None" reads as Germans or Austrians. **See B39:** an Austrian was invited in 1924. "and no Germans took part in 1924". |
| A70 | Einstein told Lorentz in 1923 he would not come while they were excluded [D] (192–193) | R1 | FAITHFUL | The letter is dated August 16, 1923 (BV p. 26, note 9, text layer). |
| A71 | "That changed in April 1926. Germany was about to join the League of Nations." (195) | R1 | FAITHFUL | |
| A72 | "A seat ... had fallen vacant in February with the death of a Dutch member." (196–197) | timeline; L1 | NOT IN DOSSIER | "Dutch" is not in the dossier. The rest is. Name him (Kamerlingh Onnes) or drop the word. |
| A73 | The committee proposed to give the seat to Einstein and "to include again the German scientists" (197–198) | R1 | FAITHFUL | |
| A74 | "A Belgian official telegraphed: 'Germany will soon be League of Nations therefore no objection'." (198–199) | R1 | FAITHFUL | He is Bordet, the King's appointee on the administrative commission. |
| A75 | April 2, Lorentz's interview with the King, "who gave his approval" [D] (199–200) | R1 | FAITHFUL | |
| A76 | "One committee member stayed away from the 1927 meeting because Germans were invited." (200–201) | R1a(iii) | OVERSTATED | The reason is in a secretary's handwritten comment on the refusal, not in the member's words as quoted. "One committee member declined; the administrative secretary noted 'because there are Germans!'" (BV p. 9 note). |
| A77 | "The list of participants was to be kept from the press until afterward" [D] (201–203) | R1a(iv) | OVERSTATED | Quotation: "it was proposed to release the list ... only after the conference". Lorentz went to Brussels "to discuss the matter". Whether it was done is not in the dossier. "It was proposed to keep". |
| A78 | The subject, with one report planned on the new mechanics [D] (205–207) | 1.6; F5; 5.10 | FAITHFUL | |
| A79 | "Lorentz drew up a list of names with one adviser, Ehrenfest." (207) | F4 | OVERSTATED | F4 itself ends "The committee then settled on ...". The draft drops the committee. **See B44.** "Lorentz sent Ehrenfest a first list and asked for comments; the committee decided the invitations at its April meeting". |
| A80 | Jordan: "surely more mathematician"; co-author of two of three founding papers; not invited [D] (208–209) | F4; 2c | FAITHFUL | |
| A81 | Born's reading, Heisenberg's paper and de Broglie's fuller theory fell between the meeting and the conference [D] (211–214) | timeline; L2 | FAITHFUL | BV's own examples of what moved are different: "major theoretical advances (for example by Schrödinger and Dirac) and new experimental results (such as the Davisson-Germer experiments)" (p. 11, text layer). |
| A82 | "In August 1927 Lorentz wrote that 'some physicists ...', and invited Dirac and Pauli." (214–216) | F5; timeline | FAITHFUL | The letter is to Lefébure, August 27, 1927 (BV note 40). The invitations went in September (timeline). |
| A83 | Three reports on the new mechanics in the final program [D] (216–217) | F5 | FAITHFUL | |
| A84 | Einstein withdrew in June 1927; two quotations [D] (219–221) | timeline June 17 | FAITHFUL | BV quote the letter from Pais 1982, so it is at two removes. |

### "The scene behind the room" (lines 223–251)

| # | Draft words (line) | Dossier row | Verdict | Note and fix |
|---|---|---|---|---|
| A85 | "The work had been done in about nine towns." (225; again 328) | sec. 4 intro; P1; D3 | OVERSTATED | The dossier says "about nine university towns" but never lists nine. P1 names seven places where work was made (one an island, one "California"), plus two "relays". D3 names eight towns, two of them not in P1. State the towns, not a count. |
| A86 | Heisenberg's paper "reached the journal on July 29, 1925, after about ten days on the island of Helgoland and four letters to Pauli that show him unsure of it" (225–227) | timeline; S1; 5.7 | WRONG TAG | The dossier marks the length and dates of the stay DISPUTED (5.7: "about 10 days in June" against "End of May ... for two weeks"). The draft gives one side under [D]. Also, the letters show "ups and downs", and on June 29 he was "convinced" (B67). |
| A87 | He gave the manuscript to Born to decide [D] (227–228) | S2 | FAITHFUL | |
| A88 | Born recognized matrices, learned as a student; worked it out with Jordan [D] (228–230) | 3b table; C4 | FAITHFUL | |
| A89 | Dirac was handed the proof sheets before publication [D] (230–231) | timeline; C3 | FAITHFUL | |
| A90 | Schrödinger's papers came from Zurich in the first half of 1926 (231–232) | timeline; P1 | FAITHFUL | |
| A91 | De Broglie "worked essentially alone in Paris" [D] (232–233) | D5 | FAITHFUL | |
| A92 | The Göttingen joint seminar; Born's memory [R] (235–237) | D1; S3 | FAITHFUL | |
| A93 | Bohr's institute took young visitors for a year or two [D] (237–238) | D2; S4 | FAITHFUL | |
| A94 | "Between towns there was the post, printed papers that carried the date the journal received them, and the train. [D]" (238–240) | P2–P4 | OVERSTATED | No quotation in the dossier names a train or any means of travel. P4 lists journeys under the heading "rail and boat", which is the researcher's label. "and travel on fellowships and invitations". |
| A95 | Schrödinger "scared away, not to say repelled"; Heisenberg to Pauli, "The more I reflect ... the more disgusting I find it." [D] (242–245) | I3 | FAITHFUL | The "..." replaces "of Schrödinger's theory" and is the draft's own cut; that is fine here because the source has no cut-marks. |
| A96 | "Much of the moving about was paid for from outside." (247) | M2 | OVERSTATED | Three instances are shown. "Some". |
| A97 | The International Education Board, $40,000 on a 1923 application, fellowships (247–249) | timeline 1923; M2 | FAITHFUL | |
| A98 | Heisenberg with Bohr in 1924 and 1925 on such a grant (249–250) | 2a | FAITHFUL | |
| A99 | A banker paid for the assistantship that first brought Pauli to Göttingen [D] (250–251) | timeline 1921; M2 | FAITHFUL | It dates from October 1921 to April 1922 (SCHOEN), before the scene's own dates. Say so. |

### "The usual telling, and what the record shows" (lines 253–304)

| # | Draft words (line) | Dossier row | Verdict | Note and fix |
|---|---|---|---|---|
| A100 | "In the sessions there is no such thing." (255–256) | 5.1(a) | FAITHFUL | |
| A101 | Einstein's two printed contributions; Bohr's reply begins by saying he does not understand the point [D] (256–258) | 1.25, 1.26, 1.32b | FAITHFUL | |
| A102 | "The contest took place at meals and on the walk from the hotel, and three people are the sources for it. Only one wrote at the time." (258–260) | 5.1(b); 1.42 | WRONG TAG | Stated flat, with no tag. Where it happened rests on the three accounts themselves: "mainly over breakfast and dinner" is BV's summary, and the walk is Heisenberg in 1967. [R]. |
| A103 | The Ehrenfest letter, quoted with "...." (260–265) | 1.40 | MISREAD | The extract already carries its source's cut-marks ("...."). The draft makes two more cuts with the same mark: it drops "step by step defeating everybody. .... It was delightful for me to be present during the conversations between Bohr and Einstein." and "In a certain sense a sort of Perpetuum Mobile of the second kind to break the UNCERTAINTY RELATION." A reader cannot tell whose cuts are whose. The first dropped phrase is the letter's plainest statement that Bohr won, and the conclusion at line 402 depends on it. Quote the extract whole, or mark the draft's cuts differently, for example "[...]". |
| A104 | Heisenberg about forty years later; Bohr in 1949 [R] (265–267) | 1.42, 1.43 | FAITHFUL | |
| A105 | The editors argue Einstein was aiming at something else. "That reading is disputed." (267–269) | 5.1(e) | OVERSTATED | The dossier names no one who disputes it. Its "other side" is the three participants' own accounts, which are the thing being reinterpreted. "It runs against what Bohr, Heisenberg and Ehrenfest wrote; no rebuttal by a historian was read". |
| A106 | "The earliest written form is in a private letter ... December 4, 1926, nearly eleven months before the conference", with the quotation [D] (271–273) | 1.44 | OVERSTATED | "Earliest" should be "earliest found". Interval: 324 days to October 24, which is ten months and twenty days; "nearly eleven months" holds. Quotation word for word. |
| A107 | Bohr in 1949: a question; his reply only indirectly [R] (274–277) | 1.45 | FAITHFUL | |
| A108 | "The reply 'stop telling God what to do' was found in no source." (277–278) | 1.46 | OVERSTATED | The dossier says "in any source I opened" and names an unread book said to carry a similar wording (Heisenberg's memoir of 1969). By the project's own rule the draft should say so: "was found in no source opened; a similar wording is said to be in Heisenberg's 1969 memoir, which was not read". |
| A109 | "Nothing was agreed." (280) | 5.2(a) | OVERSTATED | An absence in print. "No agreement is printed". |
| A110 | "The chairman recorded 'a fundamental difference of opinion'." (280–281) | 1.30 | OVERSTATED | The summary says more than the quotation. Lorentz's sentence is about one point between two speakers: "on the subject of the meaning of these choices made by nature". Give the whole clause. |
| A111 | "Dirac and Heisenberg, later counted on the same side, disagreed in the room ..." [D] (281–283) | 5.2(b) | NOT IN DOSSIER | The disagreement is documented. "Later counted on the same side" is not: the dossier says only "the supposed allies", with no source. Cut the phrase. |
| A112 | The editors judge that de Broglie, Einstein and Schrödinger left unconvinced [D] (283–284) | 5.2(c) | FAITHFUL | |
| A113 | One historian finds the term first used by Heisenberg in 1955 (284–285) | 5.2(d) | FAITHFUL | He adds "(so far as I have been able to determine)". |
| A114 | "a closed theory, whose fundamental physical and mathematical assumptions are no longer susceptible of any modification" [D] (286–288) | ST4 | FAITHFUL | Word for word. |
| A115 | By 1929 Heisenberg called the conference the theory's "outward completion" [D] (289–290) | HEIS29 | FAITHFUL | |
| A116 | Ages: 25, 25, 27; 44, 42, 40, 35; "two of the three versions presented were by the last two" [D] (292–294) | 5.3(a); 2a | FAITHFUL | The ages are the researcher's arithmetic, which the tag hides. All seven hold (B76). |
| A117 | "One historian cites an estimate of almost 200 papers ..." (294–296) | 5.3(c) | FAITHFUL | The source reports what "Historians estimate"; whether its author is a historian is not in the dossier. "One article reports". |
| A118 | De Broglie's theory "discussed at length, with support from Einstein and from Léon Brillouin", and him answering Pauli [D] (298–301) | 5.4(a), (b), (d) | FAITHFUL | Brillouin's support is in the discussion after de Broglie's report (PROC p. 399), not in the general discussion. |
| A119 | "The modern editors say it was [sound], and name only one earlier author who agrees." (301–302) | 5.4(b) | OVERSTATED | Their words are weaker: the reply "contained the essential points needed" and was "along the right lines"; they add that an optical analogy "confused matters". And "To our knowledge". |
| A120 | He did fail to answer Kramers; his 1930 book gives its own reasons [D] (302–303) | 1.32a; 5.4(e) | FAITHFUL | |
| A121 | Revived by another physicist in 1952 [D] (304) | timeline 1952 | FAITHFUL | |

### "Not settled" (lines 306–321)

| # | Draft words (line) | Dossier row | Verdict | Note |
|---|---|---|---|---|
| A122 | The room: only the building is known (308) | 1.3; 8c | FAITHFUL | |
| A123 | Days and hours; which remarks on which day (309–310) | 1.7, 1c | FAITHFUL | One hour is stated without hedging: Monday, 10:00. |
| A124 | Bohr's main statement: only fragments of others' notes (311–312) | 1.34 | FAITHFUL | |
| A125 | Whether Pauli's objection was answered (313) | 5.4(b) | FAITHFUL | |
| A126 | What Einstein was objecting to; nothing of his from after the meeting was read (314–315) | 8a | FAITHFUL | A listed-but-unread source would settle the second half: the Einstein Papers, vols. 15–16. Say so. |
| A127 | Whether there was a session on Thursday (316) | 1.8 | FAITHFUL | Listed-but-unread: Pelseneer's compilation, p. 50, and Kramers's letter (8b). |
| A128 | How the wider public first heard; no newspaper of 1927 was opened (317–318) | RC8 | FAITHFUL | |
| A129 | What anyone was paid; nothing on what de Broglie lived on (319–320) | K4, K7 | FAITHFUL | One sum was found, the $40,000 grant. |
| A130 | Whether the main German journal's papers were refereed (321) | R6 | FAITHFUL | |

### Driver sheet (lines 323–342)

| # | Cell and words | Dossier row | Verdict | Note and fix |
|---|---|---|---|---|
| A131 | Incumbent, scene: the older atom theory; report quotation | I1 | FAITHFUL | The quotation is on PROC p. 409 (B24). |
| A132 | Incumbent, room: "it spoke from the chair. Lorentz: 'to me it is a great mystery'." | I2 | OVERSTATED | The cut hides what "it" is, and when. The sentence is "I was very surprised to see that the matrices satisfy equations of motion. In theory that is very beautiful, but to me it is a great mystery, which, I hope, will be clarified", said after Born and Heisenberg's report, not in the general discussion. Use the opening words of the general discussion (line 96) for this cell. A fact against casting Lorentz as the old view: he "had followed the recent developments rather closely" and had lectured on both mechanics at Leiden, Cornell and Caltech (PROC p. 477 note, text layer). |
| A133 | Incumbent, inside the new work: "each camp wanted away from the other's method" | I3 | FAITHFUL | Rests on one sentence from each of two men. |
| A134 | Incumbent, as a business: no equivalent found | I5 | FAITHFUL | |
| A135 | Shelter, scene: one critic by letter; a senior man deciding | S1, S2 | FAITHFUL | |
| A136 | Shelter, room: "a closed meeting with no press, and a record the speakers could revise or withdraw" | S5, S6 | OVERSTATED | S5: "No audience, no reporters in what I read", and no newspaper was opened (RC8). "No press" is an absence in the reading, not a finding. "A meeting by invitation; no reporter appears in what was read". |
| A137 | Slack, scene: salaried posts; the row strains; nobody did the physics in spare hours | K1, K3 | FAITHFUL | De Broglie's post and income in 1927 are not established (K4), so "salaried university posts" does not cover him. |
| A138 | Slack, room: the chairman's time freed by a private foundation's post since 1912; pay not found | K2, K7 | FAITHFUL | |
| A139 | Rules: the series "excluded Germans and Austrians in 1921 and 1924 and readmitted them by a decision of April 1926" | R1 | OVERSTATED | For 1924 the dossier's quotation is "no Germans participated". See B39: an Austrian was invited in 1924. The April decision was "to propose". "Invited no Germans or Austrians in 1921; no Germans took part in 1924". |
| A140 | Rules, effect shown: "Born, Einstein, Planck and Pauli were there" | R1a(i) | FAITHFUL | **But see B40:** Einstein is a wrong example. By BV p. 7 it was decided to invite him in 1924, and he stayed away by choice. Use Born and Planck. |
| A141 | Rules: "one committee member stayed away; the names were held from the press" | R1a(iii), (iv) | OVERSTATED | As A76 and A77: the reason is a secretary's comment; holding the names back was "proposed". "Effect shown" should not rest on the second. |
| A142 | Rules: a French state occasion took a day out of the week | R4; 1.8 | FAITHFUL | By the reconstruction. |
| A143 | Rules, scene: qualifying to teach, journal practice, fellowship terms: present, effect not shown | R5–R7 | FAITHFUL | |
| A144 | Tools: weak; borrowed mathematics; others' instruments; proof sheets and duplicated reports | T1–T3 | FAITHFUL | |
| A145 | Density, inside a town: strong; seminar; institute | D1, D2 | FAITHFUL | The split tag in the Evidence cell is right. |
| A146 | Density, between towns: "absent. Nobody met by chance; the longest side of the scene is about 600 miles" | D3, D4 | OVERSTATED | "Nobody met by chance" cannot be shown; D3's "Nobody ran into anybody" is the researcher's assertion with no source. What is shown is that they "visited each other frequently and corresponded regularly" (D4). The 600 miles is wrong on the dossier's own towns (B71). "No chance meeting between towns was found". |
| A147 | Density, room: "one hotel and shared meals for six days, arranged by the hosts" | D6; 1.8 | OVERSTATED | Most were in Paris on Thursday; the meals at the institute are a plan (A28). "One hotel for the week". |
| A148 | Filter, scene: a supervisor; a few critics by letter, Pauli above all; journal editors | F1–F3 | FAITHFUL | "Journal editors" is the thinnest: one is named, for forwarding a paper, and refereeing was "not found" (R6). |
| A149 | Filter, for the room: "one chairman's list of names, made with one adviser and revised when the work moved" | F4, F5 | OVERSTATED | As A79. The committee decided. |
| A150 | Filter, in the room: the chairman summed up; nothing was voted | F6 | FAITHFUL | "No vote is printed". |
| A151 | Filter, afterward: the editors of the record; the 1932 prize to one of three authors | F7, F8; ST6 | FAITHFUL | |
| A152 | Connectors: Lorentz, two boundaries | C1 | FAITHFUL | |
| A153 | Connectors: Ehrenfest, two boundaries | C2 | FAITHFUL | His March 30 list is not only of young men (it has Langevin, Franck, Oseen). "Between a wider set of names and Lorentz's list". |
| A154 | Connectors: Fowler, proof sheets "from Göttingen to Cambridge" | C3 | FAITHFUL | "From Göttingen" is inferred. |
| A155 | Connectors: Born; Kramers | C4, C5 | FAITHFUL | |
| A156 | Stakes, room: Lorentz's question; Einstein "on his own standing: 'I am not competent'"; for the Germans, readmission | ST1, ST2, ST7 | OVERSTATED | The Einstein quotation is cut before its object: "not competent [to give] such a report in a way that really corresponds to the state of things". As cut it reads as a general statement. Give the object. |
| A157 | Stakes, scene: "a closed theory"; two chairs in 1927; the 1932 prize | ST4–ST6 | FAITHFUL | Whether Heisenberg had taken up Leipzig by October is not established (2a). "Changed hands" fits Berlin (a succession) better than Leipzig. |
| A158 | Record, "Captured at the time: stenographers' notes, since lost; speakers' manuscripts; private notes; proofs dated June 1, 1928; one letter five days later; a photograph and a film" | RC1–RC5 | MISREAD | Proofs dated seven months after the meeting are not "captured at the time". RC3 lists them among "side records", and the draft moved them under its own heading. "One letter" undercounts: the dossier has a second passage by Ehrenfest (1.41), which BV date to November 6, 1927 (B35). |
| A159 | Record: printed in French thirteen months after, one speaker's words replaced, the chairman's unrevised by him | RC1; 1.34; 1.35a | FAITHFUL | Thirteen months holds (B50). |
| A160 | Record: physicists met the work in journals; wider public not established | RC7, RC8 | FAITHFUL | |
| A161 | Place, the work: six towns "and elsewhere", with the note on pairing | P1 | FAITHFUL | |
| A162 | Place, channels: "rail travel on fellowships and invitations" | P4 | OVERSTATED | As A94. |
| A163 | Place, the room: one building in a Brussels park | P5 | FAITHFUL | |

### Luck note (lines 344–350)

| # | Draft words | Dossier row | Verdict | Note and fix |
|---|---|---|---|---|
| A164 | "The meeting fell fifteen months after it was planned" | L2 | FAITHFUL | **The dossier's figure is wrong (B49).** April 1–2, 1926 to October 24, 1927 is 570 days: eighteen months and three weeks. The draft's own line 384 says "eighteen months" for the same interval. "Nearly nineteen months". |
| A165 | "a conference in autumn 1926 would have had one report on the new mechanics. [D]" | L2; F5 | OVERSTATED | A counterfactual under [D]. What is documented is the plan: "as planned in April 1926 it had one report on the new mechanics" (BV p. 11). |
| A166 | The death opened the seat given to Einstein; Lorentz's hope; "that it did is not shown" | L1 | FAITHFUL | |
| A167 | Bohr's unfinished text and Lorentz's death shaped the record, not the night [D] | L5 | FAITHFUL | |

### "What has no row" (lines 352–379)

| # | Draft words | Dossier row | Verdict | Note and fix |
|---|---|---|---|---|
| A168 | Five things are logged in `MISFITS.md` | MISFITS.md | FAITHFUL | Five open rows. |
| A169 | Born and Heisenberg's report "opens with a history of how the theory came about and ends by declaring it closed" | M1(i) | FAITHFUL | The opening places the theory as "a direct continuation of the quantum theory founded by Planck, Einstein and Bohr" (PROC p. 407, text layer); the short history starts section I. Only the first three pages and the last were read. |
| A170 | Heisenberg 1929, Bohr 1949, Heisenberg 1955 and 1967 "supplied the account that became the usual story" | M1(ii), (iii) | FAITHFUL | The researcher's synthesis; no source says these four made the usual story. |
| A171 | "In the same room de Broglie and Schrödinger gave rival accounts. [D]" | M1(v) | OVERSTATED | The dossier says of those two reports "(not read in full)"; in fact neither was read at all (source key). [D] cannot rest on unread reports. Cut, or "gave reports of their own, not read for this chapter". |
| A172 | Promotion: "The hosts held the names back from the press, and paid for the volume." | M5; R1a | OVERSTATED | "Proposed" (A77). That the hosts paid for the volume is not in any quotation (B51). |
| A173 | "The Solvay endowment paid for the building, the hotel, the meals, the travel and the printed volume." | M2(i) | OVERSTATED | Travel is quoted; hotel and meals follow from "guests of the administrative commission". The building does not: it was the Institute of Physiology, built under an agreement of 1892 (1.2), twenty years before the endowment. The volume: no quotation. "paid for the travel and had the participants as its guests". |
| A174 | Rockefeller money, Danish foundations, one banker [D] | M2(ii)–(iv) | FAITHFUL | |
| A175 | Results used before print, by proof sheet and by letter | M3(i) | FAITHFUL | |
| A176 | "Priority was kept by the received date printed on each paper." | R6; M3(ii) | OVERSTATED | That the journals printed received dates is documented. That this "settled priority" is the researcher's statement, with no source. "Papers carried a printed received date". |
| A177 | "In the room Dirac said, with Jordan absent, 'There are mathematical errors in the work of Jordan that have not yet been redressed'." | M3(iii) | FAITHFUL | **But see B23.** The words are from a paragraph in the third person ("Mr Dirac points out that ..."). They are the record's report of his remark. "The record has Dirac pointing out that ...". |
| A178 | Lorentz had asked Born and Heisenberg to discuss Dirac's work [D] | M3(vi); F5 | FAITHFUL | |
| A179 | A gap the supplier left: not found | M4 | FAITHFUL | |

### "What the sheet shows" (lines 381–403)

| # | Draft words | Dossier row | Verdict | Note and fix |
|---|---|---|---|---|
| A180 | Rules, Filter and Record are the best-documented rows | 4.0 | FAITHFUL | A judgment. |
| A181 | "A rule kept part of the scene out of the room until eighteen months before the meeting." | L2 says fifteen | NOT IN DOSSIER | The figure is the draft's, and it is right where the dossier's is wrong (B49). Make line 344 agree. |
| A182 | "One man's list decided who was in it." | F4 | OVERSTATED | As A79. A summary that says more than its row. |
| A183 | "the record was made by the people it records" | 1.33–1.35 | FAITHFUL | |
| A184 | "Between towns nobody did" | D3 | OVERSTATED | As A146. |
| A185 | "one hotel for six days, and the exchanges the week is remembered for happened at its meals" | D6; 1.40–1.43 | WRONG TAG | No tag. D6 tags what happened at meals RECONSTRUCTED. Heisenberg's breakfast is at the hotel, not at the conference's meals. |
| A186 | Tools weak; Slack strains | 4.0; 7a | FAITHFUL | |
| A187 | Outside resources "did much of what Slack did in the earlier chapters" | none | NOT IN DOSSIER | A cross-chapter claim. Not checked here. |
| A188 | "The night is the best-documented of the four in this project" | none | NOT IN DOSSIER | Same. Not checked here. |
| A189 | "the scenes it is known for are not in its record" | RC6; 5.1 | FAITHFUL | With one exception the draft itself reports: Einstein's objection and Bohr's noted reply are in the session. |
| A190 | "What was written down at the time shows an open disagreement among five or six positions." | 5.2; 1d | OVERSTATED | Two things. (i) No row counts positions; "five or six" is the draft's. Name them or write "several". (ii) Most of "what was written down at the time" is the printed discussion, which the speakers revised over the following year (lines 175–184). "What the record shows". |
| A191 | "The duel and its winner come from one letter by a man who named his side, and from two accounts written twenty and forty years later." | 1.40–1.43; 5.1 | OVERSTATED | (i) Two passages by Ehrenfest from the time, not one letter (1.41; B35). (ii) Bohr's account is 22 years later. (iii) There is a third later text, Heisenberg's preface of 1975 (HEIS67 key). "from Ehrenfest's letters of the following week, the fuller of them by a man who named his side, and from accounts by Bohr and Heisenberg written twenty-two and forty years later". |

---

## Pass B: dossier against sources

Only rows the draft uses. "How seen" is image, text layer, or page text (web sources).

### 1. The proceedings as BV translate them

| # | Dossier row | Check | How seen | Verdict |
|---|---|---|---|---|
| B1 | Sec. 0: "has no usable text layer" | The PDF served today has one, lacking "c" and two ligatures. | — | WRONG (overstated). Usable for search and for reading with care. |
| B2 | 1.1: "held its sessions in Brussels on the premises of the institute from 24 to 29 October 1927" | Exact. | image p. 281 | CONFIRMED |
| B3 | 1.1: weekdays "are ME" | Monday October 24, Friday October 28, Saturday October 29, 1927: all hold by script. BV print them too ("Monday 24 October"), so they are not only the researcher's. | image pp. 20–21 | CONFIRMED |
| B4 | 1.11: the list, and the count of 29 | Names and towns as quoted. 1 + 22 + 1 + 3 + 1 + 1 = 29. | image p. 281; text layer p. 282 | CONFIRMED |
| B5 | 1.11: "P. Debye, [of] Leipzig"; "Ch.-E. Guye, [of] Geneva" | The page reads "of Leipzig" and "of Geneva" with no brackets. Only Schrödinger's entry is bracketed. | image p. 281 | WRONG (slip). Not in the draft. |
| B6 | 1.14: 19 printed speakers | Tallied from every speaker heading, pp. 476–519, including the three who appear only in reported form (Langevin once, Fowler, Kramers once): the same 19 names. | text layer | CONFIRMED |
| B7 | 1.18: Curie not printed as speaking in the general discussion | Holds. She does speak in the discussion after Compton's report (p. 365). The dossier lists that discussion as unread (8b); this settles its question for Curie. | text layer | CONFIRMED |
| B8 | 1.19–1.21: order of speakers | Matches under all three headings. | text layer | CONFIRMED |
| B9 | 1.23: Lorentz's opening and closing questions | Word for word, pp. 476 and 478. The text layer is clean where the dossier's OCR was broken. | text layer | CONFIRMED |
| B10 | 1.24: Born | Word for word, p. 482. | text layer | CONFIRMED |
| B11 | 1.25: Einstein, opening and the manuscript note | Opening exact. The four manuscript paragraphs end at "what happens at P." | image p. 485 | CONFIRMED |
| B12 | 1.25: "action at a distance"; "Mr de Broglie is right to search in this direction" | Word for word, p. 487. Both lie after the manuscript ends. | text layer | CONFIRMED |
| B13 | 1.26: Bohr's reply | Word for word, with the editor's brackets and a "...." between the two halves. | image p. 488 | CONFIRMED |
| B14 | 1.28: Dirac. "His words are therefore his English" | BV "mostly follow" the manuscript. The three quoted sentences are as printed. | image p. 494; text layer pp. 490–493 | CONFIRMED |
| B15 | 1.28: "The particular ψn that it shall be must be regarded as chosen by nature." given as part of the record | BV's endnote 23, on that sentence: "This sentence does not appear in the French." So it is in the manuscript and not in the printed proceedings. Endnote 24: the manuscript has "cn²" where the dossier prints "\|cn\|²". The dossier caught the same thing for "of yesterday" (1.9) and missed it here. | image p. 494 (the note marks); text layer p. 520 (the notes) | WRONG (omission). The draft quotes the sentence as said. |
| B16 | 1.9: "of yesterday"; French omits it | Exact, p. 492 and endnote 17. | text layer | CONFIRMED |
| B17 | 1.29, 1.30: Heisenberg; Lorentz | Word for word. "observer himself" is in italics. | image p. 496 | CONFIRMED |
| B18 | 1.32: Pauli, de Broglie, Lorentz | Word for word, pp. 509–512. | text layer | CONFIRMED |
| B19 | 1.32a: Kramers, Brillouin, de Broglie | Word for word, p. 497. | text layer | CONFIRMED |
| B20 | 1.32b: Einstein's second contribution; "only two printed contributions to the general discussion" | Exact, p. 498. Searching every speaker heading in BV's Part III, Einstein appears as a speaker only on pp. 485 and 498, so it holds for the whole volume as translated. | text layer | CONFIRMED |
| B21 | 1.32d, 1.32e: Schrödinger; Born's last words | Word for word, p. 519. Nothing printed follows. | text layer | CONFIRMED |
| B22 | 1.34: Bohr's one line and the footnote | Exact, p. 478 and BV pp. 23–24. | text layer; image p. 23 | CONFIRMED |
| B23 | M3(iii): Dirac, "There are mathematical errors in the work of Jordan ..." given as Dirac's words | The paragraph is in the third person: "Mr Dirac points out that this modification ... is quite artificial. ... There are mathematical errors in the work of Jordan that have not yet been redressed." No note says it follows his manuscript. | image p. 501 | WRONG (says more than the page). The words are the record's report. |
| B24 | I1 and 3b: "After innumerable attempts ..." at "PROC p. 408"; "Quantum mechanics is based on the intuition ..." at "p. 408" | Both word for word. The first is on p. 409, the second on p. 407. | text layer | WRONG (page numbers) |
| B25 | ST4: "a closed theory [geschlossene Theorie] ..." | Word for word, p. 435. The report is translated from the German typescript, not from the printed French. | text layer | CONFIRMED |
| B26 | I2: Lorentz, "to me it is a great mystery" | Exact, p. 441, in the discussion after Born and Heisenberg's report. | text layer | CONFIRMED |
| B27 | 5.4(d): Brillouin, "no serious objection can be made" | Exact, p. 399. | text layer | CONFIRMED |

### 2. BV chapter 1 and its endnotes

| # | Dossier row | Check | How seen | Verdict |
|---|---|---|---|---|
| B28 | 1.2, 1.4, 1.5: building, hotel, 50–55, travel, opera box | Word for word. | image p. 20 | CONFIRMED |
| B29 | 1.33: "Stenographers took notes" | BV: "In fact, stenographed notes appear to have been taken, typed up and sent to the speakers". The dossier states it flat. | image p. 23 | WRONG (hedge dropped) |
| B30 | 1.33: Verschaffelt edited with help from Kramers; notes lost; proofs of June 1, 1928 | As quoted. Added detail: Kramers "specifically completed two of Lorentz's contributions". | image p. 23 | CONFIRMED |
| B31 | 1.35: Bohr's suggestion to omit exchanges | Word for word. | image p. 23 | CONFIRMED |
| B32 | 1.35a: Lorentz died February 4, before editing was complete | Exact. A Saturday. | image p. 22 | CONFIRMED |
| B33 | 1.7: the schedule, "tentative reconstruction" | As quoted. | images pp. 20–21 | CONFIRMED |
| B34 | 1.8: the eight who stayed; Kramers's "general discussion of Thursday"; Pelseneer | As quoted. The endnote the dossier did not read dates the letter: Kramers to Verschaffelt, March 23, 1928. | images pp. 20–21; text layer p. 29 | CONFIRMED |
| B35 | 1.41, EHR-B: "date and addressee not read" | The endnote gives them: "Ehrenfest to Kramers, 6 November 1927 ... (in German)" (note 90). | image p. 22; text layer p. 29 | CONFIRMED, and the gap is closed |
| B36 | 1.36–1.38: languages; Lorentz as interpreter | As quoted. The Curie sentence is on p. 280. | image p. 21; text layer | CONFIRMED |
| B37 | 1.31: the blackboard; Pelseneer | As quoted, including "if not necessarily present at the sessions". The preface has "during the 'general discussion'". | image p. 22; text layer (preface) | CONFIRMED |
| B38 | R1: 1921, "No Germans or Austrians were invited"; 1924, "no Germans participated" | Both sentences exact. | text layer p. 7 | CONFIRMED |
| B39 | R1, as a description of 1924 | The next sentences, which the dossier left out: "Schrödinger, however, who was Austrian and working in Switzerland, was invited." And the note: Van Aubel "objected strongly in 1923 to the possibility of Einstein being invited to the fourth Solvay conference, and resigned when it was decided to invite him." So in 1924 an Austrian was invited and it had been decided to invite Einstein. | text layer p. 7 | WRONG (omission). The draft's "Germans and Austrians in 1921 and 1924" follows from it. |
| B40 | R1a(i): Einstein among those "who could not have been [there] in 1921 or 1924" | Contradicted for 1924 by the note in B39. BV also note he was a Swiss citizen. Tagged ME by the dossier. | text layer p. 7 | WRONG |
| B41 | R1: April 1926; the telegram; the King; Lorentz's hope | Word for word. | image p. 8 | CONFIRMED |
| B42 | R1a(iii): Lefébure's comment, quoted with "???" | One question mark on the page. The comment is handwritten on Van Aubel's letter of October 6, 1927 (note 22). | image p. 9 | WRONG (slip). Not in the draft. |
| B43 | R1a(iv): "it was proposed to release the list ... only after the conference" | Exact. "Proposed"; nothing says it was done. | image p. 9 | CONFIRMED |
| B44 | F4: "One man's list, with one adviser" | The page after the two letters: "At the April meeting (as listed in the report by Verschaffelt) it was then decided to invite: ...", with substitutes; committee members present were Curie, Langevin, Richardson, Guye and Knudsen (p. 8 note). Einstein was consulted on several names (pp. 11, 18). Lorentz acted alone only for Dirac, Pauli and Langmuir, and said why: "I need not consult the scientific committee because" they "were both on a list that we had drawn up last year". | text layer pp. 17–18, 12 | WRONG (says more than the page) |
| B45 | F5: Lorentz, "Since last year, quantum mechanics ..." | Word for word. To Lefébure, August 27, 1927, in French (note 40). | text layer p. 12 | CONFIRMED |
| B46 | Timeline, June 17, 1927: Einstein's withdrawal | Word for word. BV take it from Pais 1982. | text layer p. 15 | CONFIRMED |
| B47 | Timeline: 1911 dates; May 1, 1912; "endowed for thirty years" | Exact. | text layer pp. 5–6 | CONFIRMED |
| B48 | HEIS29: "outward completion of the quantum theory" | Exact, pp. 24 and 269. The same page has a counter-voice the dossier did not use: the conference "was also described (by Langevin) as the one where 'the confusion of ideas reached its peak'" (quoted from Pelseneer, p. 50; the preface says Langevin "later remarked" it). | text layer | CONFIRMED |
| B49 | L2: "fifteen months after it was planned" | April 2, 1926 to October 24, 1927 is 570 days, about 18.7 months. | script | WRONG (arithmetic) |
| B50 | RC1: printed "13 months after" | October 29, 1927 to early December 1928: 13 months and a few days. | script | CONFIRMED |
| B51 | M2(i): the Solvay endowment paid for "the building ... the stenographers and the printed volume (BV pp. 6, 20, 23–24)" | Those pages give travel, the hotel stay as guests, and catering. None says who paid for the stenographers or the volume. The building is the Institute of Physiology of the 1892 agreement (p. 4). | text layer; images pp. 20, 23 | WRONG (says more than the pages) |

### 3. BV, later chapters

| # | Dossier row | Check | How seen | Verdict |
|---|---|---|---|---|
| B52 | 1.40: the Ehrenfest extract | Word for word, with the source's "....". To "his students and associates in Leiden"; the endnote adds "in German". | image p. 270 | CONFIRMED |
| B53 | 1.42: Heisenberg 1967 | As quoted. The dossier's "..." covers "and I listened to the lively discussion ... at lunch time the discussions continued between Bohr and the others from Copenhagen." | image p. 270 | CONFIRMED |
| B54 | 5.1(a), (b), (e): "no record of any such debate"; "mainly over breakfast and dinner"; "entirely of accounts given by Bohr, Heisenberg and Ehrenfest"; "main target was not the uncertainty relations" | All exact, p. 268. | text layer | CONFIRMED |
| B55 | I3: Schrödinger, "scared away, not to say repelled"; Heisenberg to Pauli, June 8, 1926 | Exact, p. 142. | text layer | CONFIRMED |
| B56 | D4, D5: "visited each other frequently"; "worked essentially alone in Paris" | Exact, p. 31. | text layer | CONFIRMED |
| B57 | 3b: equivalence "independently by Schrödinger (1926d), by Eckart (1926) and by Pauli" | Exact, p. 141. BV's verb is "clarified". | text layer | CONFIRMED |
| B58 | 5.4: "extensively discussed" (p. 252); "essential points needed" (p. 248); "the only other author" (p. 251); "three main reasons" (p. 254) | All exact, at the pages given. P. 248 adds "(even if Fermi's misleading optical analogy confused matters)". | text layer | CONFIRMED |
| B59 | 5.2(c), 5.6, RC6, N1: the four preface quotations | All exact. | text layer | CONFIRMED |
| B60 | Timeline 1952: Bohm, "BV p. 32" | "In 1952, Bohm revived and extended de Broglie's theory" is on p. 153; the fact is also in the preface. | text layer | CONFIRMED |
| B61 | 3b: Born, August 1927, "an agreement with Schrödinger regarding the physical interpretation" | Exact, p. 94. | text layer | CONFIRMED |
| B62 | 3b, first bullet: the old theory, "BV ch. 3, pp. 96–97" | The sentence it paraphrases ("classical Kepler orbits subject to additional constraints") is on p. 94. | text layer | CONFIRMED (page off) |

### 4. Other sources

| # | Dossier row | Check | How seen | Verdict |
|---|---|---|---|---|
| B63 | 1.44, EB26 | Word for word, including "the secret of the 'Old One.'" and "He is not playing at dice." Born's "came as a hard blow to me" is in his commentary. | page text | CONFIRMED |
| B64 | 1.45, BOHR49: the dice question and the reply about Providence | Word for word. It stands inside the essay's account of 1927, before the 1930 meeting is reached. | page text | CONFIRMED |
| B65 | 1.43, 1.47, 1.6: "ardent discussions within a small circle"; "at one of the sessions"; Ehrenfest's teasing; "Electrons and Photons" | All exact. | page text | CONFIRMED |
| B66 | DAHN25: "ionized helium"; "about 10 days"; "not confident"; "so unsure"; "almost 200 papers"; "most scholars now agree"; "wrote separately to Born and Jordan" | All exact. The article says Heisenberg "submitted" on July 29; SCHOEN's reference list says "received July 29". | page text | CONFIRMED |
| B67 | SCHOEN: four letters to Pauli; Born's "about a week"; proof sheets from Fowler "in the middle of August 1925"; Goldman; "found more acceptance" | All exact. The letters "show the ups and downs of Heisenberg feelings"; June 29: "in my heart I am now convinced that this quantum mechanics is quite correct". Pauli's assistantship ran "October 1921 ... until April 1922". | PDF text | CONFIRMED |
| B68 | 5.7: SCHOEN's "End of May ... for two weeks" against DAHN25 | Both as quoted. | PDF text; page text | CONFIRMED |
| B69 | HOWARD04: 1955, with "(so far as I have been able to determine)"; "there was no unitary Copenhagen interpretation" | Exact. | PDF text | CONFIRMED |
| B70 | AASERUD85: "unlimited freedom"; "one to two years, without any prospect for advancement"; Carlsberg and Rask-Ørsted; "a position to return to"; Heisenberg and Jordan as collaborators | All found. The $40,000 is not in the text I could extract from this PDF; it is in RAC-IEB. | PDF text | CONFIRMED |
| B71 | D3: "The longest side of the scene is about 600 miles" | Zurich–Copenhagen is 599 miles by my script. But Paris is one of the dossier's towns, and Paris–Copenhagen is about 638. California (P1) is left out altogether. The other D3 and P5 figures hold within a mile or two (306, 559, 421, 382; 91, 164, 246, 404, 476). | script, approximate coordinates | WRONG (arithmetic). "About 640 miles within Europe" is my figure, from city-center coordinates, unchecked against a map. |
| B72 | RAC-IEB: June 27, 1923; $40,000; "Twenty-five IEB fellows"; Heisenberg's fellowship; 603 and 509 | All exact. | page text | CONFIRMED |
| B73 | RAC-PHYS: support for Göttingen's two institutes and Copenhagen | Exact. The von Neumann fellowship illustration (M2) is not in the page's text; it may be an image caption. Not in the draft. | page text | CONFIRMED |
| B74 | BORN75: "customary to interrupt the speaker and to criticize ruthlessly"; "silly questions"; "joint seminar"; "one small room" | All exact. | PDF text | CONFIRMED |
| B75 | C1(c): Lorentz "Chairman of every conference since 1911", cited to BV pp. 8, 21 and PROC p. 280 | Those pages do not say it. NOBEL (Lorentz) does: "Until his death he was Chairman of all Solvay Congresses". LEIDEN: "chaired by Hendrik Lorentz" (1911) and 1927 "was the last he chaired". | page text | CONFIRMED (by a different source than the one cited) |
| B76 | 2a: birth dates and ages on October 24, 1927 | Dates as given on the nine NOBEL pages. By script: Lorentz 74, Bohr 42, Born 44, Heisenberg 25, Pauli 27, Dirac 25, Schrödinger 40, de Broglie 35, Einstein 48. All hold. Heisenberg turned 26 on December 5. | page text; script | CONFIRMED |
| B77 | 2a, K1, K2, ST5: posts | Lorentz and Teyler's, 1912; Heisenberg's Rockefeller grant, Copenhagen lectureship, Leipzig chair 1927; Pauli at Hamburg 1923–1928; Dirac a Fellow of St John's "the following year" after 1926; Schrödinger to Berlin in 1927 "as Planck's successor": all as quoted. | page text | CONFIRMED |
| B78 | 1.44: "ten and a half months before" | 324 days to the opening. Holds; so does the draft's "nearly eleven months". | script | CONFIRMED |
| B79 | Sec. 3, "Speed": 27 months | July 29, 1925 to October 24, 1927 is 26.8 months. | script | CONFIRMED |
| B80 | Sec. 4 intro: "about nine university towns" | Cannot be recomputed: the dossier gives no list of nine (see A85). | — | WRONG (unsupported count) |

### 5. Rows that rest on sources I did not see

| # | Dossier row | Status | Verdict |
|---|---|---|---|
| B81 | 1.40: the Ehrenfest letter beyond BV's extract | Not attempted (Einstein Papers; Bohr's *Collected Works* vol. 6). The extract is confirmed as BV print it. | COULD NOT OPEN |
| B82 | 1.42: Heisenberg 1967 beyond BV's extract; 1.46, the "tell God" wording in his 1969 memoir | Not attempted. | COULD NOT OPEN |
| B83 | 1.31, 1.8: Pelseneer's compilation | Unpublished; known only through BV. | COULD NOT OPEN |
| B84 | 1.15–1.17: photograph, photographer, film | Pointer-grade in the dossier; not attempted. That a photograph was sent out and a film shot are confirmed from BV pp. 3 and 18 (text layer). | COULD NOT OPEN |

(B62 and B75 are counted CONFIRMED: the fact holds, the citation is off.)

---

## Counts per verdict

**Pass A (191):** FAITHFUL 135 · OVERSTATED 44 · WRONG TAG 4 · MISREAD 2 · NOT IN DOSSIER 6

Five of the 135 FAITHFUL rows (A50, A60, A140, A164, A177) are faithful to a dossier row
that Pass B found wrong. Their notes say so, and each still needs a change in the chapter.

**Pass B (84):** CONFIRMED 66 · WRONG 14 · COULD NOT OPEN 4

## Corrections the next version must make, most serious first

1. **"The only time the rival versions were argued side by side in front of nearly everyone
   concerned" (A23).** No source says "only", and "nearly everyone concerned" uses the
   invitation list as the room and ignores the dossier's own list of absentees. Replace
   with BV's sentence, attributed: three theories "were presented and discussed on an equal
   footing".
2. **"Fifteen months" (A164, B49).** April 1926 to October 1927 is nearly nineteen. The
   draft says "eighteen" at line 384 and "fifteen" at line 344 for the same interval.
3. **"One man's list decided who was in it" (A79, A149, A182, B44).** The committee decided
   the invitations in April 1926; Lorentz added three names alone. Rewrite the history
   sentence, the Filter cell and the closing paragraph.
4. **The closing sentence on the duel (A191, A103, B35).** There are two passages by
   Ehrenfest from the following week, not one letter; Bohr wrote 22 years later; and the
   draft's quotation silently drops "step by step defeating everybody", the phrase that
   names a winner. Quote the extract with its own cuts only.
5. **"Five or six positions" and "written down at the time" (A190).** The count is the
   writer's; and the printed discussion was revised by its speakers for a year. Name the
   positions or write "several", and write "the record".
6. **"Excluded Germans and Austrians in 1921 and 1924"; Einstein as an effect of
   readmission (A69, A139, A140, B39, B40).** In 1924 an Austrian was invited and it had
   been decided to invite Einstein, who refused. Restrict "Austrians" to 1921 and take
   Einstein out of the "effect shown" list.
7. **Dirac's "must be regarded as chosen by nature" (A50, B15).** The sentence is not in
   the printed proceedings. Quote "nature chooses which ψn it is to be", or say it is from
   his manuscript. Also drop "read" (A48) and "only firm evidence" (A49).
8. **Dropped hedges on the record and the press (A60, A77, A136, A141, A172, B29).**
   Stenographers' notes "appear to have been taken". Holding the list from the press was
   "proposed". "No press" is an absence in what was read.
9. **"The chairman recorded 'a fundamental difference of opinion'" and "Nothing was agreed"
   (A109, A110).** Lorentz's sentence is about one point between Dirac and Heisenberg.
   Give the whole clause, and write "no agreement is printed". Cut "later counted on the
   same side" (A111).
10. **Tags (A36, A86, A102, A185, A165).** "Three languages" is [R]. The Helgoland stay is
    disputed in the dossier. Where the Bohr–Einstein talk took place is [R] and is untagged
    twice. The autumn-1926 counterfactual cannot be [D].
11. **"About nine towns" and "about 600 miles" (A85, A146, B71, B80).** No list of nine
    exists; the longest European side on the dossier's own towns is Paris–Copenhagen.
12. **"One letter of the time" on Thursday (A35).** It is Kramers to the secretary, March
    1928.
13. **The Incumbent cell's "to me it is a great mystery" (A132).** Cut short, and from a
    different session. Use the opening words of the general discussion.
14. **What the Solvay endowment paid for (A173, B51).** Travel and hospitality are shown;
    the building and the volume are not.
15. **Smaller overstatements:** "replaced" by March 1927 (A9); "showed" equivalence and
    "those proofs" (A17, A18); six days and meals at the institute (A20, A28, A147);
    "in the same session" (A55); "as de Broglie did" (A57); Lorentz's remarks "tidied by
    others" (A66); "because Germans were invited" (A76); "the train" (A94, A162); "much of
    the moving about" (A96); "disputed" (A105); "earliest" (A106); "found in no source"
    without naming the unread memoir (A108); "sound" (A119); "I am not competent" cut
    (A156); proofs of June 1928 under "captured at the time" (A158); rival "accounts" from
    unread reports (A171); priority "kept by" received dates (A176); Dirac "said" (A177);
    "This worked for hydrogen" and "Dutch" (A6, A72).

## Errors found in the dossier itself

1. **L2: "fifteen months".** About 18.7 (B49).
2. **F4 and 4.0 Filter: "One man's list, with one adviser."** The committee decided; see
   BV p. 18, the page after the two letters (B44).
3. **R1: the 1924 conference.** The dossier stops quoting one sentence before
   "Schrödinger, however, who was Austrian ... was invited", and misses the note that it
   was decided to invite Einstein (B39).
4. **R1a(i): Einstein listed among those who "could not have been" there in 1921 or
   1924** (B40).
5. **1.28: Dirac's "chosen by nature" sentence** is manuscript-only (endnote 23), and the
   manuscript has "cn²" (endnote 24) (B15).
6. **1.33: "Stenographers took notes".** BV: "appear to have been taken" (B29).
7. **M3(iii): Dirac's remark on Jordan** is reported speech in the record (B23).
8. **M2(i): the Solvay endowment paying for the building, the stenographers and the
   volume.** Not on the pages cited (B51).
9. **D3: "longest side ... about 600 miles".** Paris–Copenhagen is longer; California is
   ignored (B71). **Sec. 4 intro: "about nine university towns"** has no list behind it
   (B80).
10. **5.4(b): "answered in the same session".** Contradicts 1c, which says sessions are not
    recorded.
11. **Sec. 1, "Kind of night": "the first and only time ... before the whole cast".** No
    source; contradicted by 2c.
12. **5.1, tag line: "DISPUTED ... BV and Howard on one side; Bohr 1949, Heisenberg 1967
    and Ehrenfest 1927 on the other".** The second side is the testimony under
    reinterpretation, not a scholarly dispute. No dissenting historian was read.
13. **Sec. 0: "no usable text layer"** (B1). A later pass can search the PDF directly.
14. **Page numbers:** "innumerable attempts" is PROC p. 409, "based on the intuition" is
    p. 407 (both given as 408); the old-theory sentence is BV p. 94 (given as 96–97);
    Schrödinger's "I do not understand yet the physical meaning" is p. 471 (given as 473);
    Bohm's revival is BV p. 153 (given as 32).
15. **Transcription slips from OCR:** "[of] Leipzig" and "[of] Geneva" have no brackets
    (B5); Lefébure's comment has one question mark, not three (B42).
16. **C1(c): "Chairman of every conference since 1911"** is cited to pages that do not say
    it. NOBEL (Lorentz) does (B75).
17. **Gaps the dossier reports that its own source closes** (BV's endnotes, pp. 26–29,
    which it lists as unread): the second Ehrenfest passage is to Kramers, November 6, 1927
    (note 90); the November 3 letter is in German (note 87); Heisenberg's letter on the
    photograph is to Lefébure, December 19 [1927] (note 2); Kramers's "Thursday" letter is
    March 23, 1928 (note 83); Einstein's refusal is August 16, 1923 (note 9); Lorentz's
    "second tier" letter is to Lefébure, August 27, 1927 (note 40); Lorentz's list of March
    29, 1926 is in Dutch (note 26).
18. **A counter-voice on the dossier's own pages, not used:** Langevin's "the confusion of
    ideas reached its peak" (BV p. 24 and preface) belongs beside Heisenberg's "outward
    completion" in 5.2(f).

Checked and found right where I expected trouble: every age; every weekday; the 29 and the
19; "thirteen months"; "nearly eleven months"; "six weeks" (exact to the Friday); every
quotation from the general discussion that the draft uses, word for word; the Einstein
letter; Bohr's 1949 sentences; the Ehrenfest and Heisenberg extracts; all the Helgoland,
Göttingen and Rockefeller quotations.

## What I could not check

- **Anything in French, German or Dutch.** Every session quotation is confirmed only as
  BV's English.
- **The full Ehrenfest letter of November 3, 1927**, and so what stands in the four places
  BV cut. Bohr's *Collected Works* vol. 6 and the Einstein Papers were not attempted.
- **Einstein after the meeting.** Nothing of his was found in BV by search; the Einstein
  Papers, vols. 15–16, would settle it.
- **Heisenberg 1967, 1969 and 1975** beyond BV's extracts, and so the "tell God" wording.
- **Pelseneer's compilation**: the blackboard, the suspended Thursday, Langevin's remark.
- **The AIP oral histories.** Not retried after the dossier's 403.
- **The five reports** and the discussions after Bragg's and Compton's, except for one
  search showing that Curie speaks on p. 365 and that Einstein speaks in none of them.
- **The photograph, the photographer, the film**, and the Leiden page's "Seventeen of the
  29".
- **Birth dates of the eight participants** whose NOBEL pages I did not fetch, and of the
  twelve with years only. None of their ages is in the draft.
- **Whether Heisenberg had taken up the Leipzig chair by October 1927.**
- **The two cross-chapter claims** (A187, A188).
- **Page images for most pages.** Thirteen were viewed. Everything else from BV was read
  on the text layer, which loses "c", "fi", "ff" and most formula symbols; a wrong word
  hidden by those losses is possible, though none was found on the thirteen pages compared.
- **My own distance figures** use approximate city-center coordinates.
