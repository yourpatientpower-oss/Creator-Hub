# Money Mapper: GD-20261205-faa-ground-stop

Role: money-mapper. Scope: institutional contracts, funding requests and incentives only, not anyone's personal finances. Written 2026-12-05.
Tools used: a Nimble Web Search Agent run (high effort), Nimble Search and Extract, and the USAspending public API via curl. WebFetch could not resolve the .gov hosts in this session; Nimble Extract reached them.
Reading of agent output: the Web Search Agent's synthesis was used as a lead list only. A claim counts as **documented** below only if I fetched the primary page or API record myself, and those rows are marked "fetched". Claims seen only in search snippets or agent output are marked "snippet" or "agent-reported".

## 0. Coordinator correction: identifying the events from primary sources

| Label in case.md / prompt | What the primary sources show | Status |
|---|---|---|
| "13 Nov 2026 nationwide FAA ground stop" | FAA Q&A dated Sun 15 Nov 2026: the ground stop began about 3:30 p.m. ET on 13 Nov and traffic resumed at 8:15 p.m. Cause given there: data flooding the FAA **FTI** network. L3Harris is named as "the FAA's current network service provider", which had been deploying a new router at El Dorado, AR. Amarillo, TX is also named as a suspect site (S84, fetched). | CONFIRMED |
| "2 Dec hearing" | Senate Commerce Subcommittee on Aviation, Space, and Innovation (Chair Moran). Moran's release dated 2 Dec 2026 names **only Duffy** as witness (S1, fetched by this module 2026-12-05). | CONFIRMED |
| "the FAA representative" at the hearing | **DISCREPANCY.** No FAA witness is named on the Senate page. FAA Administrator Bryan Bedford testified **separately** to the House (T&I) Aviation subcommittee on **1 Dec 2026**. Moran's own statement says "Yesterday, Administrator Bedford told the House…" (S1, fetched; S101 snippet). I did not fetch the House hearing page. | PARTLY RESOLVED: Bedford, House, 1 Dec. Not the Senate hearing |
| "L3Harris FAA telecommunications contract (FENS/FTI successor)" | **DISCREPANCY.** L3Harris does **not** hold FENS. L3Harris (as Harris Corp.) holds the **legacy FTI** contract, DTFA01-02-D-03006, dating from 2002 (S71, fetched). FENS (693KA8-23-D-00010) went to **Verizon** in March 2023 (S72, fetched; S70 snippet). A new FENS IDIQ (693KA8-26-D-00016) went to **AT&T** on 11/12 Aug 2026 (S74, fetched; S73 snippet). | RESOLVED. The label in case.md is wrong |
| "$30B / $50B / $50.1B" | $30.1B: Duffy and Vought letter to appropriators, Thursday 12 Nov 2026 (S79, fetched). $50B: stated orally by Duffy and Mullin on the night of 13 Nov (S79, fetched; S81 and S82 snippets). $50.1B: formal letter and DOT release, Tue 17 Nov 2026 (S78, fetched). | CONFIRMED, with a date wrinkle on the $30B letter (see F5) |
| C7 "minutes after the ground stop ended" | The ground stop lifted at 8:15 p.m. (S84). The White House briefing took place "Friday night" (S79). The exact start time of the briefing is not documented in the sources I have. | "Same evening" CONFIRMED. "Minutes after" UNRESOLVED |

## 1. Question investigated
What documented financial relationships and incentives surround the 13 Nov 2026 ground stop? Specifically: (a) the FAA telecom contracts and the copper-to-fiber transition; (b) the history of ATC modernization funding requests relative to the ground stop (C7); (c) the prime integrator (Peraton) and how the ground-stop narrative relates to its contract; (d) whether officials linked the outage to the funding ask at the initial stage or only at the hearing.

## 2. Findings

### F1. The network that failed is the legacy L3Harris FTI contract, not FENS (documented)
- USAspending IDV DTFA0102D03006: recipient Harris Corporation, parent **L3Harris Technologies, Inc.**; 13 child orders; **$7.70B total child obligations**; IDV end date recorded as 2032-09-30 (S71, fetched API). The largest order is 693KA821F00222, "add funding for FTI telecommunications services": **$2.37B obligated**, period of performance 2021-07-01 to 2024-09-30, **last modified 2026-11-19**, six days after the ground stop. The content of that modification is unknown (S71).
- The USAspending field "child base and all options value" ($133B) looks like a data artifact. I do not rely on it.
- The original FTI award terms reported by an aggregator (2002, 15-year, $1.7B, running to 2028) are **not confirmed** on a primary source (S103, agent-reported). That 2028 date conflicts with the 2032 end date in USAspending. Unresolved.
- The FAA's own Q&A attributes the instability to "the legacy TDM system". It says no tower upgraded with reconciliation ("Working Families Tax Cuts") money went down, and that routine upgrades should be distinguished "from the FAA's broader modernization effort" (S84, fetched).

