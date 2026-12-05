# Harm & Accountability Analyst — GD-20261205-faa-ground-stop

Prepared 2026-12-05. Sources are cited by ledger ID (S100–S132 were added by this module). Search: Nimble Extract and Search, plus one Nimble Web Search Agent run. That run was still finishing when this file was written, and its draft output is **not** relied on here. Agent-only snippets (S128–S132) are marked as weak. WebFetch could not resolve faa.gov, commerce.senate.gov or everycrsreport.com, and oig.dot.gov returned nx_domain through Nimble.

## 0. Event identification (per coordinator correction)

Each event below was pinned down from a primary source before any analysis.

| Label in case.md / prompt | What primary sources show | Status |
|---|---|---|
| "13 Nov 2026 nationwide ground stop" | FAA: on 13 Nov the ground stop was issued at ~3:30 p.m. ET and traffic resumed at 8:15 p.m. the same day, after instability at 17 of 22 ARTCCs (S100, S124). DOT memo: network anomalies began ~1 hour before the stop (S106). | CONFIRMED |
| "2 Dec hearing" | Senate Commerce Aviation, Space & Innovation Subcommittee, "Preventing the Next Ground Stop", Wed 2 Dec 2026, Moran presiding (S101, S102). | CONFIRMED |
| "the FAA representative" at the hearing | **Discrepancy.** The 2 Dec Senate hearing had one witness, Secretary Duffy (S101). No FAA witness appeared. | LABEL CONTRADICTED |
| House hearing with the FAA Administrator (scope addition) | House T&I Aviation Subcommittee, "Examining the Delivery of the Brand-New Air Traffic Control System (BNATCS)", **Tue 1 Dec 2026**. Sole witness: FAA Administrator Bryan Bedford (S112 FAA testimony page; S113 committee page). It was originally scheduled for 10 Nov, before the ground stop, and postponed (S114, S115). AJC calls it "Monday" (S127), which conflicts with the primary sources. | CONFIRMED (1 Dec) |
| "watchdog referral" | Memo of 2 Dec from the Secretary to Deputy IG Mitch Behm (DOT OIG). It requests (1) an investigation of L3Harris and (2) an audit of FAA's own oversight of L3Harris (S106, S107). | CONFIRMED as a request. OIG acceptance UNRESOLVED |
| Cancellation figures | Several inconsistent figures exist; see section 2. No single authoritative final count was found. | PARTLY UNRESOLVED |
| C1 "bad installation" (phase INITIAL in case.md) | **Discrepancy.** Bedford said "bad installation" at the **1 Dec House hearing** (S117, S102). That makes it HEARING phase, not INITIAL. The closest initial statement is Duffy on 15 Nov: "the installation or the router that was the bad actor" (S108). | LABEL CONTRADICTED (phase) |
| C9 "FAA representative at the hearing(s)" | It can only refer to Bedford at the House hearing on 1 Dec. Recommend re-scoping C9 to that. | RE-SCOPE |

## 1. Question investigated
What harm, remedies, oversight and formal findings are documented for the 13 Nov 2026 ground stop? How do officials' initial impact and cause statements compare with the 1 Dec (House, Bedford) and 2 Dec (Senate, Duffy) testimony? Is the attribution to L3Harris backed by any independent finding? And what accountability was promised (C5, C6, C10), set against what was actually done by 5 Dec?

## 2. Findings

