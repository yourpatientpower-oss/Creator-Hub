# Pattern Analyst: GD-20261205-faa-ground-stop

Written 2026-12-05 (Wave 2). Inputs: case.md, changelog.md, sources.md and the four Wave 1 modules. In modules/money-mapper.md, S100-S106 are read as S160-S166, per the changelog.

**Event identification.** I use the Wave 1 corrections recorded in the changelog:
- Bedford, the FAA Administrator, testified at the House T&I Aviation Subcommittee on Tue 1 Dec (S113, S59).
- Duffy was the only witness at the Senate Commerce Aviation Subcommittee on Wed 2 Dec (S42, S143).
- "Bad installation" is HEARING-phase wording (S117).

**Targeted checks I ran myself** (Nimble Extract and Search, 2026-12-05):
1. Re-fetched the live FAA Q&A (S84) and its earliest Wayback capture (S40).
2. Fetched the earliest Wayback capture of the 13 Nov DOT release and the live page (S207 vs S41/S140).
3. Searched for the $30.1B and $50.1B line items (S67, S200, S201).
4. Searched for AP's comparison of the two hearing accounts (S202).
5. Searched for documentation of the Nov 2025 flight-cut messaging (S203-S206).
6. Tried to fetch the ATCSCC advisory (S60). It failed: Nimble timed out, and www.fly.faa.gov does not resolve in this session. That host must be allowed before S60 can be read.

Mechanics only. Nothing below infers intent.

## 1. Question investigated
Do the following mechanics recur across the DOT/FAA record from 13 Nov to 5 Dec 2026? None of them is assumed:
- (1) the cause narrative tracks the current ask;
- (2) statements differ by channel;
- (3) Duffy's account differs from Bedford's;
- (4) the incident is linked to funding escalation;
- (5) official pages are edited silently;
- (6) Nov 2025 shutdown-cut messaging, as context only.

I also reconcile the duration figures (about 4h45m vs about 4h21m). For each item I give the instances, the counterexamples and a benign explanation. A pattern needs at least two independent instances. A single instance is recorded as an observation.

## 2. Findings

