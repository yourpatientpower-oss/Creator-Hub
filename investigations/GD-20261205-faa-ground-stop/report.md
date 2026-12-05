# Grift Detective Investigation Report

**Case ID:** GD-20261205-faa-ground-stop
**Subject:** Public statements by U.S. Transportation Secretary Sean Duffy (DOT) and FAA Administrator Bryan Bedford about the 13 November 2026 nationwide FAA ground stop.
**Investigation date:** 5 December 2026
**Scope / jurisdiction:** United States federal (DOT, FAA, Congress). The period runs from 13 Nov 2026 to 5 Dec 2026, with some funding-request context from earlier.
**Question investigated:** How do the initial public statements compare with the hearing testimony? The initial statements are Duffy's X posts on the day of the stop, DOT and FAA releases, briefings and funding letters (13–17 Nov). The hearing testimony is Bedford's at the House Transportation & Infrastructure (T&I) Aviation Subcommittee on 1 Dec and Duffy's at the Senate Commerce Aviation Subcommittee on 2 Dec. Where did accounts stay the same, narrow, shift or contradict? Does the record document misleading framing?
**Materials reviewed:**
- Primary DOT and FAA releases and transcripts.
- The FAA ATCSCC advisory.
- Two @SecDuffy posts, read directly.
- The FAA Q&A and its Internet Archive captures.
- Duffy's and Bedford's written testimony, both read in full.
- Committee notices, letters and minority Q&A.
- The DOT memo to the OIG and the DOT release about it.
- L3Harris statements.
- USAspending contract records.
- A CRS Insight.
- About 40 news reports (AP, Reuters, NPR, CNN, ABC, The Hill, Roll Call, Politico, CRN, FedScoop and others).

Sources ledger: `sources.md` (S1–S253).

**Research limitations:**
- **Hearing record.** No module viewed either hearing video or an official transcript. Oral hearing quotes come from news transcriptions, NPR audio quotes and the Senate minority's published Q&A. Several independent outlets agree on each quote used here, but exact wording is not officially confirmed.
- **Documents not read directly.** The text of the DOT OIG memo PDF could not be read; its contents come from the DOT release and five outlets that quote it. Politico could not be re-opened. The Routes News article behind the "minutes after" claim could not be fetched.
- **Archives.** x.com refused Wayback archiving, so the two Duffy posts have no archive copy.
- **House hearings.** Only one House hearing could be confirmed: T&I Aviation on 1 Dec. The Appropriations and Oversight committee calendars were not checked one by one.
- **Agents.** All seven modules ran. Mid-run, a message correcting labels to the claim-auditor was blocked by a permission check. The claim-auditor nonetheless found the same corrections independently, and the source-auditor checked its output.
- **Tooling.** WebFetch was blocked for several hosts, and Nimble was used as a fallback. Some figures (about 20,000 cancellations, a CIA/ODNI reference) appeared only in an unverified agent draft. They are excluded.

## 1. Executive finding

The documented record shows a **shift in emphasis, not a reversal**, between the initial statements and the hearings.
- On the night of the stop, Duffy's own post said it "happened because our air traffic control system is operating on DECADES-OLD, analog equipment" (S142).
- The 17 Nov funding release said "aging infrastructure led to a 4-hour nationwide ground stop" (S78). That release came three days after DOT had publicly identified a newly installed contractor router as the flooding source (S110).
- At the hearings, both officials located the trigger in that new router's installation and configuration. Bedford called it "a bad installation and a bad configuration" (S244). Duffy called it "our vendor's error" (S147).
- Both also made new oversight admissions at the hearings (S117, S4).

**The written and spoken records diverge.** Neither official's written testimony names L3Harris, a contractor, a router or oversight (S68, S145). The contractor blame and the oversight admissions appear only in oral answers.

**The funding link is documented and was open.** The higher ask surfaced the same evening ("I want $50 billion", S79). It was formalised at $50.1B on 17 Nov (S78). The air traffic control line was unchanged at $10.1B; the roughly $20B increase went to towers, new en-route centres and airports (S67, S78).

**The strongest countercase** is an ordinary root-cause investigation run in public under political pressure. On this reading, "legacy equipment" and "configuration error" are two parts of one mechanism (S84, S221, S231), and a new-equipment hypothesis was voiced on day one (S237).

**Assessment.** The evidence supports **selective emphasis and advocacy framing**, together with several specific overstatements. It does **not** establish deliberate deception.

