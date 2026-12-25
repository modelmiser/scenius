# The thirty sheets side by side: first pass (2026-12-22)

Made by `tools/compare_sheets.py` from the current version of each chapter;
the tables are in `grades.md`, the data in `grades.json`. This pass reads
only the grade word at the head of each cell. It does not read the cells'
evidence, the scales, or the misfits. No chapter was changed.

## What the tables show

1. **Five chapters could not be compared at first.** Minton's 1941, Seattle
   1991, Homebrew 1975, Brussels 1927 and Town Hall 1945 (the first five
   written) carry a grade word at the head of only some of their 15 cells. The
   rule "a cell carries exactly one grade word" came after them. Points 2 to
   5 below were written about the other 25; the second pass grades the rest.
2. **Some rows hardly vary, so they tell chapters apart very little.** Place
   is present in 24 of 25. Shelter is weak in 20 of 27 cells that carry a
   word, and never strong. Own account is weak in 19 of 30. Connectors is
   present in 20 of 26, Filter in 20 of 27.
3. **The rows that do vary** are Tools (8 present, 4 weak, 14 absent), Slack
   (13 present, 10 weak, 2 absent), Density (13 and 13), Terms (2 strong, 14
   present, 8 weak, 4 absent), Promotion (4, 13, 10) and Outside resources
   (3 strong, 15 present, 9 weak).
4. **"Strong" follows the century, not the kind of scene.** Of 18 strong
   cells, 13 are in the 16 graded chapters before 1900 (5% of their cells)
   and 2 in the 9 graded chapters after (1%); the other 3 are in Town Hall
   1945. The README's test for strong needs two independent texts of the
   time read on a page image, and for scenes before 1900 those pages are
   free to read. Present, weak and absent do not differ by century (53%,
   33%, 8% before 1900; 53%, 35%, 10% after).
5. **No row is ever "absent" in more than 14 chapters, and seven rows are
   never absent at all.** A sheet whose rows are nearly always at least weak
   cannot say which of them a scene needs.

## What the tables cannot show

- **There is nothing to compare a scene with.** All thirty were chosen
  because something came of them. A row present in 24 of 25 famous groups
  may be as common in groups nothing came of. The sheet has no column for
  the outcome and the book has no case that failed.
- **A grade word hides its scale.** "Present" at the scale of a room and at
  the scale of an industry are counted alike here.
- **The grades were given by different rules at different times.** The
  ruling on "independent" (2026-12-21) was applied to chapters 21 to 28
  only; the strong cells of chapters 5 and 9 to 20 were never re-tested.

## Second pass (2026-12-22): all thirty graded, six rows read

**Comparison grades.** 53 cells of the five early chapters had no grade word.
I gave each one by reading the cell as it stands, with no new research, and
a one-line reason (`early-grades.json`; marked `*` in `grades.md`). The
chapters are not changed and none of the 53 is strong. With them, the rows
over all thirty read: Place present in 29; Connectors present or strong in
25; Filter in 24; Shelter weak in 23 and never strong; Tools absent in 14;
Promotion absent in 13 and weak in 13.

**The six rows that vary, read for what the cells say.** I read the opening
300 or so characters of each of the 180 cells. The counts below are my
reading of those openings, not a check of the chapters, and each "about"
could move by two or three.

