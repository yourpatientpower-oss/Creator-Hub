# Countercase Analyst: GD-20261205-faa-ground-stop

Written 2026-12-05 (Wave 3). Inputs: case.md, changelog.md, sources.md, and all five modules. In modules/money-mapper.md I read S100-S106 as S160-S166, per the changelog. New sources: S220-S242.

**Tools.** Nimble Search (8 queries), Nimble Extract (S237, fetched in full), and curl with pdfinfo/pdftotext on both written-testimony PDFs (S241, S242). Most new rows are **search excerpts**, labelled as such in the ledger.

**Event identification.** I use the corrections already in the changelog:
- Bedford was the sole witness at House T&I Aviation on Tue 1 Dec (S113, S59).
- Duffy was the sole witness at Senate Commerce Aviation on Wed 2 Dec (S42, S143).
- "Bad installation" is a HEARING-phase phrase.
- L3Harris holds legacy FTI. FENS went to Verizon, then AT&T.

I found nothing that contradicts these.

**Role.** This file argues the strongest honest case *against* the hypothesis. It does not weigh the two sides equally, and it is not a verdict. Points where the benign reading strains are stated in §2(b) and §3.

## 1. Question investigated

The hypothesis, as given by the coordinator: DOT/FAA officials shifted or framed their account of the 13 Nov 2026 ground stop in misleading ways between the first statements and the hearings (Bedford, 1 Dec; Duffy, 2 Dec). It alleges four shifts:
- (H1) old equipment first, contractor blame later;
- (H2) written testimony that omits L3Harris;
- (H3) tying the outage to the $50B/$50.1B funding ask;
- (H4) an unannotated edit to the FAA Q&A.

This module asks four things:
- (a) What is the strongest evidence against the hypothesis?
- (b) What benign explanation fits the facts?
- (c) What evidence would change the conclusion?
- (d) Do source conflicts or selection effects distort the picture?

## 2. Findings

### (a) Strongest evidence against the hypothesis

**A1. The "new equipment overwhelmed old equipment" account was public on day one, from the same official briefing (against H1).**
- At the 13 Nov White House briefing, DHS Secretary Mullin said: "They were putting (in) new equipment and new technology... It was overwhelming the older system" (S237, fetched).
- Duffy, beside him, stressed the "incredibly old" system and "overloaded" routers (S237, S140).
- So the hybrid account (new device plus legacy network) was voiced officially within hours. It did not first appear at the hearings.
- Within about 15 hours Duffy named L3Harris and posed "user error or install error from L3Harris" versus "a faulty router" as an open question (S110, 14 Nov). A CNN report of 16 Nov describes the investigation the same way (S233).
- **The "contractor blame" was raised as a hypothesis on day 2.** What changed by the hearings was its *certainty*, not its *existence*. No Wave 1 module cited Mullin's statement.

**A2. "Legacy equipment" and "contractor configuration error" are both supported, by sources with opposed interests (against H1).**
- FAA Q&A, 15 Nov: legacy TDM equipment became unstable *when* data flooded from the site of the new router (S84).
- CNN source, 24 Nov: investigators recreated the failure in a lab. An "overlooked router setting" affected how the new router "interfaced with other decades-old routers that the FAA is decommissioning" (S231, anonymous source).
- HPE CEO, 23 Nov: the device was a Circuit-to-Packet *bridge between legacy TDM and IP*. It "operated as configured", with an unnecessary "multicasting" feature enabled (S221).
- HPE spokesperson: the device "functioned as it was configured to by the installer" (S222). HPE has an interest in blaming the installer, but it is a party independent of DOT.
- L3Harris: "incompatibility between two different types of network routers... compounded after a recent copper-to-fiber upgrade" (S85).

All four accounts describe one mechanism: a new device's configuration interacting badly with legacy routers. They disagree on **fault**, not on **what happened**. A Secretary who stresses "old equipment" one week and "configuration" the next is describing two real components of a single event.