**Key uncertainty:** when officials knew the configuration cause, relative to the 17 Nov letter and to the clearance of the written testimony. A time-coded video and the OMB clearance records would settle it.

## 2. How the operation works (sequence of events)

1. **Before the stop.** On 12 Nov DOT and OMB sent Congress a $30.1B ATC/airport request, which was public by 5:03 a.m. ET on 13 Nov (S44, S67).
2. **13 Nov, the stop.**
   - Instability began about 3:30–3:36 p.m. ET (S84, S140).
   - The FAA issued the nationwide ground stop at 3:54 p.m. (Advisory 111, S60) and lifted it at 8:15 p.m. The stop lasted about **4 h 21 min**; the disruption window was about 4 h 45 min.
   - Duffy posted at 4:16 p.m. about a "communication issue impacting all Air Route Traffic Control Centers" (S141).
   - At the post-lift White House briefing, Duffy said: "It's the old hardware that went down" (S140). He also said, "I want $50 billion" (S79, Roll Call; exact minute not time-coded).
   - At the same briefing, DHS Secretary Mullin said new equipment "was overwhelming the older system" (S237).
   - Duffy posted at 9:25 p.m. the "DECADES-OLD, analog equipment" post, ending "PASS THE MODERN SKIES ACT NOW" (S142).
3. **14 Nov.** Duffy named L3Harris as the network owner. He framed fault as open: "user error or install error from L3Harris or did they install a faulty router?" He said "we don't believe this was cyber at all." Bedford called the router swap "not part of" the $12.5B modernization (S110).
4. **15 Nov.**
   - The FAA Q&A said legacy TDM equipment destabilised when data flooded from the El Dorado site, where L3Harris had deployed a new router.
   - Asked whether upgrades caused the outage, the Q&A answered "No, this is due to the legacy TDM system."
   - It said router replacement had been done "for decades, without any impacts."
   - It counted about 12,462 cancellations, "not all directly caused" (S84).
   - The page was later edited, with no revision note, to add "Juniper" and "we have paused installing them" (S40 vs S84).
5. **16–17 Nov.** All 13 Senate Commerce Democrats wrote that DOT blamed "old switches [and] old routers" when "the new Juniper routers seem to be the problem" (S44). DOT and OMB formalised **$50.1B** (S78).
6. **23–30 Nov.** HPE said the device "operated as configured" (S221). A CNN source described a lab recreation that pointed to an overlooked router setting at the boundary with legacy routers (S231). L3Harris blamed an "incompatibility between two different types of network routers" (S116).
7. **1 Dec, House T&I.** Bedford said that a 21 Oct installation attempt had failed, and that on 13 Nov the technician "ultimately forced it through" over a faulty fiber line. He said "This was a bad installation and a bad configuration", and that post-2009 safeguards had not been "effective" (S117, S243, S244). His written testimony contains none of this (S145).
8. **2 Dec, Senate Commerce.**
   - Duffy said the outage was "our vendor's error" and a "configuration issue ... loop of data" (S147, S128).
   - He said oversight was "not to the level that we should have" and that "There should have been far better oversight" (S4).
   - He said, "We have to do a better job at the FAA of giving more stringent oversight to our contractors" (S147, S128).
   - He said L3Harris had not provided the logs. L3Harris says the FAA reviewed them at its headquarters from 14 Nov (S228).
   - His written testimony names no contractor (S68).
   - The same afternoon, DOT asked the OIG to investigate L3Harris and to audit FAA oversight (S107, S106).

## 3. Claim audit

Phase key: **I** = initial (13–17 Nov), **H** = hearing (1–2 Dec). The statuses below reflect the source-auditor's verdicts.

### 3a. What was said first vs at the hearings

