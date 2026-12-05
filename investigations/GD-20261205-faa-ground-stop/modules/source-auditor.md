# Source Auditor: GD-20261205-faa-ground-stop

Written 2026-12-05 (Wave 3). Read in full: case.md, changelog.md, sources.md and all five earlier modules (claim-auditor, money-mapper, timeline-analyst, harm-accountability-analyst, pattern-analyst). countercase-analyst ran at the same time; I skimmed it but did not audit it. In money-mapper.md, S100-S106 are read as S160-S166.

**Method.** Each source was re-opened by me on 2026-12-05.
- **curl:** commerce.senate.gov, transportation.house.gov, oig.dot.gov and api.usaspending.gov. PDFs were parsed with pdftotext.
- **Nimble Extract:** faa.gov, transportation.gov, x.com (vx8 driver), l3harris.com, rollcall.com, fly.faa.gov, and Wayback captures and the CDX/availability APIs.
- **Nimble Search excerpts** for news pages. These are labelled "excerpt" below.
- **Blocked or failed:** web.archive.org, faa.gov and transportation.gov are blocked for curl, so I used Nimble for them. politico.com timed out twice in Nimble and is blocked for WebFetch. democrats-transportation.house.gov is blocked.

**Ledger edits.** I changed only the Archive link and Notes cells (44 rows). A script diff confirmed that no other cell changed. I appended S243-S253. I did **not** edit the Origin ID or Independent? cells, because the coordinator limited me to Archive link and Notes. Origin corrections are listed in §2c and in the Notes cells.

**Verdict scale.** The coordinator's scale is supported / partially supported / unsupported / unverifiable. The contract's action scale is keep / downgrade / remove. The table gives both.

## 1. Question investigated
For the conclusions most likely to reach the report (coordinator items 1-10), I checked four things:
- Does each cited source exist?
- Does it support the **exact** statement?
- Are the date and context right?
- How many **independent origins** stand behind it?

## 2. Findings

### 2a. Verdict table
"Primary?" means the auditor read a primary source. "Independent origins" counts distinct origins after collapsing copies, syndications and restatements.