**A3. The root cause firmed up after the funding letter and after the likely drafting window for the written testimony (against H1 and H2).**

| Date | Root-cause status |
|---|---|
| 17 Nov | Duffy: "we don't have clarity yet" (S109) |
| 23 Nov | HPE CEO names the multicast setting after speaking with Duffy "over the weekend" (S221) |
| 24 Nov | Lab recreation reported (S231) |
| 30 Nov | L3Harris statement (S85) |
| 1 Dec | Bedford calls it a "preliminary root cause" that is "still being evaluated" (S117) |

- The 17 Nov letter's "aging infrastructure" framing (S78) therefore predates any settled configuration finding.
- Duffy's written testimony still says "What we saw **last Friday**" (S241, text checked by me). That is drafting language from the week of 16-20 Nov, left in a document finalised on 1 Dec. It is direct internal evidence that the text was not substantively revised after the facts moved.
- That fits A-19/A-11 practice: agency testimony is cleared through OMB before transmittal, and clearance can take "several days to a number of months" (S224, S225, S226). The committee requires filing 24 h ahead (S227).
- Bedford's written statement was for a hearing on the BNATCS programme, first set for 10 Nov, before the stop (S114, S115, S59).

**A4. Admissions against interest, and a self-referral (against the "deflection" reading of H1).**
- Duffy: oversight "not to the level that we should have"; "There should have been far better oversight" (S4, S240).
- Duffy: "We envisioned this as a very remote location that would have limited to no impact... Obviously, that was incorrect" (S234). This is an admission of an FAA planning misjudgment.
- Duffy: "underinvestment in that monitoring" (S236).
- Bedford: post-2009 protocols were not "effective" (S117).
- Bedford disclosed the failed attempt on 21 Oct unprompted by any earlier public record (S144, S232).
- The IG memo asks for an **audit of FAA's own oversight**, alongside the L3Harris probe, and for any earlier OIG work on the contract (S106, S50).

An official seeking to deflect blame does not usually ask the inspector general to audit his own agency.

**A5. The funding link was stated openly, the ask predates the incident, and the increase matches pre-existing plan items (against H3).**
- The ask predates the incident: $31.5B total in July 2025 (S88, S89); "another $20 billion" in Dec 2025 (S76); $30.1B formally requested 12 Nov, public by 5:03 a.m. ET on 13 Nov (S67, S79).
- The $20B increase went to towers (+$8B), new ARTCCs (+$10B) and airports (+$2B), per pattern-analyst's line-item analysis (S67, S78).
- Six new ATC centres and tower replacement were already in the May 2025 plan (S238). The 2025 reconciliation law already funded $1.9B for new ARTCCs (S239).
- The increase therefore funds elements DOT had sought for 18 months. It was not invented after the outage.
- Duffy linked the outage to money in plain terms on the same night ("I want $50 billion", S237). Nothing was concealed.
- DOT used the *shortest* duration figure ("4-hour", S78). That is not consistent with inflating severity.

Citing a salient failure to argue for a long-standing request is ordinary policy advocacy. It may be poor taste or poor reasoning, but on this record it is not deception.

**A6. The FAA Q&A edit added material that officials were disclosing in other channels at the same time (against H4).**
- The edit added "Juniper" and "we have paused installing them" (S40 vs S84). It removed nothing between the two versions compared (pattern-analyst P5).
- Duffy said on TV on 15 Nov that the routers' broadcast function was off (S222).
- The FAA publicly confirmed the pause to CRN and others by 17 Nov (S220, S97).
- Senate Democrats named Juniper on 16 Nov (S44).

A silent edit that *adds* adverse facts, publicised elsewhere within about 48 hours, has no evident concealment value. Updating a rolling incident Q&A without a changelog is common web practice. That is my judgment, not a sourced finding.