| Topic | Initial (13–17 Nov) | House – Bedford, 1 Dec | Senate – Duffy, 2 Dec | Change | Bedford vs Duffy |
|---|---|---|---|---|---|
| **Cause** | "communication issue" (S141). "It's the old hardware that went down" (S140). "DECADES-OLD, analog equipment" (S142). Day 2: a new L3Harris-installed router flooded the network, with installer error vs faulty device left open (S110). "legacy TDM system" (S84). "aging infrastructure led to" the stop (S78). | Oral: a forced installation over a faulty fiber line; "a bad installation and a bad configuration" (S244, S243). Written: "decades-old" system; no root cause given (S145). | Oral: "configuration issue ... loop of data"; "our vendor's error" (S128, S147). Written: "instability at select facilities"; "we have identified and addressed the issue" (S68). | **Emphasis shifted / narrowed.** A hybrid account (new device plus legacy network) was present from day 1 (S237, S110). Funding documents kept the legacy framing (S78). | Differ in oral detail: Bedford names a faulty line and the technician's actions; Duffy speaks of vendor misconfiguration. AP calls the difference "a bit". Written positions match. |
| **Cyber** | Ruled out: "we don't believe this was cyber at all" (S110); "no indication that this was a cyberattack" (S84). | Not addressed in the coverage accessed | Not addressed in the coverage accessed | **Consistent** (hearing side unverifiable) | — |
| **Contractor** | Not named on 13 Nov (S140–S142). Named 14 Nov, with fault open (S110). "network operated by L3 Harris" (S84). | The L3Harris technician's actions triggered the event (S117). | "vendor's error"; logs dispute; OIG referral alleging possible misrepresentation (S147, S107). | **Escalated.** Not named, then named, then blamed, then referred to the OIG. Blame remains **DOT's allegation**; there is no independent finding. | Duffy goes further (logs, misrepresentation). |
| **FAA's own responsibility** | None admitted. "No, this is due to the legacy TDM system" (S84). Routine work "without any impacts" for decades (S84). | Post-2009 safeguards not "effective"; disclosed the failed 21 Oct attempt (S117). | "not to the level that we should have"; "far better oversight" (S4); "more stringent oversight" (S147, S128). | **New admissions** at both hearings. The "without any impacts" claim is **contradicted** by the 2009 precedent that Bedford cited (S117). | Both concede. Bedford is more self-critical about protocols. |
| **Duration** | 8:15 p.m. reopening; "going to be slow" (S140). "4-hour" (S78). | — | "several hours" (paraphrase, S5) | **Consistent.** "4-hour" is a fair rounding of the 4 h 21 min stop. | — |
| **Scope** | "impacting all Air Route Traffic Control Centers" (S141, 4:16 p.m.). Later "17 of our 22", "not a full outage" (S84). | — | Communications never fully lost (S5, partly paraphrase) | **Narrowed.** The real-time "all centers" post was overstated. | — |
| **Safety** | "Was safety compromised? No." (S84) | — | Stop was "to keep people safe" (S5) | **Consistent.** No safety events were found. | — |
| **Funding** | Same evening: "I want $50 billion" (S79). Post asks to pass the Modern Skies Act (S142). 17 Nov: $50.1B, tied to "outdated, legacy equipment" (S78). | Written: requests $50.1B (S145). Lawmakers called the ask "whiplash-inducing"; Bedford promised a more detailed brief (S144). | Written: "$50 billion" (S68). Oral: cost estimate promised within 60 days (S4). | **Consistent in amount** from 17 Nov. The justification leans on the legacy-equipment cause even as the trigger narrowed to installation. | Aligned |

### 3b. Claim ledger