### F2. FENS, the successor network, was already awarded twice before the ground stop (documented)
- **Verizon**, 693KA8-23-D-00010: signed 2023-03-28 in USAspending; SAM notice dated 27 Mar 2023; ceiling $2.4B over up to 15 years. 11 orders; **$202.1M obligated** to date (S72, fetched API; S70 and S99 snippets). Recent orders include low-level design and a proof-of-concept lab, awarded 2026-01-16 (S72).
- **AT&T**, 693KA8-26-D-00016: a direct, undefinitized single-award IDIQ dated 11/12 Aug 2026, made under the **BNATCS AMS waiver authority**. The initial task order 693KA8-26-F-00278 is **$74.3M** (early start-up planning) and is the only funded effort. The FAA "anticipates a multi-billion dollar IDIQ … up to 15 years" (S74, fetched API; S73 snippet of the SAM notice text). The SAM-derived summary says the justification cites the December 2028 BNATCS deadline and states that the FTI network "can no longer adequately support NAS operations" (S73, snippet; I did not open the J&A itself).
- Aviation Week (27 Aug 2026) reportedly describes AT&T replacing Verizon as FENS prime (S100, agent-reported, not fetched).

### F3. Peraton prime-integrator contract (documented in part)
- Announced Thu 4 Dec 2025 by Duffy and Bedford (S76, snippet of FAA release; S77, Reuters snippet: selected over a Parsons/IBM joint bid). The release says the contract rewards performance and penalizes delay. It states **no dollar value**. Bedford said in it that "another $20 billion" would be needed beyond the $12.5B (S76).
- USAspending IDV **693KA726D00003**: signed 2025-12-11, end date 2035-12-31, parent Veritas Manager Holdings, L.P. The description reads: "potential value … is the cumulative total value of the needs packages" (S75, fetched API). **18 delivery orders, about $269.6M** total, dated 9 Jan to 23 Sep 2026 (S75). They include **693KA826F00053, $22.16M (Jan 2026), "integration of the telecommunications infrastructure … TDM-IP"**, and 693KA826F00301, $0.1M (Aug 2026), a "needs package … for the FENS program" (S75).
- The $1.5B ceiling and cost-plus-award-fee type come only from an aggregator (S104, agent-reported). **Unverified.**
- **I found no Peraton reference** in the initial ground-stop statements (S78, S79, S84) or in hearing coverage (S1, S95, S96, S102). I did not obtain the full hearing transcript or the written testimony, so absence is not proven.

### F4. Funding-request chronology (C7)

| Date | Figure | Speaker / vehicle | Relative to ground stop | Source |
|---|---|---|---|---|
| 8 May 2025 | No total; "brand new" ATC plan | Duffy, DOT release | 18 months before | S90 (snippet) |
| Jul 2025 | **$12.5B** appropriated (reconciliation, P.L. 119-21) | Congress | 16 months before | S78 (fetched; DOT calls it the "Working Families Tax Cut" down payment); S83 |
| 16 Jul 2025 | **$31.5B** total, i.e. **~$19B more** | Duffy, House T&I | 16 months before | S88, S89 (agent/snippet) |
| 4 Dec 2025 | "another **$20B**" | Bedford, Peraton announcement | 11 months before | S76 (snippet) |
| Sep 2026 | **$30B** ask; Schmitt Modern Skies Act ($10.1B ATC incl. $2B telecom) | Duffy; Sen. Schmitt | about 2 months before | S79 (fetched); S98 (snippet) |
| Thu 12 Nov 2026 | **$30.1B** formal letter to appropriators | Duffy + OMB Dir. Vought | 1 day before | S79 (fetched) |
| Fri 13 Nov 2026, night | **$50B** ("I've asked, the president's asked for $30 billion. I want $50 billion"; "This is an emergency") | Duffy, with DHS Sec. Mullin ("about $50 billion"), White House briefing | Same evening, after the 8:15 p.m. lift | S79 (fetched); S81, S82, S80 (snippets) |
| Tue 17 Nov 2026 | **$50.1B** formal letter (Duffy, Bedford, Vought): $10.1B digital architecture/telecom; $10B airport infrastructure; $10B terminals; $10B five new ARTCCs; $10B up to 140 towers | DOT release | 4 days after | S78 (fetched) |
| 1 Dec 2026 | $50B "an increase from the $30 billion initially requested" | Bedford, House | 18 days after | S101 (snippet); agent-reported CNN |
| 2 Dec 2026 | $50B / $50.1B defended | Duffy, Senate | 19 days after | S1 (fetched; the hearing "examined the DOT's request for additional funding"); S95, S96, S102 |