- **Tools follows the field of the work.** It is present in the eleven
  chapters where the work was experiments, machines, computing or recorded
  music (Gresham College, the Lunar Society, Menlo Park, Brussels 1927,
  Minton's, Hanover, MIT, Engelbart, Homebrew, the Entry, Seattle). It is
  absent in every chapter where the work was writing, reform or religion.
  At least five of the "absent" cells then say the group used print to
  multiply its work; the row's words "new or newly affordable" keep that
  out.
- **Promotion is narrow by its wording.** It asks for payment for press or
  a designed look. It is present in four chapters, two of them groups of
  visual artists who designed their own journal (Vienna, the Vorticists).
  Most other cells say "no payment for press was found", and several add
  that the newspapers were not searched.
- **Terms follows whether the work could be sold.** It is strong in the two
  magazines, where the question was who got paid; present where there was
  a contract, statutes or a resolution; absent where there was nothing to
  sell (the Holy Club, Ripley's house, Brussels 1927). Across about thirteen
  chapters, from 1781 to 1991, the cell quotes the group saying at the time
  that the work was not for profit, or faulting someone for selling out.
- **Slack: nearly everyone had another living.** In about 23 of 30 the cell
  names posts, pupils, a clerkship, a day job or private income. The weak
  and absent grades mostly say "pay not found", not "they lived on the
  work". The clear exceptions are the two funded laboratories (Menlo Park,
  Engelbart), where the work was the job.
- **Outside resources are mostly small and in kind.** In about thirteen
  chapters the thing supplied is a room lent or let free (a college
  chamber, a hall, a house, a fish-house, a school field, a laboratory).
  In about nine it is someone else's press or label carrying the risk.
  Large money appears only for laboratories and institutes (the Edison
  company, Rockefeller, ARPA). Families appear in about six.
- **Density was graded by two readings of one rule.** The row counts
  meetings "without arranging to" and also "a standing occasion where
  whoever came, came". Some chapters count a fixed weekly meeting as a
  standing occasion and grade present (Gresham College, Homebrew, and the
  Holy Club after today's read-through). Others call fixed meetings
  "arranged" and grade weak (the PRB's monthly meetings, Ripley's house,
  the Secession, Hanover). About eight weak grades turn on this.

**What this adds up to.** The rows that vary do so for three reasons that
are not about how a scene works: the field of the work (Tools, Terms,
Promotion), how a row's wording was read when the chapter was written
(Density), and whether pay records survive (Slack). What recurs across
nearly all thirty is plainer than the sheet's grades: another living, a
borrowed room, someone else's press, and in almost half a stated refusal
to work for money. Those four are the candidates for a finding. Without a
group nothing came of, none can be called a cause.

## Third pass (2026-12-22): the four recurring things, checked

Three readers each read ten chapters in full and answered four questions
per chapter from the chapter's own words, with a quotation and line number
for each answer and any evidence the other way (`four-things.json`; table in
`four-things.md`). They were told the impression was to be tested and that
"no" and "not known" were expected. All 120 quotations were then found by
script at the lines given; the script was first shown to reject a made-up
quotation and a real one at the wrong line. I did not re-judge the verdicts,
and the readers flag about fifteen as close calls.

| Thing | yes | no | not known | later or outsider only |
|---|---|---|---|---|
| Another living | 25 | 1 | 4 | |
| A borrowed room | 10 | 9 | 11 | |
| Someone else's press | 9 | 9 | 12 | |
| A stated refusal of money | 12 | 13 | | 5 |

- **Three of the four do not hold.** A borrowed room, someone else's press
  and a stated refusal of money are each a clear yes in about a third of
  the chapters and a clear no in about a third. My counts in the second pass
  (13, 9 and 13) were near the yes column, but I had not counted the noes.
  They are things some scenes had, not things scenes have.
- **Another living holds in 25 of 30, and less firmly than the number
  looks.** It is usually shown for one to four members, often from a later
  list or memoir. Where the work was unpaid by its nature (climbing,
  visiting prisons, a political meeting) it could hardly be otherwise. The
  one clear no is Brook Farm, where members lived on the farm; the four
  not-knowns include both funded laboratories.
- **"Not known" is the largest answer for rooms and presses.** In 11 and 12
  chapters the chapter names the room or the printer and does not say on
  what terms or who paid. The research was not asked those questions.
- **The refusal of money, where it is a yes, is often qualified.** The
  readers mark six of the twelve as a cap on profit, one man's view, a
  spoken remark or an unsigned editorial. Five more are later memory or an
  outsider's report. Thirteen chapters have nothing of the kind, and in
  several the group plainly sought money.

**What this leaves.** One thing recurs: most of these people did not need
the new work to pay them. It is weakly evidenced, partly true by the nature
of unpaid work, and untested against any group nothing came of.

## Fourth pass (2026-12-22): the first group nothing came of

`edinburgh-1755`, the Edinburgh Review of 1755-56 (two numbers), was put
through the same pipeline to version 3 and set beside `edinburgh-1802`. The
rule for choosing it is in `CONTROLS.md`; the two sheets are side by side at
the foot of `grades.md`.

| | Strong | Present | Weak | Absent |
|---|---|---|---|---|
| 1755 (stopped after two numbers) | 0 | 2 | 9 | 4 |
| 1802 (ran to 1929) | 3 | 7 | 3 | 2 |

The four questions of the third pass, answered by me from each chapter:

| | Another living | A borrowed room | Someone else's press | A stated refusal of money |
|---|---|---|---|---|
| 1755 | yes, by attribution of 1807 and 1818 only | not known | not known ("Printed for" two booksellers; who paid not found) | no |
| 1802 | yes | no | yes (later accounts) | yes |

- **The difference between the two sheets is mostly the archive.** ("Every
  row" below is wrong; see the sixth pass.) Every row
  where 1802 is higher is a row filled from the letters of Horner, Jeffrey
  and Smith, which were kept and printed because the Review lasted and the
  men became known through it. For 1755 no letter, minute or account of the
  makers was found, and no text of the time that was opened names one of
  them. The outcome decided what survived, and what survived decides the
  grades.
- **Where both have a record of the time, they agree.** Rules and Record are
  present in both; Promotion is absent in both; Slack and Own account are
  weak in both. The men were, by attribution, of the same kinds (advocates,
  ministers, a professor), in the same town, with other livings.
- **No text of the time says why the first one stopped.** Its second number
  promises a next. The reasons given are of 1807, 1818 and 1846, and differ.
- **One difference is on the page in both.** The Review of 1755 bound itself
  to notice every book published in Scotland in the half-year, and a letter
  in its own second number says it cannot be supported "with any degree of
  spirit" on that plan. The sheet has no row for a plan the makers set
  themselves; the README ruled on 2026-12-17 that such a plan is noted and
  not logged. It is the only contrast in the pair that does not come from
  the archive.

**What this means for the method.** A matched pair was meant to hold the
field and the town fixed. It does. But a group nothing came of leaves so
little that its sheet measures the leaving. More pairs chosen the same way
would repeat this. A pair would have to be one where the failed group kept
its own papers (a body with a minute-book, a company with accounts) for the
sheet to compare the groups and not their archives.

## Rulings of 2026-12-23, and what they changed

The two questions the second pass left open were ruled (README, "Rules of
the form"). **Density:** a meeting on a fixed day that recurs without a
fresh summons counts as a standing occasion. Two cells had called such a
meeting arranged; one grade moved (the Lunar Society, weak to present). The
second pass guessed "about eight" grades turned on this. Read cell by cell,
the others were weak for other reasons: their meetings were summoned or
single, or the record of them is later memory. **Tools:** the grade goes by
"new or newly affordable", so print still leaves a literary scene absent;
one cell graded otherwise moved (the Society of Arts, weak to absent). The
row totals are now Density 18 present, 12 weak; Tools 11 present, 4 weak,
15 absent. The counts in the passes above are as they stood on their dates.

## Fifth pass (2026-12-23): a group nothing came of that kept its papers

*Several statements in this pass were corrected on 2026-12-24; see the
sixth pass. It is left as written.*

`fruitlands-1843`, the household at Harvard, Massachusetts, of June 1843 to
January 1844, was put through the same pipeline to version 3 and set beside
`brookfarm-1841`. It was named in `CONTROLS.md` before any research, and
chosen because its members' letters and diaries of the time are in print.

| | Strong | Present | Weak | Absent |
|---|---|---|---|---|
| Fruitlands 1843 (about seven months) | 2 | 10 | 2 | 1 |
| Brook Farm 1841 (six years) | 0 | 10 | 3 | 2 |

The four questions of the third pass (Fruitlands answered by me from the
chapter; Brook Farm as the third pass's reader gave them):

| | Another living | A borrowed room | Someone else's press | A stated refusal of money |
|---|---|---|---|---|
| Fruitlands | no: one founder's savings, all put in; none found for the other | yes: the buildings were lent for a year; the land was bought | yes: two journals printed its letters; who paid was not found | yes, in print, August 1843 |
| Brook Farm | no | no | no | yes |

- **The failed group's sheet is the fuller one.** It is higher on five rows
  (Slack, Density, Filter, Record, Promotion), equal on ten and lower on
  none. With papers in hand, a group nothing came of grades like the groups
  something came of. This bears out the fourth pass from the other side:
  the thin sheet of 1755 was the thin archive.
- **No row tells the two apart in the direction a cause would need.** Every
  difference runs toward the household that broke up in seven months.
- **The fuller sheet is again partly the archive.** Record and Density are
  strong because a visitor, a neighbour and two children kept diaries that
  were later printed. They were printed because the persons became known,
  not because the household lasted.
- **The two questions never asked before were answered here.** The land was
  bought with one founder's savings, less a note another man signed and
  then declined to pay; the buildings were lent for one year; who paid the
  printers was not found. A year's loan of the buildings and a note falling
  due in the first autumn are on the page before the end. The chapter
  adopts no cause, and the sheet has them under Rules and Outside resources
  as "present", the same word Brook Farm has.
- **Texts written before the end speak of persons, the family and a debt.**
  Failed crops and hunger as the cause were found only in later tellings.

**Cautions.** I knew the outcome when I ruled on who was inside. The
Density cell was regraded from present to strong by me at version 3, on the
read-through's finding that the README's test is met; Stakes meets it
narrowly on a child's sentence and was held at present. With both held,
the counts would be 1, 11, 2, 1, and the first point would stand. Nearly
every text of the time is one founder's, printed with cuts sixty years on;
the other founder's journal is said to be destroyed. Two pairs are two
pairs.

**What the two pairs say together.** A grade word on this sheet does not
separate a group that lasted from one that did not, whether the failed
group left little (1755) or much (1843). What differed at Fruitlands is in
the particulars the cells hold (a loan for one year, a note, who did the
work) and not in the grades.

## Sixth pass (2026-12-24): corrections after review

The book and an essay about it were read cold twice and put to a panel of
four reviewers, three of them models of other makers. They found no wrong
count. They found these, each checked by me against the files:

- **Fourth pass, "Every row where 1802 is higher is a row filled from the
  letters".** False. Outside resources in 1802 rests on accounts of 1846
  and 1873, and Record partly on an outsider's printed notice. "Most rows"
  is true. The same pass says "Rules and Record are present in both";
  Record is strong in 1802. It also says Promotion is absent in both, but
  for 1755 the newspapers were not opened, so that is not a record of the
  time. And on one row, Tools, 1755 is the higher (weak against absent).
- **Fifth pass, "bears out the fourth pass ... the thin sheet of 1755 was
  the thin archive".** More than the pair shows. It shows that a failed
  group with printed papers can fill a sheet. That is consistent with the
  fourth pass and does not prove it.
- **Fruitlands Density.** I raised it to strong at version 3. One cold
  reader and three of the four panel seats found the written test not met:
  one hand is tagged reconstructed, the fact-check passed the texts and
  did not rule on what they show, and the cell did not say every hand is
  inside. Returned to present at version 4. Fruitlands is now 1 strong, 11
  present, 2 weak, 1 absent: higher than Brook Farm on four rows (Slack,
  Filter, Record, Promotion), equal on eleven, lower on none.
- **The other grades were disputed by the chapter's own cold reader,** and
  the fifth pass named only Density. The reader thought Slack (weak) and
  Record (present) too high, and Filter, Connectors and Terms arguable downward (Rules in its
  qualifier only); the read-through also said Filter may be weak. With
  the two firm ones taken down, Fruitlands is higher on two rows (Filter,
  Promotion) and lower on none. With every arguable one taken down, it is
  higher on one (Promotion) and lower on two (Connectors, Terms). The
  sheets are about level; "the fuller sheet" was too much.
- **Stakes.** The fifth pass says Stakes "meets it narrowly". The cell as
  it stands says one hand, because the second hand's sentence was cut from
  the sheet at version 3 and not put into the history. Stakes is present
  on one hand.
- **Unlike spans.** Brook Farm's sheet covers April to the end of 1841.
  Fruitlands's covers its whole life. Not said before.
- **"What differed at Fruitlands".** One-sided. The two questions on terms
  and the printer were put to the Fruitlands researcher only. Brook Farm's
  chapter shows the community on the farm from April and buying only in
  October, on mortgage. The particulars are not shown to be differences.
  The household also ended in January 1844, before the buildings' term ran
  out.
- **"Crops and hunger as the cause only in later tellings".** The chapter
  does not carry this; its sentence was faulted by the fact-check and cut.
  A line of the time on crops stands in the chapter. Withdrawn from the
  conclusion.
- **The four questions for Fruitlands** were answered by me, not by a
  separate reader as in the third pass, and "someone else's press: yes"
  where who paid was not found is "not known" by the third pass's wording.
- **Blinding.** No file records what each researcher was told. The rule
  says the researcher is not told the group's role. Both knew the group
  had ended. The second researcher read a method page that mentions
  comparison groups in general.
- **`arts-1754` Density** had been passed over when the ruling of
  2026-12-23 was applied: its cell said weekly meetings on a fixed day did
  not count. Regraded to present at version 5. The thirty are now 250
  present, 140 weak, 42 absent, 18 strong; Density is present in 19 and
  weak in 11.
- **Rulings I made that were marked for the owner and not recorded:**
  Filter kept at present; the music teacher kept inside; "One event
  passes" kept in the Luck note. Now listed on the open-questions page (`OPEN.md`).
- **`tools/build_checked.py`** misread the newer corrections files, so
  twelve chapters' "Not checked" lists printed the word "new" for every
  entry. Fixed and rebuilt.

## What was done next, by date

- Done 2026-12-22: the five early chapters graded for comparison, and the
  six varying rows read (second pass, above).
- Done 2026-12-22: the four recurring things checked against the full
  chapters (third pass, above). Three did not hold.
- Done 2026-12-23: Density and Tools ruled (above).
- Done 2026-12-23: a second pair, with a failed group that kept its papers
  (fifth pass, above).