| ID | Claim | Evidence for | Evidence against | Status | Confidence |
|---|---|---|---|---|---|
| C1 | Bedford attributed the stop to a "bad installation" | Quoted by four or more outlets: "This was a bad installation and a bad configuration" (S244); "two of those three things are the root cause" (S243) | Said at the hearing on 1 Dec, **not** in the initial phase as case.md labelled it. One outlet ties the phrase to the 21 Oct attempt (S232). | **Supported (secondary), hearing phase** | medium-high |
| C2 | Initial statements on cause, cyber and contractor | S140, S141, S142, S110, S84, S78 | Root cause explicitly unknown as of 17 Nov (S109) | **Supported** | high |
| C3 | Initial statements on duration, recovery and safety | S140, S84 | No testable duration forecast | **Supported** | high |
| C4 | Duffy: L3Harris misconfiguration caused a data loop | S147, S128 and others: statement made | L3Harris says device incompatibility (S116); HPE says the device was "configured by the installer" (S222); no independent finding | **Statement documented; accuracy contested** | medium |
| C5 | Duffy's oversight admissions | S4 (verbatim, four transcriptions); "more stringent oversight" in both AP and Reuters | — | **Supported** | high |
| C6 | Referral to the OIG | DOT release (S107); memo wording consistent across five outlets (S106) | It is a request; the OIG has opened nothing publicly as of 5 Dec (S251) | **Supported (as a request)** | high |
| C7 | The ask rose from about $30B to about $50B "minutes after" the stop ended | $30.1B on 12 Nov (S44, S67); "I want $50 billion" at the post-lift briefing on the same night (S79, S250); $50.1B on 17 Nov (S78) | The briefing video is not time-coded. DOT's excerpt omits the figure (S140). Article timestamps are not timing evidence. | **Same evening: supported. "Minutes after": unresolved** | medium |
| C8 | Longest stop since 9/11 | Cruz's committee notice (S143) | Sources disagree on whether it was the second or third nationwide stop; this is a senator's claim, not a finding | **Claimed; not independently verified** | low |
| C9 | FAA representative at the hearings | Bedford at House T&I, 1 Dec (S113) | No FAA witness at the Senate on 2 Dec (S143) | **Supported (case label corrected)** | high |
| C10 | Senators called the account finger-pointing | Duckworth: "You can't just blame the contractor, right?" (S4); Moran, Cantwell and Duckworth releases (S102, S103, S130) | Partisan stakes on both sides; the Capito quote is unverified | **Partly supported** | medium |
| C11 | L3Harris's account | S116: router incompatibility, compounded by the copper-to-fiber upgrade; no admission of installation error. Says the FAA had log access from 14 Nov (S228). | Conflicts with Bedford's account of a forced installation | **Supported as L3Harris's position** | high |
| C12 | What Bedford said in the House | See table 3a; written testimony read in full (S145) | Oral record via news only | **Supported** | medium-high |
| C13 | Duffy's X posts on the day of the stop | 4:16 p.m. and 9:25 p.m. posts read directly (S141, S142) | No archive copy (x.com refused Wayback). @USDOT posts not accessed. | **Supported** | high |
| — | FAA, 15 Nov: router replacement done "for decades, without any impacts" | S84 | 9 Nov 2009 outage involving the same contractor family (S117, S125) | **Contradicted (in part)** | medium |
| — | Duffy, 4:16 p.m.: "all" ARTCCs affected | S141 | FAA: 17 of 22 (S84) | **Contradicted** (overstated real-time post) | high |
| — | Duffy: "our new IP switches did not go down" / new equipment did not fail (13 Nov) | S140, S207 | A newly installed device triggered the event (S110, S117) | **Contradicted by later facts** (real-time statement) | medium |

## 4. Money and incentives

**Documented flows**
- The **legacy FTI** telecom network is held by L3Harris (formerly Harris Corp.), under IDV DTFA01-02-D-03006: $7.70B obligated, ending 2032 (S71).
- **FENS** is the replacement network. Verizon holds an IDIQ signed 28 Mar 2023 (S72). A second FENS IDIQ was awarded to AT&T on 12 Aug 2026, with a $74.3M task order (S74). Whether AT&T *replaces* Verizon is unresolved. **L3Harris does not hold FENS.**
- **Funding requests:**
  - $30.1B: letter of 12 Nov (S44, S67).
  - $50B: said orally on the night of 13 Nov (S79).
  - $50.1B: formal letter of 17 Nov (S78).
  - Line by line, the ATC modernization line stays at **$10.1B** in both requests. The roughly $20B increase goes to towers (about +$8B), new ARTCCs (about +$10B) and airports (about +$2B) (S67, S78, S200).

**Disclosed relationships and incentives**
- DOT was already campaigning for ATC money before the stop.
- L3Harris, HPE/Juniper and DOT each have an interest in placing fault elsewhere.

**Inferences (labelled)**
- The incident was used as the occasion for a larger request. The increase went to facility lines already in the May 2025 plan (S238), not to the telecom line implicated in the failure. That is consistent with opportunistic packaging of long-standing asks. It is also consistent with ordinary advocacy, and the record does not distinguish between the two.

**Unknowns**
- Whether the $50B figure was costed before it was stated (Duffy promised an estimate within 60 days, S4).
- The contract terms on log ownership and access.

## 5. Timeline

