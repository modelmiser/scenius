# Fact-check: `draft-v1.md` (Menlo Park 1975, Gordon French's garage)

Checked 2026-12-14 against `dossier.md` (Pass A) and against re-opened sources (Pass B).
Accuracy only; prose not reviewed. The draft and the dossier were not edited.
Line numbers are those of `draft-v1.md`. Source keys are the dossier's.

## How Pass B sources were reached (read this before trusting a verdict)

- **Downloaded and read directly** (no summarizing tool in between): the twelve Computer
  History Museum newsletter scans (NL1 to NL-V2-1), the bitsavers scans (NL-V2-2, NL-V2-14,
  the Faire insert, PAT76, GROSCH76), PE7501, the NOAA data service, SHUSTEK02, FELS08,
  and the web pages DIGIBARN, LASH, FELS-MEM, SHUSTEK13, SHUSTEK-DB, MARKOFF00, DOMPIER05,
  WOZ84b.
- **Page images I looked at myself:** FLYER; NL1 (whole page); NL2 (the front essay, the
  treasury report, the Lompoc letter, the McCarthy item, Wozniak's entry); NL4 (front
  page); NL8 (the survey paragraph); NL-V2-1 (the Gates letter); NL-V2-2 (the Hayes
  letter); NL-V2-14 (the milestones list); PAT76 (all three pages). "Image" below means
  one of these. "Text layer" means the scan's machine-made text, read by me, not viewed
  as an image. NL8 and NL10 have no text layer; I ran my own OCR and viewed the NL8
  passage as an image.
- **Could not open:** WOZ84a. The atariarchives page returns only "Please confirm you are
  human to enter the archive." The Internet Archive copy the researcher used was refused
  to me by this session's permission system, and I did not try another route. Every
  quotation from WOZ84a therefore stands on the dossier alone.
- **Could not open: all four books.** A university-hosted PDF of Levy's *Hackers* turned up
  in a search; the server refused the connection. The publisher's reader page returned
  HTTP 403. The public book-search service returned "quota exceeded" on four queries (one
  per book). I stopped there. Nothing in this report comes from Levy, Freiberger and
  Swaine, Markoff's book, or *iWoz*.
- **Not re-opened:** NL5, NL-STAFF beyond its one page, BLS, HENRYFORD, the Wikipedia
  articles, the hotel/MITS items. Claims resting only on these are not in Pass B.
- Image crops are in `scratch/img/` (a session
  directory; it will not survive a reboot).

## Counts

**Pass A (125 claims):** FAITHFUL 84 · OVERSTATED 30 · WRONG TAG 4 · MISREAD 5 · NOT IN DOSSIER 2

**Pass B (73 checks):** CONFIRMED 61 · WRONG 7 · COULD NOT OPEN 5

"WRONG" in Pass B means the dossier's (or draft's) reading of the source is wrong; in
every one of the seven the quoted words or figures themselves are in the source.

---

## Pass A: draft against dossier

Tags are the draft's own [D]/[R]. "Dossier row" uses the dossier's numbering. Every
replacement wording carries its source in parentheses; where I could not source one it
says "unsourced suggestion".

### Header and "What this is about" (lines 1–47)

| # | Draft words (line) | Dossier row | Verdict | Replacement wording / note |
|---|---|---|---|---|
| A1 | "Four limits apply throughout ... were not opened at all ... have not been checked against the page images" (6–12) | 0; 8a; sec. 2 | FAITHFUL | Limit 2 is now partly out of date: Pass B checked the NL1, NL2, NL4, NL8, NL-V2-1, NL-V2-2, NL-V2-14 and PAT76 quotations against images. |
| A2 | "In early 1975 a computer was a machine that an institution owned." (16) | none; cut against by 1.22 | OVERSTATED | Untagged, and the draft's own line 82 has six people with working home-built computers (NL1). Cut the sentence and open on the price. If kept: "In early 1975 nearly all computers belonged to institutions" is an **unsourced suggestion**; the dossier has no figure (I8, H9 "not found"). |
| A3 | "A small one, called a minicomputer, cost several thousand dollars by one magazine's account. [D]" (16–18) | H8 | FAITHFUL | The magazine's words are "it doesn't cost several thousand dollars" (PE7501, text layer). |
| A4 | "could rent time on a shared one over a telephone line. [D]" (18–19) | H10 | FAITHFUL | |
| A5 | "That January a hobby magazine ... put a computer on its cover ... $397, or assembled for $498 ... 'in a color TV-receiver's price class'. [D]" (21–25) | H1, H2; timeline "Late 1974" | OVERSTATED | Date tightened. The dossier's timeline row is "Late 1974 ... cover-dated January 1975" and its source key says "on sale late 1974". "In its issue dated January 1975" (PE7501 cover date; the on-sale date is the dossier's, resting on Felsenstein's "November 1974" memory, FELS-MEM). Prices and quotation are right. |
| A6 | "a metal box with a row of switches and small red lights ... enough memory for 256 characters ... no keyboard and no screen, and it could not save a program ... [D]" (27–30) | H3 | FAITHFUL | Faithful to H3. Note for v2: none of H3's quoted words states the three absences; they are the researcher's inference from the article (see Dossier errors 12). The magazine says "256 words" (PE7501). |
| A7 | "In March 1975 nothing could yet be bought to plug into it. [D]" (30–31) | H4; 1.29 | OVERSTATED | Hedge dropped. The source is one member's report of the maker's position. "In early March a member back from the factory reported that the maker had no add-ons available until its back orders were filled. [D that he reported it]" (NL1, image). |
| A8 | "Within a year about 300 people were coming to its meetings every two weeks. [D]" (35–36) | D2; timeline Jan 7 and Apr 28, 1976 | FAITHFUL | "At least 300" on January 7, 1976 (NL-V2-1); "about 300" in PAT76. The counts for June 1976 and January 1977 are 250 and 240 (NL-V2-14, image). |
| A9 | "One member later counted 23 companies that came out of it. [R] One was Apple." (36–37) | 5.5k | FAITHFUL | "One was Apple" is untagged; it is the same 2008 sentence ("And this included Apple", FELS08) and should share the [R]. |
| A10 | "Nothing was built on the first night, and nothing was shown running. What was started was an organization: a list of people, a newsletter and a date" (39–41) | 1.35; 1.25; 1.31 | OVERSTATED | Two things. (i) The dossier's 1.35 is "No demonstration of a running program is recorded"; NL1 has an Altair whose "red LEDs blink and flash nicely" and a tape transport that Ken "unboxed and demonstrated". "No running program is recorded" (NL1, image). (ii) "a list of people" on the night is Felsenstein's memory only (1.25, RECONSTRUCTED); NL1 records a newsletter and a date. Drop "a list of people" or tag it [R]. |
| A11 | "Four things are commonly said." (44–47) | sec. 5 headings only | NOT IN DOSSIER | The dossier lists the four as headings and cites nobody who says them (same fault as Seattle A3). Either cite a holder for each or write "A common short version goes". |

### "One night" (lines 49–128)