### 2a. Documented harm (quantified where sourced)
- **Duration.** FAA's own figures run from ~3:30 p.m. to 8:15 p.m. ET, about 4 h 45 m (S100). DOT's 17 Nov release calls it a "4-hour" stop (S111). Reuters and USA Today say "nearly five-hour" (S128, S131). TheTravel gives ~4 p.m. to ~9 p.m. (S120). The variation comes from how start and end are measured. DOT's "4-hour" framing is the shortest of these.
- **Cancellations, initial (official).** FAA, 15 Nov: "approximately 12,462 flights" cancelled, including 9,082 by major airlines. FAA added that "not all cancellations were directly caused by the nationwide ground stop" (S100). The "On Friday, Nov. 13" wording leaves unclear whether this is one day or cumulative. DOT's early releases give "over 3,500 flights" grounded or landed safely (S108, S110). That counts aircraft in the air, not cancellations, so it should not be read as an impact number.
- **Cancellations, independent.** CRS (18 Nov) reports about 6,700 cancellations on 14 Nov and more than 2,300 on 15 Nov (S122; snippet only, because the PDF was unreadable). USA Today (14 Nov) reports "more than 20,000 flights" disrupted (S131; weak).
- **Later figures at the hearings.** No updated DOT/FAA cancellation or passenger count was found in Bedford's written testimony (S112: "thousands of flights landed safely", no numbers). Duffy's written testimony PDF was not fetched. The larger figures come from **critics and the press, not officials**: Cantwell said "18,000 flights" and "more than 1.5 million passengers" (S103, source not stated), and CNN reported "more than a million passengers and crew" stranded (S121).
- **Passenger costs.** Rep. Scholten claimed $2B in passenger expenses at the House hearing (S120). This is an allegation by a member with no stated method. It is not documented harm.
- **Safety events.** FAA says safety was not compromised, ~3,500 airborne aircraft landed safely, and critical, military and law-enforcement flights continued (S100). No safety incident linked to the stop was found in any source checked. This rests on FAA's self-report. No independent safety review was found.

### 2b. Potential harm
- **Recurrence risk.** Commerce Democrats said the root cause was unidentified while the router rollout (400 of 3,600+ installed) continued. They asked for a pause pending validation (S104). FAA said it disabled the relevant function on 60+ Juniper routers and paused installs (S100).
- **Oversight gap.** Bedford and Duffy both describe a failed earlier attempt in October (21 Oct per Bedford; Duffy said "I think it was the 25th"). Work went ahead on a busy Friday afternoon anyway (S102, S103, S118). Moran asked why FAA let the work proceed (S102).
- **Contractor communication limits.** Cantwell raised a White House executive order that limits contractor communication with Congress (S103). It is unverified here, but it could constrain oversight.

### 2c. Responses (refunds, policy changes, statements)
- **Passenger remedies.** No DOT ground-stop-specific refund, compensation or amenities guidance was found on DOT's aviation consumer page as of its latest listed entry, 19 Nov (S123). Bedford at the House hearing: "There's no method to reimburse them." Asked where travelers should send receipts, he said to Congress (S120, S119). An FAA spokesperson said FAA "does not handle consumer protections" and pointed to DOT's general refund rules (S120). DOT's general rule still requires refunds for cancelled flights when the passenger declines alternatives (background in GAO-21-109, not ledgered). It does not cover hotels or meals for causes outside the airline's control. Airline waivers are reported (American Airlines, per a TheTravel headline) but were not verified.
- **Operational changes.** These are self-reported, not independently verified. Juniper router broadcast function disabled and installs paused; FAA will "reevaluate" when maintenance work is scheduled (S100). L3Harris says it took "immediate measures" and asked the router maker for a software fix (S116).
- **Funding response.** The $50.1B supplemental request was announced 17 Nov (S111, S120). Commerce Democrats say it is $20B more than a DOT/OMB request sent Thu 12 Nov, the day before the stop (S104). The "minutes after" wording in C7 is not supported by anything seen here. Timing is the money-mapper's question.

### 2d. Formal findings
- **None.** As of 5 Dec, no OIG, GAO, NTSB or independent root-cause report on the 13 Nov event was found.
  - **FAA:** a "preliminary root cause analysis" is "still being evaluated" (Bedford, S117). It has not been published.
  - **DOT:** cites a "preliminary internal investigation" (S106). It has not been published.
  - **Duffy:** says experts from Juniper, Cisco, CIA and ODNI agreed it was a configuration problem (S103). This is his assertion. No document was produced.
  - **FBI:** assisted with the router analysis (S108, S109). No finding was released.
- **GAO:** GAO-26-107992 (Sept 2026) on modernization cost and schedule predates the event and makes no finding on it (S105). Cantwell mentions FAA inviting GAO to look at the AI scheduling tools (S103). Scope and status are unknown.
- **NTSB:** no involvement found. The only NTSB link is a *former* investigator quoted by AeroTime (agent snippet, not ledgered).
- **Precedent only:** DOT OIG found that contractor (Harris) configuration and procedural errors caused the 19 Nov 2009 FTI outage (S125). That is relevant context. It is not a finding about 2026.