| Date (ET) | Event or claim | Source | Significance | Confidence |
|---|---|---|---|---|
| 12 Nov | $30.1B request letter to appropriators | S44, S79 | Baseline ask before the stop | high |
| 13 Nov 5:03 a.m. | Reuters reports the $30.1B ask | S67 | Ask is public before the stop | high |
| 13 Nov ~3:30 p.m. | Network instability begins | S84, S140 | Onset | high |
| 13 Nov 3:54 p.m. | Nationwide ground stop issued (Advisory 111) | S60 | Start of the stop | high |
| 13 Nov 4:16 p.m. | @SecDuffy: "communication issue impacting all" ARTCCs | S141 | First cause statement; scope overstated | high |
| 13 Nov 8:15 p.m. | Stop lifted (about 4 h 21 min) | S140, S84 | End of the stop | high |
| 13 Nov ~8:30 p.m. | Briefing: "old hardware went down"; "I want $50 billion"; Mullin on new equipment "overwhelming the older system" | S140, S79, S237 | Legacy framing plus the funding ask; hybrid account voiced | high (exact minute of $50B unknown) |
| 13 Nov 9:25 p.m. | @SecDuffy: "DECADES-OLD, analog equipment ... PASS THE MODERN SKIES ACT NOW" | S142 | Cause tied to funding | high |
| 14 Nov ~11 a.m. | L3Harris named; fault open; "not cyber"; router swap "not part of" modernization | S110 | Contractor hypothesis raised on day 2 | high |
| 15 Nov | FAA Q&A: legacy TDM destabilised by flooding from the new router site; "No" to upgrades causing it; "without any impacts" | S84 | Written hybrid account; one claim later contradicted | high |
| After 15 Nov 20:02Z | Q&A edited to add "Juniper" and the installation pause; no revision note | S40, S84 | Silent edit that **adds** adverse facts | high |
| 16–17 Nov | Senate Democrats' letter flags the cause/funding tension | S44 | Oversight response | high |
| 17 Nov | $50.1B letter: "aging infrastructure led to a 4-hour nationwide ground stop" | S78 | Legacy framing in a funding document after the new router was identified | high |
| 23–24 Nov | HPE "operated as configured"; lab recreation points to a router setting | S221, S231 | Configuration cause firms up | medium-high |
| 30 Nov | L3Harris: router incompatibility | S116 | Contractor's counter-account | high |
| 1 Dec | Bedford, House T&I: forced installation over a faulty fiber line; "bad installation and bad configuration"; safeguards ineffective. Written testimony silent on all of this. | S117, S243, S244, S145 | Hearing account; written/oral divergence | medium-high |
| 2 Dec 10 a.m. | Duffy, Senate: "vendor's error"; oversight admissions; logs dispute. Written testimony silent on the contractor. | S147, S4, S68 | Hearing account; written/oral divergence | medium-high |
| 2 Dec afternoon | DOT asks the OIG to investigate L3Harris and audit FAA oversight | S107, S106 | Request, not a finding | high |
| 5 Dec | No OIG audit or investigation listed publicly | S251 | Absence only | medium |

## 6. Patterns and tactics

| Proposed pattern | Examples | Counterevidence | Holds? |
|---|---|---|---|
| **P1. The cause narrative tracks the current ask** | The legacy cause appears in all written funding documents (S142, S78, S68, S145). Contractor blame appears mainly orally and in the OIG memo. | The ask stayed at $50B/$50.1B while the cause account changed. The contractor story was also used to argue for money ("they own the network"). A hybrid account was voiced on day 1 (S237). | **Not supported as a change over time.** It is supported as a split between channels. |
| **P2. Written vs oral divergence** | Neither written testimony names L3Harris, a contractor or oversight (S68, S145), although L3Harris had been public since 14 Nov. Duffy's PDF was created on 1 Dec at 8:36 p.m., after Bedford testified (S241). | The "last Friday" wording suggests the text was not reworked. OMB A-19 clearance lag is a documented mechanism (S224) but unproven here. | **Holds for both witnesses.** The cause of the divergence is unresolved. |
| **P3. Duffy vs Bedford** | Faulty line and forced installation (Bedford) vs vendor misconfiguration (Duffy) | Written positions match; AP says they differed "a bit" | **Weak to moderate** |
| **P4. Incident used to escalate funding** | $30.1B, then $50B the same night, then $50.1B. The $10.1B ATC line is unchanged; the increase goes to facilities. | Facility items predate the incident (S238). The link was stated openly. DOT used the shorter duration figure. | **Strong as a documented link.** Intent unknown. |
| **P5. Silent edits** | FAA Q&A gained "Juniper" and the installation pause (S40 vs S84) | Only one instance. The edit added adverse facts that were being disclosed elsewhere within about 48 h (S44, S222). The "four versions" claim was removed by the source-auditor. | **One instance; low concealment value** |
| **P6. Nov 2025 shutdown flight-cut messaging** | Context only | — | Not assessed |

## 7. Risk matrix