| # | Draft words (line) | Dossier row | Verdict | Replacement wording / note |
|---|---|---|---|---|
| A12 | "The announcement was a printed half-sheet. One copy survives, hand-dated February 17 and signed 'Fred Moore'." (51–52) | 1.4; 1.7; RC2 | OVERSTATED | "Half-sheet" rests on Felsenstein's later "half-page flyers" (1.7, RECONSTRUCTED); the only word from the time is "post card" (NL2 treasury, image). RC2 says "at least one copy" survives, not one. "The announcement was a small printed notice; the treasury report calls it a post card. At least one copy survives ..." (FLYER image; NL2 image). |
| A13 | Flyer quotations: "AMATEUR COMPUTER USERS GROUP / HOMEBREW COMPUTER CLUB . . . you name it."; "Are you building ... time-sharing service?"; "Wednesday nite, March 5th, 7 pm at the home of Gordon French 614 18th Ave., Menlo Park" [D] (53–57) | 1.4 | FAITHFUL | Word for word on the image (B1). |
| A14 | "someone has added by hand: 'Hope you can come. There will be other Altair builders there.' [D]" (57–59) | 1.4 | FAITHFUL | |
| A15 | "It went out as a post card, which cost the club $8.00. [D]" (61) | 1.6 | FAITHFUL | The treasury line is "The initial post card announcement cost $8.00" (NL2, image). That the surviving sheet is one of those post cards is an inference nobody has checked. |
| A16 | "One person remembers seeing it on a bulletin board in a high school's computer terminal room. Another remembers a friend showing him a copy. [R]" (61–63) | 1.6 | FAITHFUL | |
| A17 | "Moore is remembered as keeping a file of names collected at a storefront computer center in Menlo Park. [R]" (63–65) | 1.8 | FAITHFUL | |
| A18 | "Gordon French was 39 by a general reference, a programmer who worked on contract." (67–68) | sec. 2 | FAITHFUL | |
| A19 | "One later newspaper account says he had earlier helped design missile guidance systems. [R]" (68–69) | sec. 2; K5 | MISREAD | The dossier quotes "a weapons designer who helped build missile guidance systems". "...says he had been a weapons designer who helped build missile guidance systems." (MARKOFF00, re-read as the nettime repost). |
| A20 | "Fred Moore was a peace activist in his thirties. No source says what he lived on. [R]" (69–70) | sec. 2; K8 | FAITHFUL | "No source opened", strictly. |
| A21 | "Rain was measured nearby that day: about a quarter of an inch at the two closest gauges checked. [D]" (72–73) | 1.10 | MISREAD | The two quarter-inch readings in 1.10 are San Francisco airport (0.26) and Redwood City (0.24). The third gauge, Palo Alto, read 0.08, and the dossier does not rank the gauges by distance beyond calling Redwood City "the nearest station I pulled". By the stations' published coordinates Palo Alto is the second closest and the airport the farthest (B68). "Rain was measured that day at all three gauges checked: about a quarter of an inch at Redwood City and at San Francisco airport, less at Palo Alto." (NOAA, re-pulled.) See B68 for what the gauges' reading hours add. |
| A22 | "People who were there remember a rainy night. [R] The gauges do not say what hour it fell." (73–74) | 1.11 | FAITHFUL | B68 narrows the second sentence. |
| A23 | "Thirty-two people came. That is Moore's count, printed ten days later in the first newsletter. [D]" (76–77) | 1.12 | FAITHFUL | |
| A24 | "A local newspaper a year later printed 22, and one man who was there said in 2002 that it was 'probably a dozen'. [D that these were said.]" (77–79) | 1.13 | FAITHFUL | Felsenstein's "30" (1.13) is left out here and appears only at line 331. |
| A25 | "No list of who came survives in anything read for this chapter. [D]" (79) | 1.16 | FAITHFUL | |
| A26 | "'from all over the Bay Area---Berkeley to Los Gatos'. [D]" (81–82) | 1.15 | FAITHFUL | |
| A27 | "Six already had home-built computers working. Some were designing around an older, weaker chip, the Intel 8008. Several had sent for the Altair kit ... 'a good cross section of both hardware experts and software programmers'. [D]" (82–85) | 1.22; H7 | FAITHFUL | "Older, weaker" and "Intel" are the dossier's gloss (H7), not NL1's words. |
| A28 | "One of three high school students who came remembers that they were the youngest there, 'and rather shy and quiet'. [R]" (85–86) | 1.22 | FAITHFUL | |
| A29 | "The meeting was in the garage. [D] Moore's account, the only one written at the time, gives first names only. After 'a quick round of introductions', talk 'poured forth in a spontaneous spirit of sharing'. [D]" (88–90) | 1.2; 1.19; 1.24 | FAITHFUL | "The only one found": LASH says French kept notes of meetings (dossier 8b). |
| A30 | "'Bob' handed out the latest issue of ... the *People's Computer Company*, and showed an Altair 8800 'which had arrived that week (the red LEDs blink and flash nicely)'. [D]" (92–94) | 1.23a, b | FAITHFUL | |
| A31 | "He was probably Bob Albrecht, who ran that paper. [R]" (94–95) | 1.19 | FAITHFUL | |
| A32 | "A man who was there remembers the machine sitting 'turned on but doing nothing'. [R]" (95–96) | 1.23a | FAITHFUL | |
| A33 | "'Ken' unboxed a cassette tape mechanism and demonstrated it." (98) | 1.23c | FAITHFUL | Faithful to 1.23c. NL1 says "the impressive Phi-Deck tape transport"; "cassette" is not in the newsletter (Dossier errors 13). |
| A34 | "'Marty' passed out a chip maker's manual 'and let it be known that he could get anything we want'. [D] He was probably Marty Spergel, who sold electronic parts. [R]" (98–100) | 1.23d; 1.19 | FAITHFUL | |
| A35 | "'Steve' reported on a visit to MITS. About 1,500 ... 1,100 more that month ... [D that he reported this ...] He was probably Steve Dompier. [R]" (102–106) | 1.29; 1.19 | FAITHFUL | |
| A36 | "'a short dispute over HEX or Octal' ... 'until someone mentioned ...'. [D] They talked about standards ... 'quantity buying, cooperation on software', sharing experience in design, classes. [D]" (108–112) | 1.26–1.28 | FAITHFUL | |
| A37 | "Moore wrote down the answers: text editing and storage; control of heating, alarms and sprinklers; 'GAMES: all kinds'; music; small robots; 'small business applications and neighborhood memory networks'. [D]" (114–117) | 1.30 | FAITHFUL | |
| A38 | "French suggested that everyone give a dollar. They collected $23.63. [D]" (119) | 1.14; 1.32 | FAITHFUL | |
| A39 | "'We decided to start a newsletter and meet again in two weeks.' ... 'Marty held up an 8008 chip, asked who could use it, and gave it away!' [D]" (120–122) | 1.31; 1.23e | FAITHFUL | |
| A40 | "French's own home-built computer was in the house, by the account of one of the students ... [R]" (124–125) | 1.23f | FAITHFUL | |
| A41 | "No words spoken that night by a named person were written down at the time. No photograph or recording of it was found. [D]" (127–128) | 1.34; RC5; 8b | OVERSTATED | The dossier's finding is that none survive in what was opened, and 8b records that French's own meeting notes exist and were not seen. "No words spoken that night by a named person have been found in any record from the time." (dossier 1.34, 8b). |

### "How they came to be in that room" (lines 130–156)

| # | Draft words (line) | Dossier row | Verdict | Replacement wording / note |
|---|---|---|---|---|
| A42 | "The kit came from New Mexico, by way of a magazine edited in New York. [D]" (132) | L1; 7a | FAITHFUL | The masthead address is One Park Avenue, New York (PE7501, text layer). |
| A43 | "most addresses are within about 15 miles of the garage, with a few as far as Berkeley, Santa Cruz County and Sonoma County. [D for the addresses ...]" (133–136) | D3 | OVERSTATED | "A few" understates. D3 names eight outlying towns. By my count of the NL2 text there are 29 entries, of which 18 or 19 are within about 15 miles and 10 are beyond (two Oakland, two Berkeley, San Rafael, Cotati, Soquel, Felton, Los Gatos, San Jose); the distances are my own straight-line figures from approximate coordinates. "about two thirds of the addresses are within about 15 miles of the garage; the rest run from Sonoma County to Santa Cruz County" (NL2 text layer; **the fractions are my count and my estimates, not re-measured on a map**). |
| A44 | "Several already knew a storefront in Menlo Park run by the *People's Computer Company*, where the public could use computer terminals. [R]" (138–139) | D4; 1.8 | OVERSTATED | D4 has two people (Felsenstein at the potlucks, Lash at the terminals). The storefront in the sources is the "Community Computer Center", which Felsenstein calls "a direct offshoot or maybe ... the parallel organization" of the paper (FELS08). "At least two of those who say they came already knew the Community Computer Center, a Menlo Park storefront tied to the *People's Computer Company* ..." (FELS08; LASH). |
| A45 | "Moore's file of names is said to have been built there. [R]" (139–140) | 1.8 | FAITHFUL | |
| A46 | "One account says the meeting was called because a review Altair had been sent to the paper. [R] The dates do not fit well ... [D] The announcement does not promise a machine to see. It promises 'other Altair builders'. [D]" (140–145) | 1.9 | FAITHFUL | The same witness's memoir puts the review machine's arrival "In February of 1975" (FELS-MEM), which does fit the February 17 date; 1.9 has this and the draft drops it. |
| A47 | "Many of those who came held jobs in the industry." (147) | 1.16; K2; K3 | OVERSTATED | The sentence is about the garage; the evidence offered is the April member list, which 1.16 says "must not be used as an attendance list". "Many members did, by the club's own description and by a visitor's a year later" is supportable: "top flight professionals and leaders in the industry" (NL4, image); "a lot of guys from computer companies" (PAT76, image). For the garage itself the sources name a contract programmer, a graduate student at SLAC, a SLAC machinist and a Hewlett-Packard engineer, all from later memory (sec. 2). |
| A48 | "The member list of April 1975 has three people citing access to Hewlett-Packard computers at work. [D]" (147–148) | D5; K3 | OVERSTATED | Two entries say "access": Gonzalez ("have access to 2100 HP computer with disk OS") and Oetzel ("have unlimited access to 2 or 3 HP 2100 systems"). The third HP entry, Hughot, says "have: HP-2114-A, 8K, TTY". No entry says "at work" or names an employer. "The member list of April 1975 has two people citing access to Hewlett-Packard 2100 computers; neither says whose." (NL2, text layer.) |
| A49 | "Len Shustek, says he was a Stanford graduate student who spent much of his time at the Stanford Linear Accelerator Center, a federal physics laboratory. [R]" (149–151) | sec. 2; K6 | FAITHFUL | "Federal" has a source the draft does not cite: "a Federal nuclear laboratory" (FELS-MEM); "government-funded" (SHUSTEK13). |
| A50 | "Lee Felsenstein, 29, came from Berkeley, where he did electronics design on contract; a friend drove him down in a borrowed pickup truck. [R]" (151–153) | 1.18; C4 | MISREAD | Reversed. The dossier's own quotation is Felsenstein's: "I drove him down in my pickup truck, at least the one I was borrowing." Felsenstein drove Marsh. "...he drove a friend, Bob Marsh, down in a pickup truck he was borrowing. [R]" (FELS08, re-read; FELS-MEM: "Bob asked me to take him in my borrowed pickup truck"). |
| A51 | "Steve Wozniak, 24, designed calculators at Hewlett-Packard. [D for the job.]" (153–154) | sec. 2 | FAITHFUL | The record is from April 1976: "Wozniak designs calculators at Hewlett/Packard in Cupertino" (PAT76, image). |
| A52 | "That he was in the garage rests on his own statement in 1984 and on Felsenstein's memory. No record from 1975 confirms or contradicts it. [R]" (154–156) | 1.20 | FAITHFUL | Felsenstein's memory is tied to something that postdates the night: "I remember Steve Wozniak at the first meeting and his item in the handout ... in the signup list" (FELS08). The only such item found is the NL2 entry of April 12. |