| # | Conclusion (module) | Source IDs | Exists | Supports exact claim | Date/context OK | Primary? | Independent origins | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1.1 | Ground stop ordered **3:54 p.m. ET** 13 Nov (timeline, pattern) | S60, S49, S250 | yes | yes. ADVZY 111 is signed "26/11/13 20:54" (UTC), event time 2053Z | yes | yes (S60 now fetched) | 2 (FAA advisory; ABC) | **Supported. Keep.** Upgrade S60 from "agent-reported" to verified |
| 1.2 | Stop lifted / traffic resumed **8:15 p.m. ET** (all modules) | S140, S84 | yes | yes ("At 8:15 tonight, Eastern Time, we've opened up the airspace"; "air traffic resumed as of 8:15 p.m.") | yes | yes | 2 (DOT transcript; FAA Q&A) | **Supported. Keep** |
| 1.3 | "Ground stop issued ~3:30 p.m." (S100 Supports cell; harm-accountability §0) | S100/S84 | yes | **no.** FAA: "at approximately 3:30 p.m. ET, the FAA experienced a technical problem that resulted in issuing a nationwide ground stop". 3:30 is the onset | n/a | yes | 1 | **Unsupported as worded. Downgrade:** "problem began about 3:30; stop issued 3:54" |
| 1.4 | Duration "about 4h45m" presented as the stop's length (harm §2a; claim-auditor C3/C13 "4-hour rounds down ~4h45m") | S84, S60 | yes | partly. 3:30-8:15 is the disruption window. The **stop was in effect about 4h21m** (3:54-8:15) | yes | yes | 2 | **Partially supported. Downgrade** to pattern-analyst's wording. DOT's "4-hour" (S78) rounds 4h21m and does not understate 4h45m. The ~4h45m attribution to CRS (S122) is unverified |
| 1.5 | "Approximately 12,462" cancellations (FAA) (harm, timeline, claim-auditor) | S100/S84 | yes | yes, as an **FAA statement**: "On Friday, Nov. 13 ... operators canceled approximately 12,462 flights, including 9,082 ... While not all cancellations were directly caused by the nationwide ground stop" | partly. Single day vs cumulative is ambiguous. FlightAware had 3,719 at 7 p.m. (S49) | yes | 1 (FAA only; no independent count seen) | **Partially supported. Keep as attributed** ("FAA said ..., not all directly caused"). Do not present it as an established single-day count |
| 2.1 | @SecDuffy post 1: exact text; **4:16:46 p.m. ET** (claim-auditor, timeline) | S141 (=S45) | yes | yes. Exact text re-captured. Embedded ms timestamp 1794604606000 = 21:16:46Z, which matches the post-ID decode | yes | yes | 1 (S51/S52 quote it) | **Supported. Keep** |
| 2.2 | @SecDuffy post 3: exact text; **9:25:48 p.m. ET**; no dollar figure; "PASS THE MODERN SKIES ACT NOW" (claim-auditor, timeline, pattern) | S142 (=S47) | yes | yes. Full text re-captured. Timestamp 1794623148000 = 02:25:48Z 14 Nov. Only figure: $12.5B | yes | yes | 1 | **Supported. Keep** |
| 2.3 | The Modern Skies Act is "the **$30.1B** bill" (timeline, pattern P2) | S133, S56, S79 | yes | partly. Roll Call (S79) says the $30.1B letter "echoes" Sen. Schmitt's September bill ($10.1B ATC). S133 (secondary) gives S.5572 = $30.1B. govinfo not checked | yes | no | 2 secondary | **Partially supported. Downgrade** to "reported as the $30.1B bill (S79, S133)" until govinfo is checked |
| 3.1 | 4:16 p.m. cause: "communication issue" | S141 | yes | yes | yes | yes | 1 | **Supported. Keep** |
| 3.2 | ~8:30 p.m. briefing: "It's the old hardware that went down"; "This is all the old legacy equipment" | S140 (=S41, S207) | yes | yes (DOT's own excerpt) | yes. ABC (S250) puts the briefing "shortly after" the 8:15 lift | yes (excerpt; video not seen) | 1 | **Supported. Keep** (note: DOT-selected excerpt) |
| 3.3 | 9:25 p.m.: "DECADES-OLD, analog equipment" | S142 | yes | yes | yes | yes | 1 | **Supported. Keep** |
| 3.4 | "Legacy" framing: 15 Nov Q&A "legacy TDM system"; 17 Nov "outdated, legacy equipment" | S84, S78 | yes | yes | yes | yes | 2 (FAA; DOT/OMB letter) | **Supported. Keep** |
| 3.5 | L3Harris **first named by an official on 14 Nov** | S110 | yes | yes ("That contractor that does the work for us is L3Harris"; "user error or install error from L3Harris or ... a faulty router?") | yes (dated Sat 14 Nov) | yes | 1 | **Supported. Keep**, with this caveat: Reuters (S57, unfetched) tied L3Harris to the network on 13 Nov via unnamed airline officials |
| 3.6 | @FAANews first label "temporary telecommunications outage" 5:02 p.m. (timeline) | S53 | not opened | not checked (secondary paraphrase) | timestamp decodes correctly | no | 0 verified | **Unverifiable. Downgrade** (label it a paraphrase via secondary sources) |
| 4.1 | FAA Q&A edited after first capture: "Juniper" and "we have paused installing them" added; page date unchanged; no revision note (timeline, pattern P5) | S40, S84, S253 | yes | yes. First capture: "originating routers ... approximately 60 similar routers". Live: "originating Juniper routers ... more than 60 other Juniper routers, and we have paused installing them". Both dated "Sunday, November 15, 2026" | yes | yes | 1 (FAA page, two versions) | **Supported. Keep** |
| 4.2 | "Four distinct content versions" / "revised at least three times within about seven hours" (timeline obs. 5; pattern P5 limits) | S40 + CDX | CDX exists | **no.** The page embeds a per-request random token, so every capture has a new digest (52 captures, ~45 digests). The 15 Nov 20:02Z capture has a different digest but **identical text** to 17:33Z | n/a | yes | n/a | **Unsupported. Remove.** When the Juniper wording appeared is not yet bisected (after 15 Nov 20:02Z) |
| 5.1 | Bedford said "**bad installation**" at the 1 Dec House hearing (C1; all modules) | S117, S102, S243, S244, S245, S50, S61 | yes | yes in substance. Direct quotes: "This was a bad installation and a bad configuration that led to an unexpected outcome" (CNN, S244); "bad device, bad installation or bad configuration ... two of those three things are the root cause" (The Hill, S243). In ABC (S117) the phrase is reporter framing in quotation marks | yes (HEARING phase, 1 Dec) | no (video S146 not viewed) | 4+ independent transcriptions (ABC, CNN, The Hill, NBC) plus Moran's characterisation (S102). All share **one event origin** | **Supported (secondary). Keep.** Upgrades claim-auditor's "exact wording unconfirmed". Quote the CNN or The Hill sentence, not the ABC fragment |
| 5.2 | Bedford "forced it through" / faulty fiber line (timeline, claim-auditor) | S117, S245, S243, S244 | yes | yes (identical long quote in ABC, NBC, The Hill and CNN) | yes | no | 4 transcriptions, 1 event | **Supported. Keep** |
| 5.3 | Bedford **written** testimony: no contractor, no root cause, no "bad installation"; "decades-old"; "abundance of caution"; $50.1B (all modules) | S145 (=S112, S242) | yes | yes. **Now read in full** (4 pp.) | yes (PDF created 30 Nov 10:40 p.m. ET) | yes | 1 | **Supported. Keep.** claim-auditor's "contents NOT reviewed" is now resolved |
| 6.1 | Duffy **written** testimony names no L3Harris, contractor, router or oversight; "instability at select facilities"; "$50 billion" (timeline, pattern P2) | S68 (=S241) | yes | yes (grep count 0 for l3/harris/contractor/vendor/router/juniper/oversight) | yes | yes | 1 | **Supported. Keep** |
| 6.2 | Duffy's written text "was drafted the week of 16-20 Nov" (timeline; pattern P2) | S68, S241 | yes | partly. "last Friday" is present, but the PDF was created 1 Dec 8:36 p.m. ET. Neither fixes the drafting date | yes | yes | 1 | **Partially supported. Downgrade** to "contains 'last Friday' wording; drafting date unknown" |
| 6.3 | Duffy oral contractor blame: "This was our vendor's error"; "configuration issue ... loop of data" (claim-auditor C4; pattern) | S147, S128, S149, S248 | yes | yes (NYT via Quartz/StarAdvertiser; NY Post; ABC; Reuters "There was a configuration issue") | yes | no | 3+ (AP, NYT, Reuters, NY Post) | **Supported (secondary). Keep.** The blame is DOT's **allegation**, not a finding |
| 6.4 | Duffy oversight admission: "not to the level that we should have"; "There should have been far better oversight" (C5) | S4 (=S246), S132, S247, S240 | yes | yes (verbatim in the NPR transcript, The Hill, Mediaite, ABC) | yes | no | 4 transcriptions, 1 event | **Supported. Keep** |
| 6.5 | "We have to do a better job at the FAA of giving more stringent oversight to our contractors" (C5) | S147, S128 | yes | yes. Now in **both** AP and Reuters (two wires) | yes | no | 2 | **Supported. Keep.** Upgrade from claim-auditor's "medium" |
| 6.6 | "we need more oversight"; "I'm an open book"; "I think it was the 25th" (harm, pattern P3) | S103 | yes | yes (minority-published Q&A) | yes | partly (committee minority's transcript) | 1 | **Supported. Keep** (attribute to the minority-published transcript) |
| 7.1 | **$30.1B** letter sent **Thu 12 Nov** (timeline, money) | S79, S104/S44, S67, S80 | yes | mostly. Roll Call says "Thursday letter"; the Senate Democrats say "sent on Thursday, November 12". Reuters says the White House "on Friday urged"; CNN (S80) says "this morning" | minor conflict | yes (S104) | 2 independent for Thursday | **Supported, with a date caveat. Keep** |
| 7.2 | $30.1B public by **5:03 a.m. ET 13 Nov** (Reuters 10:03Z) | S67 | yes | yes ("2026-11-13 10:03 UTC") | yes | no | 1 (copies at investing.com, avweb and aviationshop share the origin) | **Supported. Keep** |
| 7.3 | **$50B** stated orally "same evening", after the lift (money; changelog) | S79, S82, S250, S81 | yes | yes. Roll Call body: "This is an emergency ... I want $50 billion" at the "Friday night White House briefing". Politico body: "a plea that came Friday night after an hourslong ... halt". ABC: briefing "shortly after" the 8:15 lift | yes | no (video not time-coded) | 3 (Roll Call, Politico, ABC) | **Supported. Keep** |
| 7.4 | Politico stamps (4:34 / 6:37 p.m.) put the $50B figure **during** the stop (timeline contrary evidence; pattern P2 "observation") | S82 | exists (excerpt) | **not re-verified.** Nimble timed out twice; WebFetch blocked. The same stamp-vs-content mismatch occurs in Roll Call: "Posted ... 7:54pm", modified 9:59 p.m., yet the body reports the post-8:15 briefing. Article stamps do not show when the quoted words were spoken | n/a | no | 0 verified | **Unverifiable. Remove** the "during the stop" inference. Stamps are not timing evidence |
| 7.5 | C7 "minutes after" the stop ended | S79, S250, S140 | partly | not established. If said at the post-lift briefing (S250, S79), "minutes after" is plausible. DOT's excerpt (S140) omits the figure. Video not time-coded | n/a | no | n/a | **Unverifiable.** Keep as UNRESOLVED; do not write "not supported" or "contradicted" |
| 7.6 | **$50.1B** formal letter, 17 Nov (all) | S78 | yes | yes ("Tuesday, November 17, 2026"; "$50.1 billion") | yes | yes | 1 (S111, S201, S200 restate it) | **Supported. Keep** |
| 7.7 | The **$10.1B ATC modernization line is unchanged** from $30.1B to $50.1B (pattern P4) | S67, S78, S200 | yes | yes at headline level: $10.1B in both, and $7.2B (automation) plus $2B (cloud) in both. The $600M/$300M sub-items appear only in the 17 Nov breakdown (S200, CNN excerpt), and S67 leaves $0.9B unitemised | yes | partly (S78 headline only) | 2 (Reuters; DOT/CNN) | **Supported (headline); partially (composition). Keep** as "headline amount and main sub-items unchanged" |
| 7.8 | The $20B increase went to towers (+$8B), new ARTCCs (+$10B) and airports (+$2B) (pattern P4) | S67, S78, S200 | yes | yes by arithmetic on the reported lines | yes | partly | 2 | **Supported. Keep** (facility lines may include telecom; the sources do not say) |
| 7.9 | Roll Call: the $50B ask is "**$19.1 billion higher**" than $30.1B (money F4) | S79 | yes | the source says it, but **50 - 30.1 = 19.9**. The Senate Democrats say "$20 billion more" (S104) | n/a | no | 1 | **Unsupported (arithmetic error in source). Remove** "$19.1B". Use "about $20B" |
| 8.1 | 2 Dec referral to Deputy IG **Mitch Behm**: investigate whether L3Harris "violated contractual obligations, misrepresented material facts, or submitted false claims", plus an audit of FAA oversight (C6) | S107/S87, S106, S50/S148, S249, S248 | yes (memo archived on Wayback 3 Dec) | yes. DOT release (primary, re-fetched) gives the three issue areas and "audit of FAA oversight". The memo wording is identical in The Hill, FlightGlobal, NY Post, AFP and CRN | yes | release yes; **memo PDF not read** (Nimble returned corrupted binary; curl blocked) | **1** (DOT). Five outlets restate one memo | **Supported. Keep.** Label as a request and DOT allegations, not findings |
| 8.2 | Memo says network anomalies began "~1 hour before the ground stop" (harm §0; S106 Supports cell) | S106 | memo not read | **not found** in any of the five outlets quoting the memo | n/a | no | 0 | **Unverifiable. Remove** until the memo text is read |
| 8.3 | DOT OIG has not publicly opened the referral as of 5 Dec (timeline, harm) | S69, S251 | yes | yes. Homepage lists audits through 12.01.26; the Active Audits page (33 items) has no L3Harris, FTI or ground-stop entry | yes | yes | 1 | **Supported (absence only). Keep.** S69's "through 20 Nov" is outdated |
| 9.1 | L3Harris 30 Nov: "incompatibility between two different types of network routers ... compounded after a recent copper-to-fiber upgrade"; software fix requested; no admission of installation error (C11) | S116 (=S85) | yes | yes. Page created 30 Nov. The statement does not mention installation | yes | yes | 1 | **Supported. Keep** |
| 9.2 | "L3Harris **refused** to turn over logs" (harm; money F5; S128 headline) | S128, S230, S229, S248, S4 | yes | **only as Duffy's allegation**: "has not been that forthcoming"; "I can't get the logs because they own it"; "they won't give them to us". L3Harris: FAA had "full access to all logs, which they reviewed at our headquarters beginning on Nov. 14". "Refuses" is Reuters' headline paraphrase | yes | no | Duffy claim: 1 event (many transcriptions). L3Harris rebuttal: 1 company origin | **Partially supported. Downgrade** to "Duffy said L3Harris had not provided the logs; L3Harris says the FAA reviewed them at its HQ from 14 Nov". The dispute may turn on providing copies vs reviewing on site |
| 9.3 | L3Harris 14 Nov statement (>70% copper-to-fiber done) (timeline) | S86 | not re-opened | not checked | — | no | — | **Unverifiable. Downgrade** (agent-reported) |
| 10.1 | L3Harris (Harris Corp.) holds legacy **FTI** IDV DTFA01-02-D-03006; 13 orders, **$7.70B** obligated; order 693KA821F00222 **$2.37B**, last modified **2026-11-19**; IDV end 2032-09-30 (money F1) | S71 | yes | yes (re-queried) | yes | yes | 1 | **Supported. Keep** |
| 10.2 | **FENS** went to **Verizon** in 2023 (693KA8-23-D-00010, signed 2023-03-28; $202.1M obligated) (money F2; changelog) | S72, S252, S70, S99 | yes | yes. Verizon child orders are labelled "FAA ENTERPRISE NETWORK SERVICES (FENS)". The **$2.4B ceiling** rests on snippets only (S70, S99) | yes | yes | 2 | **Supported. Keep.** The ceiling is partial |
| 10.3 | AT&T FENS IDIQ 693KA8-26-D-00016 signed 12 Aug 2026; TO **$74.3M** (money F2) | S74 | yes | yes ("FAA ENTERPRISE NETWORK SERVICES - SEE UNDEFINITIZED LETTER CONTRACT DATED 08/10/2026") | yes | yes | 1 | **Supported. Keep.** "BNATCS AMS waiver" and "multi-billion anticipated" rest on a SAM snippet (S73): partially supported |
| 10.4 | FENS "**to AT&T** in Aug 2026" read as AT&T **replacing** Verizon (changelog item 3; S160) | S160, S72 | partly | not shown. The Verizon IDV is still live in USAspending (end 2033-03-26; last modified 2025-12-19). "Replaces" rests on S160 (Aviation Week, agent-reported, not fetched) | — | no | 0 verified | **Partially supported. Downgrade** to "a second FENS IDIQ was awarded to AT&T"; Verizon's status is unresolved |
| 10.5 | L3Harris does **not** hold FENS (changelog) | S71, S72, S74 | yes | yes | yes | yes | 1 (USAspending) | **Supported. Keep** |

### 2b. Other conclusions checked along the way
- **C8 "longest since 9/11"**: Cruz's words are verified on S143 (24 Nov). Counts of prior stops disagree: ABC says "only the second" since 9/11, Seattle Times "third in 25 years", NYT via StarAdvertiser "only the third ... in FAA history". **Keep as Cruz's claim. Do not state it as fact.**
- **C14 "without any impacts" for decades vs the 2009 outage** (claim-auditor: "Contradicted (in part)"). The Q&A sentence is qualified: "a routine replacement at a remote facility, which has regularly been done for decades, without any impacts to the systems **at these times**". The 2010 OIG summary (S125, re-fetched) blames "the contractor" for 2009 but does not name Harris. **Downgrade to "in tension".** The 2009 event is not shown to be the same kind of daytime remote replacement.
- **C16 "all ARTCCs" vs "17 of our 22"**: both texts verified (S141, S84). **Keep.**
- **S125 "Harris" precedent**: the OIG page says "the contractor". Naming Harris is an inference from FTI ownership, supported by S232 and S233 (countercase rows, not audited). **Partially supported.**
- **C4 Juniper named at the hearing**: Reuters (S128 excerpt) says Duffy said "earlier" that a Juniper router was involved, and on 2 Dec that Juniper "did not send a faulty router". **Partially supported** (upgrade from claim-auditor's "not confirmed").

### 2c. Origin collapse (the Origin ID column was not edited, per coordinator)
Each item below counts as **one** origin:
- **FAA Q&A:** S100 = S84 = S40 = S253.
- **DOT 13 Nov transcript:** S140 = S41 = S207.
- **X post 1:** S141 = S45. S51 and S52 quote it.
- **X post 3:** S142 = S47. S47's O41 is **wrong**; the post is its own origin.
- **L3Harris 30 Nov statement:** S116 = S85.
- **DOT IG referral:** S106 = S107 = S87. S50, S148, S249, S248, CRN and AFP restate the memo, and S129 restates L3Harris's reply.
- **Senate Commerce pages:** notice S143 = S43; hearing page S101 = S42; Moran release S1 = S102; Democrats' letter S104 = S44.
- **Reuters $30.1B (S67):** investing.com, avweb and aviationshop copies.
- **$50.1B letter (S78):** S111, S201 and S200 restate it.
- **Written testimony:** Bedford S112 = S145 = S242; Duffy S68 = S241.
- **CNN 24 Nov anonymous-source exclusive:** S166 = S231. S166's O106 **clashes** with the memo's O106.
- **Same 15 Nov NBC interview:** S92, S93 and S94.
- **NPR:** S4 = S246.
- **AP:** S147 = S202 = S228.
- **Reuters logs story:** S128 = S230. S128's O121 (CNN) is **wrong**; use O128.

**Oral hearing statements.** These are independent transcriptions of a single event. They corroborate *what was said*, not *whether it is true*.
- **Bedford, 1 Dec:** S117-S120, S126, S127, S144, S161, S243-S245, S61, S102. The ledger assigns these O112, which is the *written* testimony. That is **misassigned**: the oral remarks are not in S112.
- **Duffy, 2 Dec:** S4, S103, S121, S128, S132, S147, S149, S240, S247, S248, S95. S132's O103 is wrong.

## 3. Contrary evidence
- **Stamps on 13 Nov articles cannot time the $50B remark.** This cuts both ways: it removes the "during the stop" reading (7.4), and it also leaves "minutes after" unproven (7.5).
- **The "legacy" framing was not false.** The FAA's own text says legacy TDM equipment "became unstable when data began flooding" (S84). L3Harris's account also involves legacy/new interaction (S116). The cause-wording shift is a matter of emphasis on verified texts. It is not proof that a statement was untrue.
- **Contractor blame was disputed.** Every blame-related item rests on DOT/FAA statements (S110, S117, S128, S106). L3Harris disputes the fault (S116) and the log claim (S128, S229). No independent technical finding exists, and the OIG has not opened a public project (S251).
- **The 12,462 figure comes with its own caveat** ("not all cancellations were directly caused"). Higher figures (18,000 flights; 1.5M passengers) come from Cantwell and Reuters with no stated method (S103, S128).

## 4. Confidence and limitations
- **High confidence** for:
  - items verified on primary pages: 1.1-1.3, 2.1-2.2, 3.1-3.5, 4.1-4.2, 5.3, 6.1, 7.6, 8.3, 9.1, 10.1-10.3, 10.5;
  - the Duffy and Bedford written testimony, both read in full.
- **Medium-high** for the oral quotes (5.1, 5.2, 6.3-6.6). They are matched across several independent news transcriptions. I did not view the hearing videos (S146; Senate YouTube fzXC892vAaY).
- **Not re-opened by me:**
  - Politico (S82): Nimble timed out and WebFetch was blocked.
  - The memo PDF text (S106): corrupted binary through Nimble; curl blocked.
  - The faa.gov copy of Bedford's testimony (S112).
  - S86, S53 and S57.
  - Full NPR, AP and ABC pages: I used excerpts or syndications.
- **Wayback:**
  - Copies exist for S68, S106, S145, S116, S78, S103, S87, S84 (52 captures), S140, S110, S104, S102 and S60. They are recorded in the ledger.
  - **Save Page Now refused x.com.** The two Duffy posts (S141, S142) have **no archive copy**. The captured text here and in the Notes cells is the only record. A screenshot or another archiver is advisable.
- I did not audit countercase-analyst's rows S220-S242, apart from noting that S230 (O128) conflicts with S128 (O121).
- No finding here establishes intent, misconduct or fraud.

## 5. Next best research action
Get the time-coded video of the 13 Nov White House briefing (DOT link in S140, or the USA TODAY upload S81). Find the second Duffy says "I want $50 billion" and compare it with the 8:15 p.m. lift and the briefing start. That alone settles C7, the most allegation-sensitive open item, and replaces the unreliable article timestamps (7.4, 7.5). Second priority: read the Wayback copy of the OIG memo PDF (web.archive.org/web/20261203091958/...) from a host that can download binaries. That would confirm or remove item 8.2.