### 2e. Cause attribution to L3Harris: assertion vs finding
- **Initial statements (13–17 Nov).**
  - FAA, 13 Nov: "communication issues"; preliminary (S124).
  - FAA Q&A, 15 Nov: blames the "legacy TDM system". Says upgrades did **not** cause it, and that L3Harris had been deploying a new router at El Dorado (S100).
  - Duffy, 15 Nov: "the installation or the router that was the bad actor"; "contractor routine maintenance of the FAA's legacy network" (S108).
  - Duffy, 17 Nov: 69th installation, root cause "we don't have clarity yet" (S109).
  - Commerce Democrats flagged the inconsistency: DOT blamed "old switches [and] old routers" while new Juniper routers "seem to be the problem" (S104).
- **Hearing statements.**
  - Bedford, 1 Dec: "bad installation" by an L3Harris technician who "forced it through" over a faulty fiber line. Analysis still preliminary (S117, S118). Outage not related to modernization (S126).
  - Duffy, 2 Dec: configuration problem; "we need more oversight"; L3Harris "not that forthcoming" with logs (S103, S121, S128).
  - Duffy memo, 2 Dec: alleges potential L3Harris misrepresentations (S106). These are **allegations in a referral request**.
- **L3Harris's position.** An "incompatibility between two different types of network routers", compounded by a circuit upgrade (S116). It does not admit installation error. It says it will cooperate with the IG (S129, weak).
- **Assessment.** The attribution to L3Harris is a **DOT/FAA assertion**. The contractor contests the framing in part: it agrees on the mechanism and disputes the fault. No independent finding supports or refutes it. The Senate Democrats' letter (S104) and Larsen's statement ("We know what happened, but not why", S114) both say the root cause is not established.

### 2f. Accountability promises vs actions (C5, C6, C10)
| Claim | Promise / statement | Action documented by 5 Dec | Gap |
|---|---|---|---|
| C5 | Duffy, 2 Dec: "we need more oversight" (S103). Bedford, 1 Dec: "We're going to do better surveillance on our contractor" (S118). The exact C5 quote from NPR (S4) was not re-verified here | Router installs paused and broadcast function disabled (S100, 15 Nov, which predates the hearings). No new contractor-oversight procedure, contract action or penalty found | Promise not yet matched by a documented oversight change |
| C6 | Referral to an independent watchdog | Memo sent 2 Dec to DOT OIG, covering the L3Harris investigation **and** an audit of FAA oversight (S106, S107) | Request confirmed. No OIG acknowledgement, opened project or scope found (OIG site unreachable). Status: **request only** |
| C10 | Senators criticise finger-pointing | Cantwell: "the finger pointing should stop" (S103, primary). Duckworth: Duffy asked for $50.1B "instead of accepting responsibility" (S130, snippet). Moran asked why FAA let the work proceed (S102). Capito's remarks were **not verified** | C10 is supported for Cantwell, weakly for Duckworth, and unverified for Capito |
| (other) | Duffy, 17 Nov: will share the root cause with senators (S109). Duffy, 2 Dec: "I'm an open book" (S103) | Commerce Democrats asked for a briefing and documents by 23 Nov (S104). Whether DOT complied is unknown | Delivery unverified |