### "After the night" (lines 158–206)

| # | Draft words (line) | Dossier row | Verdict | Replacement wording / note |
|---|---|---|---|---|
| A53 | "The club met in the garage once. The second meeting, on March 19, was announced for a conference room at Stanford's Artificial Intelligence Laboratory. A later one, on April 16, was in the auditorium of a private school. From May 14 the club met at the Stanford Linear Accelerator Center, every second Wednesday. [D]" (160–164) | 1.36–1.40; 5.1a | FAITHFUL | "Private" has no source in the dossier (the newsletter says only "Peninsula School"; Felsenstein's "private Menlo School" is the wrong school by 1.42). Line 324 then calls the same school a public institution. See A116. |
| A54 | "The room there had been arranged by Shustek and a colleague. [D that they were thanked for it; R for the rest.]" (164–165) | 1.40; C7 | FAITHFUL | The thanks read "for setting up the auditorium for our use" (NL4, image) and, in the May 10 issue, "Thanks to Frank and L..." under the announcement (NL3, text layer, partly illegible). |
| A55 | "The first newsletter came out on March 15, one typed page. Copying cost $10.90 and postage $4.00. [D]" (167–168) | RC1; timeline | FAITHFUL | On the image NL1 is one page set in a proportional face with bold display heads, not typewriter type. "One page" is safe; "typed" is the dossier's word and I could not confirm it (my reading of the image only). |
| A56 | "The second, on April 12, counted 'about 60 members so far' and printed what each had and needed. [D]" (168–169) | 1.16; RC4 | OVERSTATED | Count covers less than the sentence implies. The list is of those who turned in a questionnaire: the dossier says "30-odd member entries"; I count 29 (NL2, text layer). "...and printed what about thirty of them had and needed." |
| A57 | "By August the mailing list was near 300. [D]" (169–170) | timeline Aug 20 | FAITHFUL | |
| A58 | "On April 16, Steve Dompier's Altair played a tune ... 'for playing "Fool on the Hill" with his Altair for our enjoyment'. [D]" (172–173) | 1.38 | FAITHFUL | The newsletter says "Steve"; the surname is from DOMPIER05 and later accounts. |
| A59 | "By later accounts the machine had no sound output: its wiring leaked radio noise, and a radio placed beside it picked up the tune. [R]" (174–175) | 1.42; R6 | FAITHFUL | |
| A60 | "This was at least the fourth gathering, though later memories make it the second or third. [D]" (175–177) | 1.42; 5.8f | FAITHFUL | |
| A61 | "That spring Felsenstein took over the chair from French, who by Felsenstein's account had a six-month contract in Baltimore. [D for the change; R for the reason.]" (179–181) | 1.41 | FAITHFUL | |
| A62 | "In August Moore left for Washington, D.C., five months after the first meeting. [D]" (181–182) | timeline Aug 6; 5.8c | OVERSTATED | The record is an announcement, not a departure: he "announced during the August 6, 1975 meeting that personal plans will take him to the Washington D.C. area" (NL6, text layer). "On August 6, five months after the first meeting, Moore announced he was leaving for the Washington, D.C., area." |
| A63 | "Attendance grew: about 100 in August 1975, 'over 200' in December, 'at least 300' in January 1976. [D]" (184–185) | D2 | OVERSTATED | "Approaching 100" (NL6) becomes "about 100", and the two October figures between (about 80 and about 120, NL8) are skipped, so a dip is hidden. "Attendance was 'approaching 100' in August 1975, about 80 and then about 120 at the two October meetings, 'over 200' in December and 'at least 300' in January 1976." (NL6, NL8, NL10, NL-V2-1.) |
| A64 | "In October 1975 a show of hands counted 38 computers 'up and running' among members, 22 of them Altairs." (185–186) | timeline Oct 15; H12 | NOT IN DOSSIER | "A show of hands" is not in the dossier or the newsletter, which says "A quick survey of members attending the October 15, 1975 club meeting" (NL8, image). The numbers are right. Write "a quick survey at the October 15 meeting". |
| A65 | "By January 1977 the count was 182. [D]" (186–187) | timeline Jan 19, 1977 | FAITHFUL | It is the count at one meeting of 240 people (NL-V2-14, image). |
| A66 | "Local companies began to show products at meetings in the fall of 1975." (189) | timeline Sept 17; 5.5f | OVERSTATED | The dossier's row has no "local". The September 17 exhibitors were from San Diego (Micro-68), Bountiful, Utah (Sphere, in town for a trade show), Sunnyvale (M&R) and Cupertino (JOLT) (NL7, text layer). A kit sold by a Santa Clara firm had already been demonstrated on May 14 (NL4, image). "Companies were showing products at meetings by September 1975." |
| A67 | "Three new Bay Area makers demonstrated on one night in November. [D]" (190) | timeline Nov 12 | FAITHFUL | "New" is the dossier's word, not the newsletter's (NL9, text layer). |
| A68 | "The first computer store in the area was open by the end of December. [D]" (191) | timeline Dec 8; C12 | FAITHFUL | "First" is a newspaper's description of April 1976 ("co-owner of the Bay Area's first computer store", PAT76 p. 3, image). The December evidence is a listing in a table of "local sources" (NL10, my OCR). |
| A69 | "In its issue dated January 31, 1976 ... 'An Open Letter to Hobbyists' ... 'As the majority of hobbyists must be aware, most of you steal your software.' [D]" (193–196) | 5.7a; R4 | FAITHFUL | The letter itself is dated February 3, 1976 (5.7a; image). Worth one clause, since a reader will notice the order. |
| A70 | "The club's practice, as its librarian described it to a newspaper that April, was to lend tapes and listings for members to copy for themselves. [D]" (197–199) | R4 | FAITHFUL | The paper says "materials", and the sentences about lending are the reporter's, following "French stressed" (PAT76, image). |
| A71 | "One reply printed in the next issue said: 'You gave it away; none stole it from you.' [D]" (199–200) | 5.5j | FAITHFUL | "Gave" is underlined in the original (NL-V2-2, image). |
| A72 | "In April 1976 a local paper reported that two members, Steve Jobs and Steve Wozniak, would deliver 60 of a machine called the Apple Computer I on May 1. [D]" (202–204) | timeline Apr 28, 1976 | FAITHFUL | |
| A73 | "In April 1977 the first West Coast Computer Faire was held in San Francisco's Civic Auditorium, with 200 exhibits planned. [D for the plan.] A general reference gives the attendance as more than 12,000. [R]" (204–206) | timeline Apr 15–17, 1977 | FAITHFUL | |

### "What is commonly said, and what the record shows" (lines 208–256)

| # | Draft words (line) | Dossier row | Verdict | Replacement wording / note |
|---|---|---|---|---|
| A74 | "Moore wrote in June 1975 that the club ran from 'outright novices to top flight professionals'. [D]" (211–213) | S2; 5.2a | FAITHFUL | The piece is unsigned; Moore is the issue's editor (NL4, image). |
| A75 | "Members listed, in print, the employers' computers they could use for the hobby. [D]" (213) | K3; 5.2d | OVERSTATED | Follows the dossier's wording, but the entries quoted in K3 name no employer (see A48 and Dossier errors 5). "Members listed, in print, computers they had access to and did not own." (NL2, text layer.) |
| A76 | "A trade columnist who visited in 1976 found 'computer and chip-company employees' and remarked that 'the boss also belongs to Homebrew!' [D]" (214–215) | 5.2f; S1 | OVERSTATED | The dossier says "found"; the draft adds "who visited". Both are wrong: see B53. He had not yet been. "A trade columnist wrote in 1976, before his first visit, that he was told most of those who came were 'pretty fancy technically': 'Physicists, computer science students, computer and chip-company employees'." (GROSCH76, text layer.) |
| A77 | "There were also three schoolboys, a full-time activist, and a member who wrote: 'Skills: air conditioning, heavy installations, power wiring. Need: computer.' [D]" (215–217) | 5.2h | WRONG TAG | Only the quotation is [D]. The three schoolboys are one man's memoir (LASH), and "full-time activist" is later description (MARKOFF00, FELS08); 5.2h itself is tagged "DOCUMENTED / RECONSTRUCTED". Split: "[R for the schoolboys and the activist; D for the entry]". |
| A78 | "By the report given in the garage, about 1,500 Altairs had already been shipped. Six people there had working machines of their own. [D]" (219–221) | 5.3a, b | FAITHFUL | |
| A79 | "The second newsletter prints letters from similar groups already meeting in Lompoc, California, and Denver. [D]" (221–222) | 5.3c | OVERSTATED | 5.3c says a group in Lompoc and "a clearinghouse in Denver"; the draft makes both "already meeting". Neither holds on the page (B21, B22): the Lompoc letter answers the first newsletter and reports a meeting "last night", and the Denver item is a notice that begins "A few of us in Denver are forming a support group". "The second newsletter prints a letter from a group near Lompoc, California, that had just met with 18 people, and a notice from a clearinghouse being formed in Denver." (NL2, image.) As written, this paragraph cannot carry the point that others were there first; the 1,500 shipped and the six working machines can. |
| A80 | "'the first amateur computer club in the Bay Area' in August 1975, and 'the oldest major hobbyist club in the world', on French's word, by February 1977. [D]" (223–225) | 5.3d | FAITHFUL | |
| A81 | "A parts dealer was offering to 'get anything we want' on the first night, and 'quantity buying' was the first purpose listed. [D]" (227–229) | 5.5a, b | FAITHFUL | "Parts dealer" depends on "Marty" being Spergel, which is [R] (1.19). |
| A82 | "Members wrote down business plans in April 1975. [D]" (229) | 5.5d; ST3 | OVERSTATED | 5.5d says "business aims". The three entries behind ST3 are: Baer, "Hope to buy an Eclipse ... system and sell timesharing services (near cost)"; McGinnis, "Use: business, ledgers, medical records"; Pittman, "Use for program development, service business, games". One is a hope to sell at near cost; two list business among uses. "In April 1975 several members listed business among the uses they had in mind, and one hoped to 'sell timesharing services (near cost)'." (NL2, text layer.) |
| A83 | "'I'm all in favor of the splash MITS is having with the Altair.' [D]" (230–231) | 5.5e | FAITHFUL | |
| A84 | "Nothing could be sold at meetings from May 1975, but that was the laboratory's rule for outside groups: 'Selling is prohibited at SLAC.' [D]" (231–233) | R1; 5.5g | OVERSTATED | R1 dates the notice to the January 31, 1976 issue and itself records raffles and auctions at SLAC meetings before it. The newsletter goes further (B43): on December 10, 1975 a magazine "was sold for $1.00" at the meeting and "An auction was held to sell" donated boards (NL10); on November 12 raffle tickets "were sold for 25¢" (NL9). "In January 1976 the newsletter printed the laboratory's rule for outside groups: 'Selling is prohibited at SLAC.' Until then the club had sold raffle tickets and a magazine and held an auction at its meetings." |
| A85 | "Gates put it in his letter as the hobbyists' view: 'Hardware must be paid for, but software is something to share.' [D]" (233–235) | 5.5i | FAITHFUL | |
| A86 | "His statements strengthen with distance from the event." (237–238) | 5.4 "Reading (mine)" | FAITHFUL | The researcher's reading, adopted. |
| A87 | "April 1975 ... a television terminal of his own design, his version of a video game, and a chess display in progress. It mentions no computer. [D]" (240–242) | 5.4 row 1 | FAITHFUL | The entry also has "a video game called breakthrough" and a cassette reader (B16). |
| A88 | "April 1976: a newspaper says he and Jobs joined the club 'and after six months built a computer'. [D that it was printed.]" (243–244) | 5.4 row 2 | FAITHFUL | |
| A89 | "1984, in an essay: 'Without computer clubs there would probably be no Apple computers.' The essay does not mention the first meeting. [D]" (245–246) | 5.4 row 3 | WRONG TAG | A 1984 essay about 1975 is later memoir: [R], or at most "[D that he wrote it in 1984]", as line 244 does for the newspaper. I could not open the essay (B54), so neither the quotation nor the absence is verified by this check. |
| A90 | "December 1984, in an interview: he 'happened to get directed to the first meeting by accident' ... [R] This is the earliest statement found in which he says he was there." (247–250) | 5.4 row 4 | FAITHFUL | |
| A91 | "2006, in a memoir: he is reported to say he began the design after his first meeting. The memoir was not opened. [R]" (251–252) | 5.4 row 5 | FAITHFUL | |
| A92 | "The chip he built his machine around was not counted among members' machines until October 1975. [D]" (254–255) | 5.4 "Reading"; T2 | OVERSTATED | "Not counted until" implies earlier counts without it. The October 15 survey is the first count of members' machines of any kind in the dossier, and it already includes "6501/2's - 2" (NL8, image). The dossier also says when the chip went on sale "was not checked". "The first count of members' machines, in October 1975, includes two built on that chip family." |
| A93 | "The evidence read here supports a realization and then some months of work. It does not support a design made that night." (255–256) | 5.4 "Reading" | FAITHFUL | One sourced detail would firm this up: "It was first demonstrated running BASIC in late 1975" (WOZ84b, re-read; his 1984 memory, so [R]). |

### Driver sheet (lines 258–275)

Each cell is checked against the dossier and against the README definition of its row.

| # | Row | Dossier rows | Verdict | Note and replacement wording |
|---|---|---|---|---|
| A94 | Preamble: "'the music' is read as 'the work'" (260–262) | M5 | FAITHFUL | |
| A95 | **Incumbent** [D] | I1, I3, I7, I8, I9 | OVERSTATED | (i) "Members wrote of makers 'not anxious to waste time talking to individuals'": one member, in one questionnaire answer, and the word is "companys" (NL2, image). "One member wrote of ..." (ii) "MITS itself, for its prices and its charge for software": the only complaint quoted is about the software charge (French, PAT76); "its prices" has no quotation behind it, and the other evidence is Gates's own guess at a motive. (iii) Row fit: the README also asks "what led the market at the time"; I8 says "Not found". The cell should say so. Scale named: yes. |
| A96 | **Shelter** [D] | S1–S4 | OVERSTATED | (i) "no customer and no employer" is the researcher's gloss on a headline, tagged [D]; the only source words about an employer are a columnist's hypothetical (S1). Tag the gloss [R]. (ii) Row fit: the README says "Does not count: premises as such." Two of the three entries are premises (a private garage; a hall free of rent). The rent-free hall shelters nobody from a rule, critic, audience or employer; it belongs in the "public institutions as hosts" note the draft already makes at line 323, or under Slack. Scale named: yes. |
| A97 | **Slack** [D/R] | K1–K9 | OVERSTATED | (i) "those employers' computers and test gear": see A48, A75; the entries name no employer. (ii) "Schoolboys with after-school jobs": one schoolboy describes his own jobs (K9, LASH). "One schoolboy with an after-school job." (iii) Row fit: the club's $52.63 is not spare time or subsistence; it shows the club was cheap, which is fair context but not Slack as defined. Scale named: yes. |
| A98 | **Rules** [D/R] | R1–R8 | OVERSTATED | (i) "Effect shown: the club's room was one where makers could show and not sell": the newsletter records sales at meetings in November and December 1975 (B43). The effect is shown only from the January 1976 notice on, and what happened after it the dossier "did not check". Enter as "present; effect shown from January 1976 at the earliest". (ii) "donated software had to be used 'in a non-profit manner'": the sentence is about one donation, "this software" brought by Wayne (NL4, image), not a standing rule. (iii) "antitrust": R7 says "Not found ... Do not use." Drop the word. (iv) "gave him a release": his words are "I got a legal release"; what was proposed was "a little $800 machine", by "a few of us in the lab" (WOZ84b), not "his design". Scale named: yes. |
| A99 | **Tools** [D] | T1–T8 | FAITHFUL | "Processor chips an individual could buy" is true of the 8008 handed out that night and of the $20–25 chips later in 1975 (T2); for the Altair's own chip the dossier's witness says the opposite ("they made you feel like you had to be a company", H6). Row fit: good. Scale named: yes. |
| A100 | **Density** [D/R] | D1–D5 | OVERSTATED | (i) "people brought by mail": the draft's own lines 61–63 have a bulletin board and a hand-to-hand copy as well. "Brought by a post card, a notice board and word of mouth." (1.6.) (ii) "100 to 300 people" from May 1975: the first attendance figure after May is "approaching 100" in August, and October 15 has about 80 (D2). "About 80 to 300." Geographic span stated: yes. Row fit: a scheduled meeting is not "without arranging to", but the README allows "a few shared institutions". |
| A101 | **Filter** [D/R] | F1, F2, F6–F8 | MISREAD | (i) "*Room, from April 1975:* ... ('Bring your beast in for a demo!')": that sentence is from the June 7 issue (F1 cites NL4). The April wording is "Anyone want to bring and give a demonstration of her/his system?" (NL2, image). Either redate or swap the quotation. (ii) "Nothing was shown working": NL1 has a tape transport "demonstrated" and an Altair with its lights flashing (A10). "No running program is recorded, and nobody was judged." (iii) The chip-count measure rests on WOZ84a, which I could not open. Level stated: yes. |
| A102 | **Connectors** [D/R] | C1–C3, C7, C8 | WRONG TAG | The tag says "D for the acts". Two of the acts are not documented: that Bob's machine was "a review machine" from "the maker in New Mexico" is Felsenstein's later account (1.9, 1.23a: RECONSTRUCTED), and that Shustek and a colleague got the club into the laboratory is Shustek's memory, the newsletter only thanking "Lenny and Frank" for "setting up the auditorium" (C7: DOCUMENTED / RECONSTRUCTED). Also "'Marty', from hobbyists to the parts trade" needs the Spergel identification, which is [R]. Boundary stated for each: yes. |
| A103 | **Stakes** [D] | ST1–ST4, ST6 | OVERSTATED | (i) "*Some members:* a business, stated in April 1975": see A82. (ii) "One anonymous member wanted the opposite": the answer is one fragment in a run of questionnaire replies, "share ideas and stop trying to have many small business men trying to make a few dollars" (NL2, image); "the opposite" is a fair reading but it is a reading. (iii) Gates did not write that his royalties "came to" less than $2 an hour; he wrote that they make "the time spent of Altair BASIC worth less than $2 an hour" (NL-V2-1, image). Scale named: yes. |
| A104 | **Record** [D] | RC1–RC11 | FAITHFUL | Three items inside the single [D] are thinner than the tag: the hobby newspaper and the national magazine are known "via the newsletter; pages not seen" (RC7); the trade column's date is a file name (GROSCH76); "shops" is one shop. Row fit: the first half is what was captured at the time, as the README asks. |

### Luck note (lines 277–285)

| # | Draft words (line) | Dossier row | Verdict | Replacement wording / note |
|---|---|---|---|---|
| A105 | "a graduate student who worked at a federal laboratory with an auditorium, and, by his account, a machinist from the same laboratory who knew the host. Ten weeks later the club had the room. [R]" (277–280) | L2 | FAITHFUL | March 5 to May 14 is ten weeks. |
| A106 | "The host was called away within two months, and the man who took the chair had firm ideas about how to run an exchange of information. [D for the change; R for the rest.]" (280–282) | L3; 1.41; 5.8b | OVERSTATED | 5.8b warns against exactly this: French "demonstrated a system at the May 28 meeting" and was the club's librarian in 1976; "'Moved' overstates." The newsletter has "Thanks to Gordon for bringing and explaining his text editing system May 28th" (NL4, image). "The host gave up the chair within about two months, for a contract out of state by the new chairman's account ..." |
| A107 | "The maker could not deliver add-on boards, and local people began making them. [D for the backlog; R for the motive.]" (282–284) | L5 | FAITHFUL | |
| A108 | "the kit was badly shielded: a radio left on while a member tested a program gave the club its first show. [R]" (284–285) | L4 | FAITHFUL | |

### "What the sheet shows" (lines 287–301)

| # | Draft words (line) | Dossier row | Verdict | Replacement wording / note |
|---|---|---|---|---|
| A109 | "Tools, Connectors and Record are the best-documented rows ... and the organizer wrote everything down." (289–291) | sec. 4 grades | OVERSTATED | The dossier grades Record "strong for the club, weak for the night", and the draft's own lines 79 and 127 list what was not written down. "...and the organizer wrote up the meeting and the money." |
| A110 | "Density and Filter are empty on the night and strong within ten weeks." (293–295) | sec. 4 grades | OVERSTATED | The dossier grades Filter "moderate", and Density's strong evidence (100 to 300 people) dates from August on, not from week ten. "Density and Filter are empty on the night. Within ten weeks the club had a fixed room and day, and members were showing machines to each other." |
| A111 | "Slack is documented for the club ... and for members with industry jobs. It is not documented for the two founders." (297–298) | K1–K8 | FAITHFUL | |
| A112 | "Incumbent fits poorly ... priced out of." (300–301) | M2 | FAITHFUL | |

### "What has no row" (lines 303–325)

| # | Draft words (line) | Dossier row | Verdict | Replacement wording / note |
|---|---|---|---|---|
| A113 | "**Place.** ... But from May 1975 one room was the center for the region. [D]" (308–311) | 7a; D1 | WRONG TAG | That meetings were in one room from May 1975 is [D]. That it was "the center for the region" is Felsenstein in 2008 ("you had to go there", FELS08), and the dossier says "by every account", none of them from the time. Split the tag. A second chapter in San Francisco and Berkeley from April 1975 (D7) also cuts against "the" center. |
| A114 | "**The story told at the time.** ... The name was on the announcement before anyone met. [D] ... its claim to be first grew. [D] Nobody in the club paid for press or designed a look." (313–317) | 7a; 5.6a; 5.3d | FAITHFUL | "Nobody ... paid for press or designed a look" is an absence in what was opened, not a finding. |
| A115 | "**Outside money.** Absent on the night and for the club. By Wozniak's 1984 account, the first Apple boards were paid for by selling a van and a calculator, and a backer joined later. [R]" (319–321) | 7a | OVERSTATED | 7a says "In-kind help only", not "absent": a free room, copying at cost, one mailing paid by a professional society, and companies donating boards that the club raffled or auctioned for its treasury (NL9: the raffle "netted around $40"; NL10). "No cash backer on the night or for the club; help came in kind." The van and calculator are confirmed in WOZ84b. |
| A116 | "One new thing has no row: public institutions as hosts. A university laboratory, a school and a federal laboratory each lent a room." (323–325) | M3; S4 | FAITHFUL | Faithful to M3, but the draft contradicts itself: line 162 calls the same school "a private school". Neither "public" nor "private" is sourced for the school, and "lent" is an inference from the absence of rent in two treasury reports (S4). See Dossier errors 11. |

### "Not settled" (lines 327–341)

| # | Draft words (line) | Dossier row | Verdict | Replacement wording / note |
|---|---|---|---|---|
| A117 | "Who was in the garage. No list survives. The newsletter gives four first names." (329–330) | 1.16; 1.19 | FAITHFUL | Five with "Gordon" (1.19), who is named for the garage and, in NL2, for the dollar. |
| A118 | "How many came: 32, 22, 30 or a dozen." (331) | 1.13 | FAITHFUL | |
| A119 | "Whether Wozniak was there on March 5. He says so, from 1984." (332) | 1.20 | FAITHFUL | |
| A120 | "Why the meeting was called when it was, and when the review Altair arrived." (333–334) | 1.9 | FAITHFUL | |
| A121 | "Felsenstein remembers a vote at the laboratory; the name was in use before the club met there." (335–336) | 5.6d, e | MISREAD | No vote. 5.6e: "No source opened records a vote". His words are "one of which we decided to call the Homebrew Computer Club" (FELS08) and "reached a compromise, settling on the name" (FELS-MEM). "Felsenstein remembers the name being settled at the laboratory ..." |
| A122 | "What Moore lived on, and when he was born." (337) | sec. 2; K8 | FAITHFUL | |
| A123 | "What the law said in 1975 about copying a program." (338) | R4 | FAITHFUL | |
| A124 | "Whether it was raining at 7 pm." (339) | 1.11 | FAITHFUL | Still unsettled, but narrower than the draft knows: B68. |
| A125 | "Not read: the four main books, and any account by French or by Moore other than the newsletters." (340–341) | 8a, 8b | FAITHFUL | Still true after this check. |

---

## Pass B: dossier against sources

"Image" = I viewed the page image. "Text layer" = the scan's machine text, read by me.

### 1. The flyer and the first newsletter

| # | Claim (dossier row) | Source re-opened | Verdict | What the source says |
|---|---|---|---|---|
| B1 | Flyer text as transcribed in 1.4 | FLYER, image | CONFIRMED | Every word the draft quotes is on the image, including "T V Typewriter" with the space, "black-magic", "Wednesday nite, March 5th, 7 pm", "614 18th Ave., Menlo Park (near Marsh Road)". The flyer has "like-minded"; NL1's reprint has "likeminded". The image does not show the sheet's size or its back. |
| B2 | Hand additions: "Steve ——", "2/17/75", "Hope you can come. There will be other Altair builders there.", signed "Fred Moore" | FLYER, image | CONFIRMED | That the recipient was Dompier is the uploader's caption only, as the dossier says. |
| B3 | "brought 32 enthusiastic people together March 5th at Gordon's garage" (1.12) | NL1, image; DIGIBARN | CONFIRMED | Both read 32. |
| B4 | "We arrived from all over the Bay Area---Berkeley to Los Gatos." (1.15) | NL1, image; DIGIBARN | CONFIRMED | |
| B5 | "After a quick round of introductions ... poured forth in a spontaneous spirit of sharing." (1.24) | NL1, image | CONFIRMED | DIGIBARN has a typo ("round pf"); the image is clean. |
| B6 | "Six in the group already had homebrew systems up and running ... 8008 ... several had sent for the Altair 8800 kit ... a good cross section of both hardware experts and software programmers." (1.22) | NL1, image | CONFIRMED | |
| B7 | "a short dispute over HEX or Octal until someone mentioned that if you are setting the switches by hand it doesn't make any difference" (1.26) | NL1, image | CONFIRMED | |
| B8 | Club purposes: "quantity buying, cooperation on software, need to develop a cross assembler, share experience in hardware design, classes possibly, tips ..." (1.28) | NL1, image | CONFIRMED | |
| B9 | "Marty passed out M.I.'s Application Manual on the MF8008 and let it be known that he could get anything we want." (1.23d) | NL1, image | CONFIRMED | |
| B10 | "Steve gave a report on his recent visit to MITS. About 1500 Altairs have been shipped out so far. MITS expects to send out 1100 more this month. No interfaces or peripherals are available until they catch up with the mainframe back orders." (1.29) | NL1, image; DIGIBARN | CONFIRMED | 1500 and 1100 read clearly on the image and agree with DIGIBARN. |
| B11 | "Bob passed out the latest PCC and showed the Altair 8800 which had arrived that week (the red LEDs blink and flash nicely)." (1.23a) | NL1, image | CONFIRMED | |
| B12 | "Ken unboxed and demonstrated the impressive Phi-Deck tape transport." (1.23c) | NL1, image | CONFIRMED | No "cassette" in the sentence. |
| B13 | The uses of a home computer (1.30) | NL1, image | CONFIRMED | As quoted, to "neighborhood memory networks". |
| B14 | "We decided to start a newsletter and meet again in two weeks. As the meeting broke up into private conversations, Marty held up an 8008 chip, asked who could use it, and gave it away!" (1.31, 1.23e) | NL1, image | CONFIRMED | |
| B15 | Next meeting "WEDNESDAY, MARCH 19th, 7 PM at Stanford's Artificial Intellegence Laboratory, Conference room, Arastradero Road in Portola Valley" (1.36) | NL1, image | CONFIRMED | With a hand-drawn map. An announcement; nothing I opened reports the meeting itself except "$22.00 at the second" (NL2). |

### 2. Newsletter no. 2 (April 12, 1975)

| # | Claim (dossier row) | Source re-opened | Verdict | What the source says |
|---|---|---|---|---|
| B16 | Wozniak's entry (5.4 row 1) | NL2 p. 6, image | CONFIRMED | Word for word: "Steve Wozniak 20800 Homestead Road # 36K Cupertino, Ca. 95014 (tel. 255-6666) have TVT my own design 65 char/line, 28 lines, 40 chips. Have my own version of Pong, a video game called breakthrough, a NRZI reader for cassettes very simple! Working on a 17 chip TV chess display (includes 3 stored boards); a 30 chip TV display. Skills: digital design, interfacing, I/O devices, short on time, have schematics." No computer. |
| B17 | Treasury: $23.63, $22.00, $7.00, total $52.63; post card $8.00; first newsletter $10.90 and $4.00 (1.14, 1.6, K1) | NL2 p. 2, image | CONFIRMED | Also "Second meeting card cost 2.29 xerox- and $5.20 postage. Total spent $30.39. BALANCE: As of April 2, 1975, the club has $22.24." All as the dossier has them. |
| B18 | "We're growing—about 60 members so far." | NL2 p. 2, image | CONFIRMED | |
| B19 | "The assumption is we are all learners and doers." "The function of the club and the newsletter is to facilitate our access to each other and the micro-world out there." (S2, ST1) | NL2 p. 2, image | CONFIRMED | |
| B20 | "share ideas and stop trying to have many small business men trying to make a few dollars" (ST4); "prying info loose from companys not anxious to waste time talking to individuals" (I3) | NL2 p. 2, image | CONFIRMED | Both are single fragments in a run of answers to "What would you like the club to do? Goals?", separated by ellipses. Each is one member. |
| B21 | "Other groups already existed and corresponded: a Micro-8 group in Lompoc" (5.3c) | NL2 p. 3, image | WRONG | The letter is a reply to the first newsletter: "Dear Fred, Sounds like you had a fun meeting. We got a local group meeting together last night and had 18 people show. Four from Santa Barbara, one from Paso Robles and the rest from Lompoc & Santa Maria. Thanks for the copy of the Bay Area Newsletter. Lets continue to trade copies. Sincerely, Hal Singer, Micro-8". It is undated. On its face that meeting was after March 15, not before March 5. It shows a group meeting at about the same time, not an earlier one. |
| B22 | "a clearinghouse in Denver" already existing (5.3c) | NL2 p. 3, text layer and image of the heading | WRONG | A reprinted notice headed "COMPUTER NEWSLETTER", not a letter to the club: "A few of us in Denver are forming a support group of experimenters ... We are interested in providing a clearinghouse distribution service ... We expect to produce a monthly newsletter". Forming, not formed, and no meeting is mentioned. The sentence the dossier quotes from it at I3 ("support from manufacturers to the individual experimenter is practically non-existent") is there. |
| B23 | "three members cite HP 2100 machines" (D5); "Employers' machines and test gear were used for the hobby ... DOCUMENTED (members' own entries)" (K3) | NL2 pp. 5–6, text layer | WRONG | Gonzalez: "have access to 2100 HP computer with disk OS ... have access to full electronics lab". Oetzel: "have unlimited access to 2 or 3 HP 2100 systems". Hughot: "have: HP-2114-A, 8K, TTY, card read/punch, cassette, plotter". Hedges: "access to source of RDOS operating system for Nova". Two cite access to HP 2100s; the third owns or holds a different HP model. No entry names an employer or says "at work". |
| B24 | "For some: a business. From the first weeks." (ST3) | NL2 pp. 5–6, text layer | WRONG | The three quotations are accurate (the Eclipse model number reads "5200" in the text layer, unchecked on the image). The reading is too strong: one hope to sell a service "near cost", and two entries listing "business" among uses. See A82. |
| B25 | W. E. Wallis: "Skills: air conditioning, heavy installations, power wiring. Need: computer." (5.2h) | NL2 p. 6, text layer | CONFIRMED | |
| B26 | McCarthy's home-terminal club "at 875 ... probably $75" (H10) | NL2 p. 4, image | CONFIRMED | The image reads "$75 estimated per month not including terminal or communication costs". The dossier's guess was right; the draft does not use it. |
| B27 | Next meeting April 16, "Peninsula School in Auditorium room" (1.38) | NL2, text layer | CONFIRMED | |

### 3. Later newsletters

| # | Claim (dossier row) | Source re-opened | Verdict | What the source says |
|---|---|---|---|---|
| B28 | "Thanks to Steve for playing 'Fool on the Hill' with his Altair for our enjoyment April 16. (See the next issue of P.C.C. for details of how he did it.)" (1.38) | NL3, text layer | CONFIRMED | |
| B29 | "A special thanks to Gordon for chairing the meetings and getting the club off to a great start. Lee Felsenstein has agreed to take on the job for a while ... We have over 80 members." (1.41) | NL3, text layer | CONFIRMED | |
| B30 | May 14, "Stanford Linear Accelerator Center in the Orange Room ... Future meetings will be held here or in the auditorium every two weeks on Wednesday nite." (1.40) | NL3, text layer | CONFIRMED | |
| B31 | Moore, June 1975: "Why did the Big Companies miss this market? They were busy selling overpriced machines to each other (and the government and military). They don't want to sell directly to the public. I'm all in favor of the splash MITS is having with the Altair ..." (I1, 5.5e) | NL4, text layer; front page viewed as image | CONFIRMED | Unsigned; Moore is named as editor in the masthead. |
| B32 | "IT'S A HOBBY"; "Bring your beast in for a demo! Can it sing or play games? What tricks does it know?"; "We are composed of outright novices to top flight professionals and leaders in the industry." (S1, F1, 5.2a) | NL4, image | CONFIRMED | The headline is printed inside quotation marks. Issue date June 7, 1975. |
| B33 | "The club now has a responsibility to use this software in a non-profit manner, which means no private or commercial deals." (R5) | NL4, image | CONFIRMED | "This software" is one donation: "a paper tape version of a Fortran IV cross assembler for the 8008 and PL/M on mag tape, and two listings" brought by "Wayne". |
| B34 | "Thanks to Lenny and Frank for setting up the auditorium for our use." (1.40) | NL4, image | CONFIRMED | |
| B35 | August 1975: "Thirty-two people attended the first meeting, and now attendance is approaching 100. The newsletter mailing roster is near the 300 mark"; "the first amateur computer club in the Bay Area"; Moore "announced during the August 6, 1975 meeting that personal plans will take him to the Washington D.C. area" (timeline) | NL6, text layer (letter-spaced) | CONFIRMED | An announcement of plans; no departure date. |
| B36 | September 17: Sphere, JOLT, Micro-68 shown; a JOLT kit given away (timeline) | NL7, text layer | CONFIRMED | Addresses: Electronic Product Associates, San Diego; SPHERE Corp., Bountiful, Utah ("took time out from Wescon"); M&R Enterprises, Sunnyvale; Microcomputer Associates, Cupertino. |
| B37 | October 15: "38 systems are up and running ... ALTAIR 8800 - 22, other 8080's - 3, 8008's - 5, 6800's - 2, 6501/2's - 2, others - 4. About 80 people attended this meeting." (timeline, T2) | NL8, image | CONFIRMED | Introduced as "A quick survey of members attending". October 29: "About 120 attended" (my OCR). |
| B38 | November 12: Cromemco, Processor Technology, "IMS Associates"; November 26, "About 130 people" (timeline) | NL9, text layer | CONFIRMED | The firm is printed "IMS Associated Inc." Same paragraph: raffle tickets "were sold for 25¢ apeice and the raffle netted around $40". |
| B39 | December 10: "Over 200 computer hobbyists at this meeting"; Byte Shop listed (timeline) | NL10, my OCR of pp. 1–2 | CONFIRMED | Same paragraph: a magazine "was sold for $1.00; $.50 to the HCC and $.50 to the SCCS. An auction was held to sell back panel boards donated by Processor Technology Corp." |
| B40 | January 7, 1976: "At least 300 were on hand." (timeline) | NL-V2-1, text layer | CONFIRMED | |
| B41 | Gates letter: heading, date, "As the majority of hobbyists must be aware, most of you steal your software. Hardware must be paid for, but software is something to share."; "worth less than $2 an hour"; "exceeds $40,000"; "less than 10%" (R4, ST6, 5.7) | NL-V2-1 p. 2, image | CONFIRMED | Dated "February 3, 1976" in an issue dated January 31, 1976. The editor's note on p. 1 ("arrived from Bill Gates via MITS") is in the text layer. |
| B42 | SLAC rules wording (R1, S3) | NL-V2-1, text layer (letter-spaced) | CONFIRMED | As quoted, including "Selling is prohibited at SLAC" and "sale of merchandise, accepting of orders, taking payments, or making deliveries". The notice says the club has met there "For the past ten months or so" and has grown "from about thirty members to over three hundred". |
| B43 | R1 effect: "The club's home from May 1975 was a room where nothing could be sold." | NL9, NL10, NL-V2-1 | WRONG | See B38, B39: tickets, a magazine and auctioned boards were sold at SLAC meetings in November and December 1975. The notice of January 31, 1976 reads as a rule being restated after the director "has reviewed the club meetings". A participant's later account says the rule was enforced and trade "moved into the parking lot" of a shopping center (SHUSTEK13), with no date. |
| B44 | Hayes: "You gave it away; none stole it from you."; "$2/hr is what they're worth on the free market" (5.5j) | NL-V2-2, image | CONFIRMED | Dated "20 February 1976", Port Orchard, Wash. |
| B45 | Milestones: 32 at the first meeting; 38 running on October 15, 1975; 101 on June 9, 1976; 182 on January 19, 1977; "According to Gordon French, the Homebrew Computer Club is the oldest major hobbyist club in the world." (timeline, 5.3d) | NL-V2-14, image | CONFIRMED | |
| B46 | Faire: "To Be Held in the San Francisco Civic Auditorium"; "200 Commercial & Homebrew Exhibits" (timeline) | Faire insert, text layer (garbled) | CONFIRMED | The registration form mentions "April 16 & 17". |

### 4. Palo Alto Times, April 28, 1976

| # | Claim (dossier row) | Source re-opened | Verdict | What the source says |
|---|---|---|---|---|
| B47 | "At the first meeting 22 people showed up" (1.13) | PAT76 p. 1, image | CONFIRMED | Reads 22. Follows a sentence attributed to French. |
| B48 | "They joined the Homebrew Computer Club at SLAC and after six months built a computer based on the 6502 Mos Technology microprocessor" (5.4) | PAT76 p. 2, image | CONFIRMED | |
| B49 | "On May 1, Steven Jobs, 21, and Stephen Wozniak, 26, will deliver 60 models of Apple Computer I to computer shops in Mountain View and Orange, Calif." | PAT76 p. 2, image | CONFIRMED | |
| B50 | "Yet French stressed the U.S. copyright laws allow people to copy materials for their own use. Homebrew members may check out materials from the club library to duplicate. The club itself does not duplicate materials." (R4) | PAT76 p. 1, image | CONFIRMED | |
| B51 | "about 300 people gather"; "may be the oldest computer club in the U.S., its founders said"; Baer's "a lot of guys from computer companies"; "Wozniak designs calculators at Hewlett/Packard in Cupertino" | PAT76 pp. 1–2, image | CONFIRMED | |
| B52 | "Paul Terrell, co-owner of the Bay Area's first computer store" (C12; dossier read as OCR only) | PAT76 p. 3, image | CONFIRMED | Under the heading "Hobbyists spur boom". "The Byte Shop, at 1063 West El Camino Real in Mountain View". |

### 5. Grosch, Wozniak 1984, and the memory sources

| # | Claim (dossier row) | Source re-opened | Verdict | What the source says |
|---|---|---|---|---|
| B53 | "By 1976 an outside columnist found 'computer and chip-company employees'" (5.2f, K2) | GROSCH76, text layer | WRONG | He had not been. "I expect to attend my first Homebrew meeting, at the Stanford Linear Accelerator Center, before this column appears — found out about it at COMPCON in San Francisco ... most of the attendees, I'm told, are pretty fancy technically. Physicists, computer science students, computer and chip-company employees, all come together ..." Hearsay, in print. "(the boss also belongs to Homebrew!)" is there, inside a sentence that begins "imagine the fun things our trade would do at work". No masthead or date on the scan. |
| B54 | WOZ84a: every quotation (5.4 row 3; F2; ST5; ST7; H6; S6) | WOZ84a | COULD NOT OPEN | See the note at the top. "The essay does not mention the first meeting" is therefore unverified by me. |
| B55 | WOZ84b: "Around that time the Homebrew Computer Club got started and I happened to get directed to the first meeting by accident ... All of a sudden, I started realizing microcomputers are the same as minicomputers, and I understood them." (5.4 row 4) | WOZ84b, the apple2history reprint | CONFIRMED | He does not say who directed him, and does not mention a garage, the date, or anyone else present. The sentence follows one about designing Breakout for Atari. |
| B56 | WOZ84b: "I sat down and wrote the BASIC first ... a 6501 over the counter for $20, and a 6502 was $25"; "So he turned it down and I got a legal release"; "Steve sold his van and I sold my HP calculator"; Markkula "decided to join us as a third partner" (5.4, T2, R3, 7a) | WOZ84b reprint | CONFIRMED | Also there, and not in the dossier: "It was first demonstrated running BASIC in late 1975". The "$50,000 order" the dossier credits to WOZ84a (F7) is in WOZ84b as "They ordered something like 100 units at $500 each ... a $50.000 order". |
| B57 | FELS08: "30 people made it into that garage on a rainy night"; "I drove him down in my pickup truck, at least the one I was borrowing"; the review copy; Baltimore; "23 companies that we could identify" (1.11, 1.18, 1.9, 1.41, 5.5k) | FELS08, text | CONFIRMED | Dossier row C4 ("Bob Marsh: Brought Felsenstein from Berkeley to the Peninsula") turns the truck sentence round; see Dossier errors 3. |
| B58 | FELS-MEM: "turned on but doing nothing"; "a hundred or so half-page flyers"; "double-wide garage"; "a six-month contract"; the weather radio (1.3, 1.7, 1.23a, 1.41, L4) | FELS-MEM (FoundSF page) | CONFIRMED | Also there: the review Altair "hit town" "In February of 1975". |
| B59 | LASH: the notice on the bulletin board; "the three youngest ones there, and rather shy and quiet"; French's 8008 system in the house (1.6, 1.22, 1.23f) | LASH | CONFIRMED | |
| B60 | SHUSTEK02: "There were probably a dozen people in the room at the time"; the machinist; "I was at the first meeting in the garage"; SHUSTEK13 and SHUSTEK-DB: "one of 32 people"; Rothacker (1.13, 1.17, L2) | all three | CONFIRMED | SHUSTEK02 names the machinist as John Grant, friend of the physicist Dave Gustavson and of French. |
| B61 | MARKOFF00: "a weapons designer who helped build missile guidance systems"; "He was 57" (sec. 2) | nettime repost | CONFIRMED | "Build", which the draft turned into "design" (A19). |
| B62 | DOMPIER05: his article ran in *People's Computer Company*, May 1975 (1.42) | DigiBarn page | CONFIRMED | His 2005 note; the article scans were not read. |

### 6. Popular Electronics, January 1975

| # | Claim (dossier row) | Source re-opened | Verdict | What the source says |
|---|---|---|---|---|
| B63 | Kit $397, assembled $498, partial kit $298 (H1) | PE7501, text layer | CONFIRMED | "complete kit No. 8800K ... $397; Completely assembled and tested Model 8800A computer (includes 90-day warranty), $498. Prices do not include postage or delivery charge." |
| B64 | "it's in a color TV-receiver's price class" (H2) | PE7501, text layer | CONFIRMED | In full: "And it doesn't cost several thousand dollars. In fact, it's in a color TV-receiver's price class—under $400 for a complete kit." |
| B65 | "The basic computer has 256 words of memory"; "The program can be entered via switches located on the front panel, providing a LED readout in binary format" (H3) | PE7501, text layer | CONFIRMED | The next sentence: "The very-low-cost terminal presented in POPULAR ELECTRONICS last month can also be used." |
| B66 | Cover line "PROJECT BREAKTHROUGH! World's First Minicomputer Kit to Rival Commercial Models ... SAVE OVER $1000"; "After turning down three computer project proposals"; published in New York (timeline, F6, L1) | PE7501, text layer | CONFIRMED | Masthead: One Park Avenue, New York. |

### 7. The rain gauges

| # | Claim (dossier row) | Source re-opened | Verdict | What the source says |
|---|---|---|---|---|
| B67 | March 5, 1975: airport 0.26, Redwood City 0.24, Palo Alto 0.08; March 4: 0.02, 0.00, 0.01; March 6: 0.10, 0.11, 0.39 (1.10) | NOAA data service, re-pulled | CONFIRMED | Every figure as the dossier has it. |
| B68 | "station observation times were not checked"; the draft's "two closest gauges" (1.11, 8d; draft line 72) | NOAA data service with attributes and station locations; NCEI's GHCN-Daily documentation | WRONG | The service returns each reading's hour of observation, which the documentation defines as "the (2 digit hour, 2 digit minute) 24 hour clock time of the observation given as the local time at the station". For March 5, 1975: airport 2400, Redwood City 1700, Palo Alto 0800. So the Redwood City 0.24 is rain that fell in the 24 hours to 5 pm on March 5, **before** the meeting; its figure covering the meeting hours is the March 6 one, 0.11. The Palo Alto "March 5" figure (0.08) is mostly March 4; its March 6 figure, 0.39, covers 8 am March 5 to 8 am March 6 and so includes the evening. The airport's 0.26 is the calendar day. From the stations' published coordinates and my approximate position for the garage (not checked on a map), the gauges are about 2 miles (Redwood City), 4 miles (Palo Alto) and 14 miles (airport) away. Supportable wording: "It rained on the Peninsula that day and the next: a quarter of an inch at Redwood City in the 24 hours to 5 pm on March 5, and more at all three gauges in the day that followed. None of the gauges gives the hour." Whether rain was falling at 7 pm is still not shown. |

### 8. The four books

| # | Source | Verdict | Note |
|---|---|---|---|
| B69 | Levy, *Hackers* | COULD NOT OPEN | A search listed a full-text PDF on a university server; the connection was refused. The publisher's reader returned HTTP 403. Project Gutenberg carries chapters 1 and 2 only, which do not reach 1975 (the search result's own description). |
| B70 | Freiberger and Swaine, *Fire in the Valley* | COULD NOT OPEN | Book-search quota refused; no open text found. |
| B71 | Markoff, *What the Dormouse Said* | COULD NOT OPEN | Same. |
| B72 | Wozniak, *iWoz* | COULD NOT OPEN | Same. The sentence "After my first meeting, I started designing the computer that would later be known as the Apple I" still reaches this project only through a search summary of Wikipedia. |