**A7. The logs dispute partly supports DOT's focus on the contractor.** This point is mixed.
- Duffy's words were: "We don't have the logs, and I can't get the logs because they own it" (S229, S230).
- L3Harris says the FAA had "full access" and reviewed the logs **at L3Harris HQ from 14 Nov** (S228, S229).
- Both can be true. On-site review is not the same as custody of the data. The word "refused" comes from a Reuters headline (S230, S128), not from Duffy's quoted words.
- A contractor that owns and controls the network data on a government system is a legitimate oversight concern. It is also consistent with Duffy's 15 Nov "they own the network" (S93, S94).

### (b) The benign explanation that fits the facts

**What the benign account says.** An ordinary root-cause investigation, run in public under political pressure, by an administration already campaigning for ATC money.

**How it explains each step:**
- **First hours.** Officials reported what they could see: legacy TDM routers overloading. The new IP-side gear did not fail (S140). Mullin also mentioned new equipment (S237).
- **Day 2.** A new router at a contractor site was identified. Fault between installer and device was explicitly open (S110).
- **Days 3-4.** The Q&A and the letter were written in programme language. "Modernisation" meant BNATCS, and the router swap was FTI routine maintenance; Bedford had already said "not part of" the $12.5B on 14 Nov (S110). Read that way, "No, this is due to the legacy TDM system" (S84) is a narrow answer about the modernisation programme, not a denial that new hardware was involved.
- **23 Nov to 1 Dec.** The lab work and the vendor input pointed to a configuration setting at the legacy/new interface (S221, S231). Officials then put weight on installer conduct and on oversight, including their own (S117, S4).
- **Written testimony.** It is cleared policy text, drafted earlier, about funding and the system's fragility. Oral answers respond to questions about cause (A3).
- **Contractor blame.** It is backed by the hardware maker's account (S222), by a 2009 OIG precedent finding the same contractor misconfigured a router (S125, S232, S233), and by a real dispute over the logs.

The legitimate explanation is **incompetence and haste, not deception**. FAA approved high-risk work on a busy Friday at a site judged "remote" (S234). Oversight was thin; CNN's source says such work formerly involved at least six FAA employees (S231). Early statements were confident beyond the evidence.

**Where the benign explanation strains.** Stated plainly:
1. **"All of the new equipment that's been deployed did not go down"** (Duffy, 13 Nov, S207). In hindsight this is wrong: a newly deployed device triggered the event. It is explained by real-time ignorance, but it was stated as fact.
2. **"Aging infrastructure led to a 4-hour nationwide ground stop"** (17 Nov letter, S78). It was written three days after officials named a new router as the flooding source (S110). That is selective emphasis in a funding document, even if the infrastructure was partly involved.
3. **The written testimony was finalised the evening of 1 Dec** (PDF created 8:36 p.m. ET, S241), after Bedford's oral "bad installation" testimony.
   - Leaving out L3Harris in a document filed for a hearing titled "Preventing the Next Ground Stop" is therefore *not* fully explained by drafting timing. The text also says "we have identified and addressed the issue" (S68), which implies the cause was known when it was written.
   - Mitigation: the stale "last Friday" wording shows the content was not reworked, so A-19 clearance lag (S224) remains plausible. It has not been shown.
4. **FAA, 15 Nov: router replacement had been done for decades "without any impacts"** (S84). Bedford's own 2009 precedent contradicts this (S117).
5. **Logs.** If the FAA did review the logs on site from 14 Nov (S228), then "I can't get the logs" and "What are we hiding in the logs?" (S229) overstate the obstruction. L3Harris's account is uncorroborated.

**Net.** The benign account explains H3 and H4 well, and most of H1. H2 is only partly explained. The record supports "selective emphasis and advocacy framing" (claim-auditor, pattern-analyst) better than "misleading account". It does not exclude the latter.

### (c) Evidence that would change the conclusion