### Item table
| Item | Forum / body | Date | Status | Category | Source |
|---|---|---|---|---|---|
| ~12,462 cancellations (FAA figure, partly attributed) | FAA | 2026-11-15 | Agency statement | Documented harm | S100 |
| ~6,700 (14 Nov) and 2,300+ (15 Nov) cancellations | CRS | 2026-11-18 | Research report (snippet) | Documented harm | S122 |
| 18,000 flights, 1.5M+ passengers | Sen. Cantwell, Senate hearing | 2026-12-02 | Member statement (unsourced) | Documented harm (unverified) | S103 |
| $2B passenger expenses | Rep. Scholten, House hearing | 2026-12-01 | Allegation by member | Potential harm | S120 |
| No safety compromise; ~3,500 aircraft landed | FAA | 2026-11-15 | Agency self-report | Response / statement | S100 |
| Router installs paused, function disabled on 60+ routers | FAA | 2026-11-15 | Agency action (self-reported) | Response | S100 |
| "No method to reimburse" travelers | Bedford, House T&I | 2026-12-01 | Testimony | Response | S120, S119 |
| No ground-stop-specific DOT refund guidance found | DOT OACP | through 2026-11-19 | Absence in search | Response (none) | S123 |
| Commerce Democrats letter: root cause, router pause, briefing by 23 Nov | Senate Commerce minority | 2026-11-16 | Congressional letter; response unknown | Oversight | S104 |
| Graves–Larsen joint statement on ground stop | House T&I | 2026-11-13 | Statement (text not fetched) | Oversight / response | S115 |
| Bedford: preliminary root cause "bad installation" | House T&I Aviation | 2026-12-01 | Testimony; preliminary, under review | Statement (not a finding) | S117, S112 |
| L3Harris: router "incompatibility" | L3Harris | 2026-11-30 | Company statement | Counter-statement | S116 |
| Duffy to DOT OIG: investigate L3Harris, audit FAA oversight | DOT Secretary to DOT OIG | 2026-12-02 | Referral request; DOT allegations; no OIG acceptance found | Oversight | S106, S107 |
| Duckworth–Moran letter on GAO-26-107992, reply by 18 Dec | Senate Commerce subcommittee leaders | 2026-12-02 | Congressional letter; pending | Oversight | S105 |
| Senate hearing, Duffy sole witness | Senate Commerce Aviation | 2026-12-02 | Hearing | Oversight | S101, S102 |
| OIG/GAO/NTSB finding on 13 Nov event | — | — | None found | Formal findings (none) | searches on oig.dot.gov, gao.gov, ntsb.gov |
| 2009 FTI outage: contractor config errors | DOT OIG | 2010 | Formal finding (precedent only) | Formal finding (context) | S125 |
| Passenger or airline lawsuits over the stop | — | — | None found | — | agent run and searches; not exhaustive |

## 3. Contrary evidence
- **FAA's partial attribution.** FAA itself said not all cancellations were caused by the stop (S100), so the larger figures may overstate attributable harm.
- **Contractor's account.** L3Harris attributes the cause to equipment incompatibility, not its technician (S116). If that is right, the "bad installation" framing (S117) overstates contractor fault.
- **Testing record.** Senate Democrats note that the Juniper devices passed FAA Technical Center testing (S104). That points to shared FAA responsibility.
- **The referral cuts both ways.** Duffy's memo asks the OIG to audit FAA's *own* oversight (S106). The referral is not one-sided blame.
- **Safety record.** No documented safety event cuts against any claim of safety harm.
- **Conflicting cause statements.** The 15 Nov FAA Q&A says upgrades were not the cause (S100). Bedford's 1 Dec testimony ties the failure to an upgrade installation (S117). Bedford also says it was "not related to modernization" (S126), which turns on how "modernization" is defined.

## 4. Confidence and limitations
- **Confidence: medium.**
  - High for event identification, the hearing structure (Duffy as sole Senate witness; Bedford as sole House witness on 1 Dec), the existence and content of the OIG referral, and the absence of formal findings.
  - Medium for impact figures, which conflict and are partly snippet-based.
  - Low for OIG follow-up and for whether DOT met Congress's requests.
- **Not fetched:** Duffy's Senate written testimony PDF (linked in S101), the 17 Nov DOT $50.1B release, the Graves–Larsen joint statement, and the full CRS text.
- **Unreachable:** oig.dot.gov, so OIG acceptance is unresolved. Bloomberg is paywalled.
- **Agent-run snippets not independently fetched:** S128–S132.
- Absence of lawsuits, NTSB involvement or DOT refund guidance reflects the searches run on 2026-12-05. It is not proof of absence.
- Reviews and forum posts were not used.

## 5. Next best research action
Fetch Duffy's Senate written testimony and the hearing video or transcript (S101 links). From it, extract any official updated cancellation or passenger figures and the exact oversight commitments (C5, C9 re-scoped). Then check oig.dot.gov (new audit announcements and investigations) from a network that can reach it, to establish whether the OIG has accepted the 2 Dec referral.