Nothing new from the books, then, to confirm or contradict the draft.

### 9. Distances (not a source check; my arithmetic, labeled)

| # | Claim | Verdict | Note |
|---|---|---|---|
| B73 | Berkeley about 28 miles and Los Gatos about 21 miles from the garage; outliers "about 100 miles apart end to end (Cotati to Soquel)" (1.15, D3) | CONFIRMED | Recomputed great-circle from approximate town-center coordinates and an approximate position for 18th Avenue near Marsh Road: Berkeley 28, Los Gatos 21, Cotati to Soquel 101. **My coordinates are from memory and unsourced; this is agreement between two estimates, not a measurement.** Cupertino comes out at 14 miles, so "within about 15 miles" is sensitive to where one measures to. |

---

## Errors found in the dossier itself

1. **5.3c: "Other groups already existed and corresponded".** The Lompoc letter replies to the
   first newsletter and reports a meeting "last night"; the Denver item is a notice that a
   group is "forming". Neither shows a group that met before March 5 (B21, B22).
2. **5.2f and K2: Grosch "found" the members to be industry employees.** He wrote before his
   first visit and says "I'm told" (B53).
3. **C4: "Bob Marsh: Brought Felsenstein from Berkeley to the Peninsula."** Felsenstein drove
   Marsh (1.18's own quotation; B57). Marsh told him of the meeting. The draft's reversed
   truck sentence follows C4.
4. **R1: effect "Shown" from May 1975.** The row itself notes raffles and auctions; the
   newsletter also has a magazine "sold for $1.00" at a meeting (B39, B43). The rule is
   documented from January 31, 1976.
5. **K3 and 5.2d: "Employers' machines ... DOCUMENTED (members' own entries)".** The entries say
   "access to" and name no employer. **D5: "three members cite HP 2100 machines"**: two do; the
   third lists an HP-2114-A under "have" (B23).
6. **ST3 and 5.5d: "a business" / "business aims".** One hope to sell a service "near cost" and
   two entries listing business among uses (B24).
7. **1.11 and 8d: observation times "not checked", with the guess that the two volunteer gauges
   "may be shifted".** They are published with the data: 5 pm and 8 am. The Redwood City figure
   the dossier leans on is rain before the meeting (B68).
8. **1.16: "30-odd member entries".** I count 29 in the text layer: 11 and 7 on page 5, 6 and 5
   on page 6.
9. **5.6b: "computer Users Group"** among the suggested names. The image reads "µComputer Users
   Group".
10. **5.4 "Reading" and T2: "NL8 ... is the first newsletter to count '6501/2's'".** It is the
    first count of any kind, and it shows two such systems already running on October 15, 1975.
11. **M3 and 5.1a: the hosts.** M3 calls a university lab, a school and a federal lab "public
    institutions"; 5.1a calls the same school "a private school". Neither word is sourced for
    the school, and no source is given for the university's status either. The S3 row's
    "federal physics laboratory" also carries no citation, though FELS-MEM ("a Federal nuclear
    laboratory") and SHUSTEK13 ("government-funded") would serve.
12. **H3: tagged DOCUMENTED for "No keyboard, no screen, no way to save a program".** None of the
    quoted words says so; the magazine article says a terminal "can also be used" (B65). The
    absences are inference from the description.
13. **1.23c: "A Phi-Deck cassette tape transport".** NL1 has no "cassette".
14. **R5: "The club's own rule on donated software".** One donation, "this software" (B33).
15. **RC1: "one page of typed prose".** One page, yes. The image shows proportional type with
    bold display heads; "typed" is not confirmed (my reading of the image).
16. **F7: the "$50,000 order" is credited to WOZ84a.** It is in WOZ84b (B56). Whether it is also
    in WOZ84a I could not check.
17. **Timeline, November 12, 1975: "IMS Associates".** Printed "IMS Associated Inc." (B38).
18. **1.9 is harder on the dates than its own sources.** It sets the February 17 flyer against
    "arrived that week" but files FELS-MEM's "In February of 1975" as part of the contradiction.
    Read plainly, NL1's sentence may be about Bob's own Altair, and the review unit may have
    come in February; the row does not consider that the two machines might differ.
    (**Unsourced suggestion**: nothing I opened says they were different machines.)
19. **Section 0: "Quotations from NL1 were also checked against a second, independent
    transcription."** True, and they hold. But DIGIBARN has its own slips ("round pf", "re-start
    location", "on time-sharing service"), so it is a check on numbers and names, not on
    wording. The image is the authority and it agrees with the dossier's text.

Checked and found right where I expected trouble: every figure in the treasury report, the
32, 1500 and 1100, the 38 and 22, the 182, PAT76's 22 and 60, the Wozniak entry, the Gates
and Hayes quotations, the SLAC wording, the magazine prices, the NOAA figures, and the
dossier's guess of $75 for a garbled "875".

---

## Counts per verdict

**Pass A (125):** FAITHFUL 84 · OVERSTATED 30 · WRONG TAG 4 · MISREAD 5 · NOT IN DOSSIER 2

**Pass B (73):** CONFIRMED 61 · WRONG 7 · COULD NOT OPEN 5

## The ten corrections that matter most, in order

1. **The truck is backwards (A50).** Felsenstein drove Marsh in a truck Felsenstein was
   borrowing; the draft has a friend driving Felsenstein. (FELS08.)
2. **"Nothing could be sold at meetings from May 1975" is contradicted by the newsletter
   (A84, A98, B43).** A magazine, raffle tickets and auctioned boards were sold at SLAC
   meetings in November and December 1975. The rule is in print from January 31, 1976. The
   Rules cell's "Effect shown" has to be cut back to match. (NL9, NL10, NL-V2-1.)
3. **Lompoc and Denver were not "already meeting" (A79, B21, B22).** The Lompoc letter
   answers the first newsletter and reports a meeting "last night"; Denver was "forming".
   The paragraph against "it started that night" must rest on the 1,500 shipped and the six
   working machines instead. (NL2, image.)
4. **The trade columnist had not visited (A76, B53).** He wrote before his first meeting and
   reports what "I'm told". (GROSCH76.)
5. **"Many of those who came held jobs in the industry", "access ... at work", "the
   employers' computers" (A47, A48, A75, A97).** The April list is not an attendance list,
   two entries (not three) cite access to HP 2100s, and none names an employer. (NL2; NL4
   and PAT76 for what can be said instead.)
6. **The rain sentence (A21, B68).** "The two closest gauges" is wrong on which gauges, and
   the nearest gauge's quarter inch was read at 5 pm, before the meeting. (NOAA.)
7. **The 6502 sentence (A92).** "Not counted ... until October 1975" hides that October's
   was the first count of any kind and that it already has two such machines. (NL8, image.)
8. **"Members wrote down business plans" and the Stakes cell (A82, A103, B24).** One member
   hoped to sell a service "near cost"; two listed business among uses. (NL2.)
9. **The Filter cell and the "nothing was shown" line (A10, A101, A110).** The "beast"
   quotation is June, not April; a tape transport was "demonstrated" and an Altair's lights
   were flashing on the night; and the dossier grades Filter moderate, not strong. (NL1,
   NL2, NL4.)
10. **Dropped hedges and tags, as a group (A19, A56, A62, A77, A89, A106, A113, A121).**
    "Helped build", not "design", missile guidance; the list printed about thirty members,
    not each of "about 60"; Moore announced he was leaving, he is not recorded as leaving;
    the three schoolboys and the activist are [R]; the 1984 essay is [R] and was not opened
    by this check; French was at the May 28 meeting, so "called away within two months"
    overstates; "the center for the region" is [R]; Felsenstein remembers no "vote".