### Summary table
| Pattern | Instances (source IDs) | Counterexamples | Ordinary-practice explanation? | Strength |
|---|---|---|---|---|
| P1. Cause framing tracks the ask. Tested as a **shift over time**, and separately as an **association with document type** | Legacy-equipment cause appears in every written funding document: 13 Nov briefing and post (S140/S41, S142/S47); 15 Nov FAA Q&A, "underscores the importance of modernizing" (S84); 17 Nov $50.1B letter, "aging infrastructure" (S78); Bedford written testimony, 1 Dec (S112); Duffy written testimony, 2 Dec (S68). Contractor cause appears in accountability settings: 14 Nov presser (S110), oral hearing answers (S117, S4, S147), IG memo (S106/S87) | The ask stayed flat at $50B/$50.1B from 13 Nov to 2 Dec (S79, S78, S68) while the cause account changed, so the cause did not move "toward" a changing ask. The contractor framing was **also** used to argue for money: "they own the network", so billions are needed for a new architecture (S93, S94); L3Harris "handsomely compensated" (S95). Legacy and contractor causes appear together in S84 and in Duffy's oral testimony (S5) | Yes, partly. Both causes are partly true: legacy TDM gear became unstable when the new router flooded it (S84). Written testimony and funding letters are policy documents, while oral Q&A responds to questions about cause | **Time-shift version: not supported.** Document-type association: **moderate** (5 written funding documents vs 3+ oral or accountability settings) |
| P2. Statements differ by channel | **Written vs oral, Duffy:** written omits L3Harris, contractor, router and oversight (S68); oral says "vendor's error" and concedes oversight shortfalls (S4, S147). **Written vs oral, Bedford:** written gives no root cause and names no contractor (S112); oral says "bad installation", the technician "forced it through", protocols were not effective (S117, S50, S144). **X vs oral, same evening:** the 9:25 p.m. post urges the $30.1B Modern Skies Act (S47, S133). An oral "$50 billion" was reported that night (S79, S81), but its exact minute is unresolved (C7) | **X vs press release: no divergence found.** Post 1 "communication issue" (S141) matches the FAA statement (S124) and @FAANews (S53). Post 3 "DECADES-OLD" (S142) matches the same night's DOT transcript, "old hardware" (S140) | Yes. Written testimony is filed before the hearing; Duffy's text suggests drafting around 16-20 Nov, per timeline-analyst's reading of S68. Bedford's hearing was a BNATCS program hearing first set for 10 Nov, before the stop (S114, S115). **Limit:** L3Harris's role had been public since 14 Nov (S110), so timing does not explain why Duffy's 2 Dec written testimony, at a hearing titled "Preventing the Next Ground Stop", leaves it out | **Written vs oral: holds (2 independent witnesses).** X vs press release: does not hold. X vs oral funding figure: observation (timing unresolved) |
| P3. Duffy's account differs from Bedford's | **Mechanism:** Bedford, a faulty fiber line plus the technician forcing the install (S117, S144); Duffy, misconfiguration, "vendor's error", "loop of data" (S147, S149, S5). AP says the accounts "differed a bit" (S202). **Self-criticism:** Bedford says post-2009 safeguards were not "effective" (S117); Duffy pairs his admission with "I inherited that" and vendor blame (S5, S4). **Detail:** failed first attempt on 21 Oct (Bedford, S117) vs "I think it was the 25th" (Duffy, S103) | Both co-signed the 17 Nov letter with the legacy framing (S78). Both written testimonies use legacy or "decades-old" framing (S112, S68). Both concede oversight gaps (S118, S4). Bedford's "not related to modernization" (S126, student outlet, snippet) is **not** a contradiction of Duffy: both say the modernization program did not cause the outage (S84, S140) | Yes. Their roles differ (technical administrator vs political Secretary), the hearings were a day apart, the questions differed, and both called the analysis preliminary (S117) | **Holds, weak-to-moderate.** The differences are in oral emphasis and detail, and AP calls them small ("a bit"). The written positions are aligned |
| P4. Incident linked to funding escalation | 13 Nov: $30.1B ask public about 10.5h before the stop (S67, S44); "I want $50 billion" the same evening (S79, S81, S82); "Give us the money" (S140, S142). 14-15 Nov: "this is the moment" (S110); new architecture needs billions (S94); FAA Q&A "underscores" (S84). 17 Nov: $50.1B letter, "Less than 24 hours later..." (S78). 1 Dec: Bedford's written testimony pitches $50.1B (S112). 2 Dec: Duffy's written testimony asks for "$50 billion" (S68); oral (S95). **Line-item mechanics:** the $10.1B ATC modernization line, including $2B for cloud and telecom, is the **same** in the pre-stop $30.1B request (S67) and the $50.1B letter (S78, S200, S201). The $20B increase went to towers ($2B to $10B), new ARTCCs ($0 to $10B) and airports and terminals ($18B to $20B) | The ask predates the incident: $31.5B total in July 2025 (S88, S89); "another $20B" in Dec 2025 (S76); $30.1B on 12 Nov 2026 (S67, S79). The link was stated openly, not hidden. DOT used the **shortest** duration figure, "4-hour" (S78), which does not fit a pattern of inflating severity | Yes. Agencies commonly cite a salient incident to press an existing request. This is the analyst's general judgment, not a sourced finding. Towers and ARTCCs are ATC facilities, so the increase is not unrelated to air traffic control, but none of it went to the telecom line that the failure involved | **Holds, strong** (7+ instances, primary sources). Because the telecom line did not grow, the escalation did not track the incident's technical subject. That comparison rests on the Reuters excerpt (S67), so confidence is medium |
| P5. Silent edits to official pages | **FAA Q&A (S40 vs S84, both fetched by me):** the only changed answer is "How will the FAA prevent a recurrence?". "Originating routers" became "originating **Juniper** routers"; "approximately 60 similar routers" became "more than 60 other Juniper routers"; "**and we have paused installing them**" was added. The page date still reads "Sunday, November 15, 2026" and there is no revision note | **DOT 13 Nov release:** the earliest capture (S207, 14 Nov 13:48Z) and the live page have **identical** body text. The digest change timeline-analyst noted appears to be page tokens only. In the Q&A, the legacy-TDM cause, "underscores...modernizing" and "without any impacts" for decades are unchanged. The edit **added** detail and removed nothing between those two versions | Yes. Rolling incident Q&As are commonly updated without changelogs | **Observation only (1 instance).** Not a pattern. Intermediate Q&A versions (timeline-analyst found 4 digests, 15 Nov 17:33Z to 16 Nov 00:42Z) not reviewed |
| P6 (context). Nov 2025 shutdown-cut messaging | 2025: the cuts were called "data-driven" by Duffy and Bedford (S206) and a DOT spokesperson (S203). DOT declined to release the data (S203). The FAA order cited unpublished "aviation safety data", and Duffy said the data would be shared "later" (S204). Larsen and 26 Representatives asked for the data (S205). **2026 parallel mechanic, an asserted basis not yet published:** "preliminary internal investigation" (S106); experts from Juniper, Cisco, CIA and ODNI agreed (S103, assertion); promise to share the root cause (S109); "open book" (S103); Bedford's "much more detailed brief" (S144); a cost estimate within 60 days (S4) | Whether the 2025 data was later released is **not established** in these sources. In 2026 an IG referral and an FBI analysis are pending (S106, S108), which is an ordinary reason to withhold findings. Delivery of the 2026 promises is **unknown**, not refuted (S104 response status unknown) | Yes. Ongoing investigations commonly delay publication | **Context only.** The 2026 "deferred disclosure" mechanic recurs (6 instances). Whether those promises were kept is unknown |