| Dimension | Score | Rationale | Counterevidence |
|---|---|---|---|
| Misstatement of fact | **Moderate** | Specific statements were later contradicted: "all" ARTCCs, "new equipment did not go down", "without any impacts" | Mostly real-time statements made under uncertainty |
| Selective emphasis / framing | **Moderate–high** | Legacy cause stressed in funding documents after the new router was identified (S110 → S78). Contractor omitted from written testimony. | Both causal elements are real (S84, S231). The hybrid account was public. |
| Blame-shifting | **Moderate** | Escalation from "fault open" to "vendor's error" and an OIG referral. Disputed logs claim. | Explicit self-criticism. The OIG was also asked to audit the FAA. HPE's account points to the installer. |
| Use of incident for funding | **High (documented), intent unknown** | Same-night $50B ask; the increase did not go to the failed system | Long-standing asks; openly stated |
| Concealment | **Low–Unknown** | One silent page edit; written testimony omissions | The edit added facts; no evidence of removed content |
| Formal findings of wrongdoing | **None** | No OIG, GAO or NTSB finding exists | — |

## 8. Harm and accountability

**Documented harm**
- A nationwide ground stop lasting about 4 h 21 min, with a disruption window of about 4 h 45 min.
- The FAA reported about 12,462 cancellations on 13 Nov, "not all directly caused" (S84). Larger figures (18,000 flights; more than 1.5M passengers) come from senators and the press. Neither official gave an updated figure at either hearing.
- About 3,500 airborne aircraft landed safely (S84). No safety events were found.

**Responses**
- DOT issued no compensation guidance specific to the ground stop. Bedford told the House there is "no method to reimburse" travellers.
- Juniper router installations were paused (S84).
- A cost estimate was promised within 60 days (S4).
- DOT asked the OIG to investigate L3Harris and audit FAA oversight (S107).

**Formal findings**
- **None.** No independent root-cause report, OIG finding, GAO review or NTSB investigation has been made public.
- The attribution to L3Harris is DOT's and FAA's assertion only.

## 9. Strongest countercase

The best-supported alternative is an ordinary root-cause investigation, conducted in public under political pressure.
- **One mechanism, not two stories.** Four parties with opposed interests describe the same mechanism: a new device's setting interacting badly with legacy routers. These are the FAA (S84), HPE (S221), L3Harris (S116) and a CNN lab source (S231). "Old equipment" and "configuration error" are therefore both true parts of one event.
- **Early voicing.** The new-equipment account was voiced on day 1 by Mullin (S237). Contractor fault was posed as an open question on day 2 (S110).
- **Cause firmed up late.** The cause settled around 23–30 Nov, after the 17 Nov letter.
- **Admissions against interest.** At the hearings, officials made explicit admissions and asked the OIG to audit the FAA itself.
- **The funding ask predates the incident.** The increase funds items in the May 2025 plan.

**Where it fits:** the cause evolution, the funding link and the Q&A edit.

**Where it strains:**
1. The 17 Nov letter's "aging infrastructure led to" was written three days after officials publicly named a new router as the flooding source.
2. Duffy's written testimony, finalised on the evening of 1 Dec after Bedford had testified, omits the contractor entirely. It also says "we have identified and addressed the issue."
3. "Without any impacts" is contradicted by Bedford's own 2009 precedent.
4. If L3Harris's on-site log access from 14 Nov is accurate, "I can't get the logs" overstates the obstruction. The dispute may instead turn on custody vs access.

**Evidence that would change the conclusion:**
- **Toward misleading framing:**
  - internal records showing that officials knew the configuration cause before 17 Nov or before OMB clearance;
  - testimony drafts showing contractor or oversight references struck out;
  - an OIG finding that the FAA had full, timely access to the logs.
- **Toward the benign reading:**
  - an independent root-cause report with a dated knowledge timeline;
  - OMB clearance dates;
  - DOT's reply to the senators' letter of 16 Nov.

**Selection effects.** The initial-phase material is mostly DOT's own curated pages. The hearing material is mostly press coverage chosen for conflict. That asymmetry exaggerates any apparent "shift". Headline verbs such as "refuses" and "blames" are editorial summaries, not quotes.

## 10. Conclusion

**Established**
- What officials said on 13–17 Nov.
- The emphasis shift: from a legacy-equipment cause to an installation and configuration error by the contractor.
- The escalation of contractor blame up to the OIG referral.
- The new oversight admissions at both hearings.
- The written/oral divergence for both witnesses.
- The funding sequence: $30.1B, then $50B the same night, then $50.1B, with the ATC line unchanged.
- One silent page edit.
- Three initial statements later contradicted: "all" ARTCCs, "new equipment did not go down", and "without any impacts".

**Plausible but unproven**
- That the legacy framing in funding documents after 14 Nov was chosen to support the ask (selective emphasis).
- That the contractor was deliberately omitted from the written testimony.
- That "I can't get the logs" overstated obstruction.