- The jump from $30.1B to $50B ($19.1B, per S79) was announced **without a published breakdown** on 13 Nov. Roll Call: "which the administration officials didn't fully flesh out" (S79). The $50.1B breakdown came four days later (S78).
- Of the $50.1B, **$20B is for airport infrastructure and terminals**, not ATC telecom (S78). At the hearing, a senator said parts of the ask are "beyond the safety ambit", citing terminal renovation (S95, auto-transcript snippet; speaker not confirmed).

### F5. Did officials link the outage to the funding ask at the initial stage? Yes, from the first evening (documented)
- 13 Nov night: Duffy tied the outage to "an incredibly old air traffic control system" and asked for "emergency" funding of $50B (S79, fetched).
- 15 Nov FAA Q&A: "This underscores the importance of modernizing our aging infrastructure…" (S84, fetched). The same Q&A also says modernization upgrades did not cause the outage (F1).
- 15 Nov: Duffy said on NBC he "can't" leave L3Harris because it "own[s] the network". He said that is why he is asking Congress for billions to build "a brand new architecture of a network" (S94, CNN snippet; S93, The Hill snippet). OANN reports he named AT&T, Verizon and Lumen as possible builders (S92, low-tier snippet; uncorroborated for the company names).
- 17 Nov DOT letter: "Last week, we urged Congress… Less than 24 hours later, the urgent news for this investment became undeniable…" (S78, fetched).
- 2 Dec hearing: the link persisted. Duffy said L3Harris is "handsomely compensated" and that "I don't think we get the service that we pay for" (S95, auto-transcript snippet). Both hearings scrutinized the $50.1B request (S96, snippet).
- **Shift in emphasis (documented, not a finding of intent):** at the initial stage the outage was framed mainly as **old equipment that needs money** (S79, S84). By the hearing the framing had moved to **contractor performance**: an IG referral of L3Harris's FTI management, citing "potential misrepresentations" in testing, installation and monitoring (S87, fetched). Duffy also conceded FAA oversight gaps (S4, S6 per case.md; S96 snippet). The funding ask stayed constant at $50B/$50.1B throughout.
- **Date wrinkle on the $30B letter:** Roll Call says it was a Thursday (12 Nov) letter (S79). A CNN live-blog source says it was sent "this morning, hours before the ground stop" (13 Nov) (S80, snippet). The DOT phrase "Less than 24 hours later" (S78) fits either reading. **Unresolved. Low materiality.**

### Money-flow table

| From | To | Mechanism | Amount / basis | Category | Source |
|---|---|---|---|---|---|
| FAA | L3Harris (Harris Corp.) | FTI IDV DTFA01-02-D-03006, 13 delivery orders (telecom services) | $7.70B obligated lifetime; largest order $2.37B, last modified 2026-11-19 | documented | S71 |
| FAA | Verizon Business Network Services | FENS IDV 693KA8-23-D-00010 (2023) | $2.4B ceiling; $202.1M obligated | documented | S72, S70 |
| FAA | AT&T Enterprises | FENS IDIQ 693KA8-26-D-00016, direct undefinitized award under BNATCS waiver | $74.3M funded; "multi-billion" anticipated on definitization | documented ($74.3M) / disclosed (anticipated value) | S74, S73 |
| FAA | Peraton (parent Veritas) | BNATCS integrator IDV 693KA726D00003, needs-package delivery orders | ~$269.6M across 18 orders (to 23 Sep 2026) | documented | S75 |
| FAA | Peraton | Order 693KA826F00053: TDM-IP telecom integration | $22.16M | documented | S75 |
| FAA | Peraton | Contract ceiling | $1.5B | unknown (aggregator only) | S104 |
| Congress | FAA (BNATCS) | Reconciliation appropriation, July 2025 | $12.5B; DOT says all allocated through 2028 | documented (amount) / disclosed (allocation claim) | S78, S83 |
| Administration request | FAA / airports | 17 Nov letter | $50.1B ($10.1B telecom/digital; $40B facilities, airports, terminals) | disclosed (request, not appropriated) | S78 |
| $50.1B request (if enacted) | AT&T / FENS and Peraton / BNATCS | Funding for "new architecture" and telecom | Not specified by contractor | inferred (see I1) | S78, S74, S75, S94 |
| $50.1B request (if enacted) | Airports and terminal/tower construction | $20B airport and terminal lines; $10B towers; $10B ARTCCs | $40B | disclosed (category), beneficiaries unknown | S78 |
| L3Harris | FAA / DOT | Penalties, clawback or termination over the 13 Nov event | None documented; IG request pending | unknown | S87 |
| L3Harris | Router manufacturer (Juniper/HPE) | Software modification requested | Not stated | disclosed (L3Harris statement) / amount unknown | S85 |