### P1 detail: cause emphasis by statement (date, channel, cause, ask present?)
| # | Date / channel | Cause emphasis | Funding ask? | Source |
|---|---|---|---|---|
| 1 | 13 Nov 4:16 p.m., X post 1 | "communication issue" | no | S141 |
| 2 | 13 Nov about 8:30 p.m., briefing (DOT transcript) | "old hardware"; "All of the new equipment that's been deployed did not go down" | yes, no figure in transcript | S140/S41, S207 |
| 3 | 13 Nov 9:25 p.m., X post 3 | "DECADES-OLD, analog equipment" | yes, Modern Skies Act ($30.1B) | S142/S47, S133 |
| 4 | 14 Nov, presser | new router installed by L3Harris; contractor error vs faulty device open; Bedford: "not part of" the $12.5B modernization | yes, "this is the moment" | S110 |
| 5 | 15 Nov, Sunday shows | "installation or the router"; "can't" leave L3Harris, so billions are needed | yes | S108, S93, S94 |
| 6 | 15 Nov, FAA Q&A | legacy TDM destabilised by flooding from the new router site | yes, "underscores" | S84 |
| 7 | 17 Nov, $50.1B letter | "aging infrastructure", "outdated, legacy equipment" | yes, $50.1B | S78 |
| 8 | 17 Nov, Duffy to senators | 69th router installation failed; root cause not clear | yes, $50B | S109 |
| 9 | 1 Dec, Bedford written | "decades-old" system; no contractor | yes, $50.1B | S112 |
| 10 | 1 Dec, Bedford oral | "bad installation"; protocols not effective | questioned by members | S117, S50, S144 |
| 11 | 2 Dec, Duffy written | "instability", "age and fragility"; no contractor | yes, $50B | S68 |
| 12 | 2 Dec, Duffy oral | "vendor's error"; oversight shortfalls; still cites decades-old telecom | yes, $50B | S4, S147, S5, S95 |
| 13 | 2 Dec, IG memo | contractor "potential misrepresentations" plus audit of FAA oversight | no | S106/S87 |

What holds:
- The legacy-equipment cause appears in all five written funding documents (rows 2/3, 6, 7, 9, 11).
- The contractor cause dominates in settings about accountability (rows 10, 12, 13).

What does not hold:
- There is no shift over time toward a changing ask. The ask was flat at about $50B.
- The contractor framing was itself recruited to support the ask (row 5; S95).

Real-time statements later corrected (rows 1-2: "all" ARTCCs, and "new equipment did not go down") are explained by the information available in the first hours (S84 later gave 17 of 22 centres and the new router).

### P4 detail: line items, $30.1B (12-13 Nov) vs $50.1B (17 Nov)
| Line | $30.1B (S67) | $50.1B (S78, S200, S201) | Change |
|---|---|---|---|
| ATC modernization (incl. $7.2B automation and workstations, $2B cloud and telecom) | $10.1B | $10.1B | 0 |
| FAA towers | $2B | $10B (up to 140 towers) | +$8B |
| New consolidated ARTCCs | none | $10B (up to 5) | +$10B |
| Airports and terminals | $18B (incl. $10B terminals) | $20B ($10B AIP/ATP plus $10B terminal pilot) | +$2B |