**Contradicted**
- That "bad installation" was an initial-phase statement. It is from the hearing.
- That an FAA representative testified at the 2 Dec Senate hearing.
- That L3Harris holds the replacement FENS network.
- That the FAA Q&A had "four versions". Only one confirmed edit exists.

**Unknown**
- Whether the $50B was said "minutes after" the lift.
- When officials learned the configuration cause.
- The OMB clearance dates for the testimony.
- The OIG's response.
- The exact wording of the oral testimony against the official video.

This report does **not** find fraud or deliberate deception.

## 11. Next research actions (ranked)

1. **Hearing videos and official transcripts.** House T&I, 1 Dec (S146); Senate Commerce, 2 Dec (YouTube fzXC892vAaY). These would confirm the oral quotes behind C1, C4, C5 and P2–P3.
2. **Time-code the 13 Nov White House briefing video.** Find "I want $50 billion" relative to the 8:15 p.m. lift. This settles C7.
3. **OMB clearance and committee receipt dates** for both written testimonies, through a records request to OMB/DOT or by asking committee staff. This settles P2.
4. **Read the DOT OIG memo PDF directly** (S106; transportation.gov is blocked here). Monitor oig.dot.gov for acceptance of the referral.
5. **DOT's reply** to the Senate Democrats' letter of 16 Nov, and any root-cause briefing delivered to the committees.
6. **Bisect the Wayback captures** of the FAA Q&A after 15 Nov 20:02Z, to date the Juniper edit and check for removed text.
7. **The FTI contract's terms on log ownership and access.** These would resolve the logs dispute.

## 12. Sources (key; full ledger in `sources.md`)