### Who benefits if each claim is believed (incentive mapping; labeled inferences)
- **I1 (inference): "the old network failed, so fund a brand-new network" (initial framing).** If believed, this supports the $50.1B appropriation. Documented contract holders positioned to receive BNATCS and telecom money are **AT&T** (FENS), **Peraton** (integrator, paid per needs package) and, to a lesser degree, Verizon. Reasoning: the AT&T FENS award and the Peraton TDM-IP order already exist and are funded under BNATCS (S74, S75). How much of any new money would flow to them is **unknown**. DOT is an institutional beneficiary because the request expands its program budget. This is a structural incentive, not evidence of improper motive.
- **I2 (inference): "L3Harris caused it" (hearing framing).** If believed, responsibility shifts from FAA program management and from the pace of the BNATCS transition toward the incumbent. That strengthens DOT's case for accelerating the move off FTI. L3Harris's counter-framing (router "incompatibility", S85) would, if believed, shift responsibility toward the hardware supplier and reduce its own contractual exposure. Each party's account aligns with its institutional interest. That is expected and is not by itself evidence that either account is wrong.
- **I3 (inference): "I can't get away from L3Harris because they own the network" (S93, S94).** Federal records show a FAA-directed transition away from FTI was already under way and funded **before** 13 Nov: Verizon FENS (2023), AT&T FENS (Aug 2026, $74.3M) and the Peraton TDM-IP integration order (Jan 2026) (S72, S74, S75). The statement is accurate if read as "FTI is still the operating network and its replacement is not finished". It is **incomplete** if heard as "no replacement exists without new money". I found no record of officials disclosing the AT&T award in their initial statements. Absence is not proven, because full transcripts were not reviewed.
- **I4 (inference):** The $50B figure was first stated orally on the night of the outage, without a breakdown, one day after a $30.1B formal ask (S79). It was then formalized with $20B for airports and terminals (S78). That sequence fits using the incident to push a larger, pre-existing wish list. It also fits a genuine re-estimate. The sources do not distinguish between these.

## 3. Contrary evidence
- The funding ask did not originate with the outage. Duffy sought $19-20B more (about $31.5-32.5B total) from July 2025 (S88, S76), and $30B/$30.1B before 13 Nov (S79). So the outage did not create the ask. It coincided with an increase.
- The FAA itself stated that modernization upgrades did not cause the outage and separated routine work from modernization (S84). That cuts against reading the outage as evidence that the modernization contracts failed.
- DOT says all $12.5B is allocated and on track for 2028 (S78). House Democrats say most is unspent (S83, S98). This is an unresolved dispute between interested parties.
- L3Harris's account (S85) and DOT's account (S87, S102) disagree on cause. CNN's 24 Nov exclusive reportedly put the misconfiguration at the **Los Angeles Center** rather than El Dorado (S106, snippet). The cause is **not independently established**, so blame-based incentive readings stay provisional.
- The "2nd nationwide ground stop since 9/11" (S6 per case.md) versus "longest since 9/11" (S96) wording is not a money issue. Noted only because case claim C8 depends on it.

## 4. Confidence and limitations
- **High confidence** in: the contract identities, awardees, award dates and obligated amounts (USAspending API, fetched); the $30.1B, $50B and $50.1B dates and speakers (S78, S79 fetched, corroborated by S81, S82); the IG referral (S87); the content of the FAA Q&A (S84).
- **Medium confidence** in: the hearing statements, which rest on news coverage and an auto-transcript snippet (S95, S96, S102); Bedford being the FAA's 1 Dec House witness (S1, S101).
- **Low confidence or unverified:** the Peraton ceiling and contract type (S104); the original FTI terms (S103); the company names Duffy listed (S92); the 2025 figures (S88-S90, from snippets or agent output).
- Not obtained: Duffy's written Senate testimony (the Nimble extract returned an unparseable PDF stream and direct download was blocked); the full hearing transcript; the House 1 Dec hearing record; the AT&T J&A document; the content of the 2026-11-19 FTI modification. USAspending can lag, so post-13 Nov orders may not yet appear. No Wayback copies were made.
- This module makes no finding of fraud, misconduct or intent. The inferences are structural only.

## 5. Next best research action
Obtain the full 2 Dec Senate transcript or video (S1 links YouTube fzXC892vAaY) and Duffy's written testimony PDF (commerce.senate.gov; the host must be allowed in this session). Search both for any mention of the **AT&T FENS award, Verizon, or Peraton**. This tests whether officials disclosed the replacement network that was already under way when they said they "can't get away from L3Harris" without new funding (I3).