Caveats:
- S67 is a Reuters search excerpt. S200 and S201 are excerpts. S78 was fetched by money-mapper.
- Citizen Oversight (S133, secondary) gives the S. 5572 ATC total as $12.1B because it counts towers inside ATC. The totals reconcile.
- Facility spending may include telecom components. The categories above are as labelled in the sources.

### Duration reconciliation (about 4h45m vs about 4h21m)
| Anchor | Time (ET) | What it measures | Source |
|---|---|---|---|
| Problem onset | about 3:30 p.m. | FAA: "experienced a technical problem that **resulted in** issuing a nationwide ground stop" | S84 (re-fetched by me) |
| Instability onset | 3:36 p.m. | Duffy's account | S140/S41 |
| Ground stop ordered | 3:54 p.m. (20:54Z) | ATCSCC advisory 111 | S49 (ABC timeline); S60 agent-reported, not fetched (host blocked) |
| Lifted / traffic resumed | 8:15 p.m. | "air traffic resumed as of 8:15 p.m." | S84, S140 |

**Reconciliation.** Both figures are arithmetically right. They measure different start points:
- 3:30 to 8:15 is about **4h45m**, the disruption window from onset.
- 3:36 to 8:15 is about 4h39m.
- 3:54 to 8:15 is about **4h21m**, the period the ground stop was in effect.

Other figures in the record:
- DOT's "4-hour" (S78) rounds the in-effect window down.
- "Nearly five-hour" (S128, S131) uses the onset window or rounds up.
- TheTravel's "~4 to ~9 p.m." (S120) is loose.

Recommended wording: "ground stop in effect about 4h21m (3:54-8:15 p.m. ET); disruption about 4h45m from onset (about 3:30 p.m.)".

Two ledger notes for the coordinator:
- The sources.md row S100 says "Ground stop issued ~3:30 p.m.". The FAA text gives 3:30 as the problem onset, not the issue time.
- Timeline-analyst attributes about 4h45m to S122 (CRS), which is readable only as a snippet. That attribution is unverified.

## 3. Contrary evidence
- **The cause framings are compatible.** Per S84, the legacy equipment destabilised *when* the new router flooded the network. Emphasising either cause is selective, but neither is false on the current record. No independent root-cause finding exists (harm-accountability-analyst §2d).
- **Admissions cut against one-sided blame.** Duffy conceded oversight shortfalls (S4, S147). Bedford said the protocols were ineffective (S117). The IG memo also asks for an audit of FAA oversight (S106).
- **The link to funding was stated openly** from the first evening (S140, S142). The ask predates the incident (S88, S76, S67).
- **Some apparent tactics were absent.** No divergence was found between X posts and press releases. The DOT release was not edited (S207). The FAA Q&A edit added detail and removed none between the two versions compared.
- **Bedford's oral answers were more self-critical than the written record.** That cuts against reading the gap between written and oral testimony as a way to minimise FAA responsibility.

## 4. Confidence and limitations
- **Confidence: medium.**
  - High for P4 (primary documents) and for the duration reconciliation.
  - Medium for P1 (document-type association) and P2. Oral testimony rests on news transcriptions (S4, S117, S147). No official transcript or video was reviewed.
  - Low-medium for P3. AP itself calls the difference small.
  - P5 is a single observation.
  - P6 is context only. The 2025 sources are search excerpts, and some are paywalled.
- **Not reviewed:**
  - the intermediate FAA Q&A captures;
  - X posts after 13 Nov;
  - the 13 Nov briefing video, needed to time the oral "$50 billion" (C7);
  - both hearing videos (S146; Senate YouTube via S1);
  - the ATCSCC advisory (S60; fly.faa.gov must be allowed in the session).
- Some Wave 1 inputs are agent-reported or snippet-only (S55-S66, S128-S132). I relied on them only where noted.
- No finding here establishes intent, misconduct or fraud.

## 5. Next best research action
Get the official video or transcript of both hearings: House, 1 Dec (S146), and Senate, 2 Dec (YouTube linked from S1). Check verbatim:
- (a) whether Duffy's oral cause and oversight statements match the NPR and AP quotes;
- (b) Bedford's exact "bad installation" and fiber-line wording;
- (c) whether either witness explained why the written testimony leaves out the contractor.

This would raise P2 and P3 from news-sourced to primary-sourced, or overturn them.