| ID | Source | Date | Supports |
|---|---|---|---|
| S60 | [FAA ATCSCC Advisory 111](https://www.fly.faa.gov/adv/adv_otherdis?adv_date=11132026&advn=111) | 13 Nov | Stop issued 3:54 p.m. ET |
| S141 | [@SecDuffy post, 4:16 p.m.](https://x.com/SecDuffy/status/2121351591106072679) | 13 Nov | "communication issue impacting all" ARTCCs |
| S142 | [@SecDuffy post, 9:25 p.m.](https://x.com/SecDuffy/status/2121429359420420310) | 13 Nov | "DECADES-OLD, analog equipment"; Modern Skies Act |
| S140 | [DOT: Duffy announces lifting of ground stop](https://www.transportation.gov/briefing-room/icymi-us-transportation-secretary-sean-p-duffy-announces-lifting-nationwide-ground) ([archive](https://web.archive.org/web/20261114134816/https://www.transportation.gov/briefing-room/icymi-us-transportation-secretary-sean-p-duffy-announces-lifting-nationwide-ground)) | 13 Nov | 8:15 p.m. lift; "old hardware went down" |
| S79 | [Roll Call](https://rollcall.com/2026/11/13/air-travel-halt-prompts-calls-for-faa-communications-upgrades/) | 13 Nov | "I want $50 billion" at the post-lift briefing |
| S237 | [USA Today](https://www.usatoday.com/story/news/nation/2026/11/13/faa-system-failure-blamed-on-technology-updates/92770720007/) | 13 Nov | Mullin: new equipment "overwhelming the older system" |
| S67 | [Reuters](https://reut.rs/4BY29Cq) | 13 Nov | $30.1B ask public before the stop |
| S110 | [DOT: Duffy update on restoration](https://www.transportation.gov/briefing-room/icymi-us-transportation-secretary-sean-p-duffy-provides-update-restoration-airspace) | 14 Nov | L3Harris named; fault open; not cyber |
| S84 / S40 | [FAA Q&A](https://www.faa.gov/newsroom/nationwide-ground-stop-questions-and-answers) / [first capture](https://web.archive.org/web/20261115173338/https://www.faa.gov/newsroom/nationwide-ground-stop-questions-and-answers) | 15 Nov | Legacy TDM; "without any impacts"; 12,462 cancellations; the later edit |
| S44 | [Senate Commerce Democrats' letter](https://www.commerce.senate.gov/press/dem/release/commerce-committee-democrats-demand-clear-fact-based-answers-from-dot-faa-on-root-cause-of-nov-13th-nationwide-ground-stop/) | 16–17 Nov | $30.1B on 12 Nov; cause/funding tension (senators' view) |
| S78 | [DOT: $50.1B request](https://www.transportation.gov/briefing-room/trump-administration-calls-congress-fully-fund-air-traffic-control-modernization-501) | 17 Nov | $50.1B; "aging infrastructure led to" |
| S109 | [DOT: Duffy update](https://www.transportation.gov/briefing-room/icymi-trumps-transportation-secretary-sean-p-duffy-shares-update-nationwide-ground) | 17 Nov | Root cause not yet clear; "we weren't hacked" |
| S221 | [CRN: HPE CEO](https://crn.com/news/networking/2026/ceo-antonio-neri-says-hpe-circuit-to-packet-device-worked-as-configured-in-faa-network-shutdown-crn-exclusive) | 23 Nov | Device "operated as configured" |
| S231 | [CNN](https://edition.cnn.com/2026/11/24/politics/as-faa-zeros-in-on-cause-of-nationwide-ground-stop-it-faces-questions-about-network-upgrades) | 24 Nov | Lab recreation; router setting with legacy routers |
| S143 | [Senate Commerce hearing notice](https://www.commerce.senate.gov/press/rep/release/preventing-the-next-ground-stop-modernizing-americas-air-traffic-control-system/) | 24 Nov | Duffy as sole witness; Cruz's "longest since 9/11" |
| S116 | [L3Harris updated statement](https://www.l3harris.com/newsroom/press-release/2026/11/l3harris-updated-statement-related-nov-13-ground-stop) | 30 Nov | Router incompatibility account |
| S113 | [House T&I hearing page](https://transportation.house.gov/calendar/eventsingle.aspx?EventID=410356) | 1 Dec | Bedford as sole witness |
| S145 | [Bedford written testimony](https://transportation.house.gov/UploadedFiles/2026-12-01_Administrator_Bedford_Testimony.pdf) | 1 Dec | No contractor or root cause in written text |
| S117 | [ABC News](https://abcnews.com/US/faa-chief-bad-installation-router-led-nationwide-ground/story?id=138570563) | 1 Dec | Forced installation; 2009 precedent; safeguards ineffective |
| S243 | [The Hill](https://thehill.com/policy/transportation/6252014-l3harris-technician-failed-install) | 1 Dec | "two of those three things are the root cause" |
| S244 | [CNN live blog](https://us.cnn.com/2026/12/02/politics/live-news/faa-sean-duffy-senate-hearing) | 1–2 Dec | "a bad installation and a bad configuration" |
| S68 | [Duffy written testimony](https://www.commerce.senate.gov/wp-content/uploads/meetings/3608aaea-589b-4724-a377-483e765859b9/Testimony-Sec.-Duffy-BNATCS_Final_8021dbec-a2ee-4213-86b5-caa1b4b307b8.pdf) | 2 Dec | No contractor or oversight in written text; "$50 billion" |
| S4 | [NPR](https://npr.org/2026/12/03/nx-s1-6061857/sean-duffy-blames-contractor-for-nationwide-ground-stop-but-admits-gaps-in-oversight) | 3 Dec | Oversight admissions; Duckworth |
| S147 | [AP](https://apnews.com/article/ground-stop-faa-duffy-router-contractor-l3harris-9aa384320986bf68462b6deab83591c8) | 2 Dec | "vendor's error"; "more stringent oversight"; L3Harris log access |
| S128 | [Reuters](https://www.reuters.com/business/autos-transportation/l3harris-refuses-turn-over-logs-november-ground-stop-issue-us-says-2026-12-02/) | 2 Dec | "configuration issue"; logs dispute (headline verb is Reuters') |
| S107 / S106 | [DOT release on OIG request](https://www.transportation.gov/briefing-room/us-transportation-secretary-sean-p-duffy-asks-usdot-inspector-general-investigate) / [memo](https://www.transportation.gov/sites/dot.gov/files/2026-12/Memo%20to%20the%20OIG.pdf) | 2 Dec | Referral (a request; memo text not read directly) |
| S251 | [DOT OIG active audits](https://www.oig.dot.gov/active-audits) | checked 5 Dec | No public OIG action yet |
| S71 / S72 / S74 | USAspending: [FTI (L3Harris)](https://api.usaspending.gov/api/v2/awards/CONT_IDV_DTFA0102D03006_6920/), [FENS (Verizon)](https://api.usaspending.gov/api/v2/awards/CONT_IDV_693KA823D00010_6920/), [FENS (AT&T)](https://api.usaspending.gov/api/v2/awards/CONT_AWD_693KA826F00278_6920_693KA826D00016_6920/) | as of 5 Dec | Contract facts |

---

This report is an evidence summary, not a legal finding. Accusations are not findings. Seek qualified legal review before any public use.