**Toward the hypothesis (misleading framing):**
- Internal or briefing records showing officials knew of the configuration or installer cause **before** the 17 Nov letter or before OMB cleared the written testimony.
- OMB/DOT testimony drafts showing contractor or oversight references **struck** before filing.
- Intermediate FAA Q&A captures, 15-16 Nov (four digests; only first and last diffed, S40), showing content **removed** or a cause statement softened.
- An OIG finding that the FAA had full, timely log access (confirming S228). That would make Duffy's 2 Dec "can't get the logs" claim materially false.
- Evidence the $50B figure was chosen for its political moment and not costed. The 60-day cost estimate (S4) and Bedford's "much more detailed brief" (S144) will show this either way.

**Toward the benign account:**
- An OIG or independent root-cause report confirming a configuration error interacting with legacy routers (S231's lab finding), with a timeline of when DOT learned each fact.
- OMB clearance dates and committee receipt timestamps for both written statements.
- The full 13 Nov briefing video and the 14 Nov press conference (S41, S48), to confirm that the new-equipment and contractor hypotheses were voiced early, as S237 and S110 indicate.
- DOT's reply to the senators' 16 Nov letter and any briefing given by 23 Nov (S44). Delivery would cut against concealment.
- The contract terms on log ownership and access (AeroCorner, citing MS NOW, reports Duffy said he had not checked them; low-tier, not ledgered).

### (d) Source conflicts and selection effects

1. **Asymmetric comparison sets.** The INITIAL phase is drawn mostly from DOT/FAA's own curated pages and excerpts (S108, S110, S140), which select favourable lines. The HEARING phase is drawn from press coverage, which selects the most conflictual lines ("vendor's error", "refused", "finger-pointing"). Comparing curated statements with conflict-selected ones exaggerates any apparent "shift".
2. **Headline verbs versus quoted words.** "Refuses to turn over logs" (Reuters, S230, S128) and "blames contractor" (NPR, S4) are editorial summaries. Duffy's quoted words pair the blame with explicit self-criticism (S240, S234).
3. **Single-origin repetition.** These are each one source, not several:
   - AP: S147, S202, S228, KSL S223;
   - Reuters: S128, S230;
   - DOT/OMB letter restatements: S78, S200, S201.

   AP's "differed a bit" (S202) is itself a modest characterisation.
4. **Interested parties on every side.** DOT, L3Harris and HPE each blame another party (money-mapper I2). The criticism from Senate Democrats (S44, S103, S130) comes from oversight actors with a partisan stake. It is not neutral evidence of misleading conduct. Republican Chair Moran was also critical (S102), so the criticism is bipartisan.
5. **Excerpt dependence.** Most hearing quotes come from news transcriptions or search excerpts. No official transcript or video was reviewed by any module. Low-tier or AI-assisted outlets (S5, S6) carry several hearing quotes.
6. **Misread source (see overreach flag F1).** One "conflict" in the record comes from a 2009 fact mixed into a 2026 report.

### Overreach flags in other modules

| # | Module | Statement | Problem | Suggested fix |
|---|---|---|---|---|
| F1 | money-mapper §3 (S106, i.e. S166) | CNN 24 Nov "put the misconfiguration at the **Los Angeles Center** rather than El Dorado" | The Los Angeles Center text in that excerpt describes the **2009** outage (Harris technician, OIG 2010). Forbes and CNN 16 Nov use the same wording for 2009 (S232, S233). CNN's 2026 reporting points to the Arkansas router (S231). There is no location conflict | Withdraw as a cause conflict. Annotate S166 (done via S231 note) |
| F2 | claim-auditor §2a (Cause row); timeline-analyst C2/chronology ("Cause shifts...") | Cause moved from "old hardware" to contractor | Leaves out Mullin's 13 Nov "new equipment... overwhelming the older system" (S237) at the same briefing. The shift is one of emphasis and certainty, not a reversal | Re-label "emphasis shifted; hybrid account present from day 1" |
| F3 | claim-auditor C14 | 21 Oct failed attempt used to contradict "without any impacts" | The 21 Oct attempt was suspended without NAS impact, as Bedford said: "work was suspended" (S232). Only 2009 contradicts | Cite 2009 only |
| F4 | claim-auditor C1; timeline-analyst C1 | "Bad installation" read as Bedford's root-cause label for 13 Nov | Forbes quotes "we had a bad installation" **on Oct. 21** (S232). The Hill gives "two of those three things" (bad device, installation, configuration, S50). The phrase may describe the October attempt | Mark exact referent as unresolved pending transcript |
| F5 | pattern-analyst P2 limit | Timing "does not explain" the omission of L3Harris from Duffy's written testimony | Partly fair. But the stale "last Friday" text (S241) and A-19 clearance (S224) give a documented mechanism. The configuration finding came about 23-24 Nov (S221, S231), and Thanksgiving fell on 26 Nov (S237) | Keep as open question. Note that the clearance-lag mechanism is plausible but unproven. Note too that the PDF was finalised after Bedford testified (S241) |
| F6 | pattern-analyst P4 | Increase "did not track the incident's technical subject" | Accurate, but no context is given that the increased lines (ARTCCs, towers) were in the May 2025 plan (S238) and partly funded in 2025 (S239) | Add context: pre-existing plan items |
| F7 | claim-auditor C15; harm module (S128 "refused") | Logs "withheld" or "refused" | "Refused" is Reuters' verb. L3Harris says on-site access from 14 Nov (S228, S229) | Frame as custody versus access dispute |
| F8 | case.md hypothesis wording | "old equipment, then contractor blame" | L3Harris was named about 15 h after the stop lifted (S110) | Re-word the hypothesis to "emphasis" |

## 3. Contrary evidence (evidence that cuts against this countercase)

- Duffy's "new equipment did not go down" (S207) and the 17 Nov "aging infrastructure led to" (S78) were both stated as fact after or near the point when contrary facts were emerging.
- The written-testimony PDF was generated after Bedford's oral testimony (S241). Its omission of the contractor coexists with "we have identified and addressed the issue" (S68). The drafting-lag defence weakens here.
- The FAA's "without any impacts" for decades (S84) is contradicted by its own Administrator's 2009 precedent (S117).
- L3Harris's log-access statement (S228, S229), if true, undercuts Duffy's obstruction claim. Duffy also said he had not checked whether the contract requires log sharing (per AeroCorner/MS NOW reporting; not ledgered, low tier).
- The $20B increase did not go to the telecom line implicated in the failure (pattern-analyst P4). That weakens "genuine re-estimate driven by the incident". It is consistent with opportunistic packaging, even though the items predate the incident.
- Senators of both parties (Moran, S102; Cantwell, S103; Duckworth, S130) found the account unsatisfying.

## 4. Confidence and limitations

**Confidence: medium.**
- **High** that contractor involvement was raised early (S110, S237) and that the funding ask predates the stop (S67, S88, S238).
- **Medium-high** that the technical accounts are mutually compatible (S84, S221, S222, S231). These are vendor statements and an anonymous source. No independent finding exists.
- **Medium-low** for the written-testimony timing defence. The "last Friday" text supports it, but the PDF creation time cuts against it. Neither proves when clearance occurred.

**Limitations:**
- New sources other than S237, S241 and S242 are **search excerpts**, not fetched pages.
- No hearing transcript or video was reviewed.
- The OIG memo PDF was not read. OIG acceptance was not found (searched 2026-12-05).
- The intermediate FAA Q&A captures were not diffed.
- PDF creation times record export, not drafting or clearance.
- Ordinary web-update practice (A6) and ordinary advocacy (A5) are analyst judgments.
- Nothing here establishes or excludes intent. No legal conclusion is offered.

## 5. Next best research action

Request or locate the **OMB clearance date and committee receipt timestamp for Duffy's 2 Dec written testimony**. Pair them with the official Senate hearing video (YouTube fzXC892vAaY, via S1).

This decides H2, the allegation the benign account explains least well. If the text was cleared before about 23 Nov, the omission is drafting lag. If it was cleared or edited after Bedford's 1 Dec testimony, the omission was a choice.

The video also lets us check the exact log and cause wording verbatim (F4, F7).
