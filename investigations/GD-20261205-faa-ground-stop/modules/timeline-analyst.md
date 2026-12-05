# Module: Timeline Analyst

Case: GD-20261205-faa-ground-stop. Written 2026-12-05. All times are US Eastern (EST, UTC-5) unless marked Z (UTC).

Phase labels: **INITIAL** = 1-30 Nov 2026 (the ground stop and the official statements after it). **HEARING** = 30 Nov-5 Dec 2026 (the pre-hearing contractor statement, the two hearings, and the referral that followed).

Method note: one Nimble Web Search Agent run (S54) produced leads. Every row marked "verified" below was checked against a page I fetched myself. Rows marked "agent-reported" rest only on S54 or on search snippets, and carry lower confidence. Timestamps for X posts were decoded from the post IDs (X "snowflake" IDs encode creation time in ms). The decoded 9:25 PM time matches the time X displays on the post, which I accessed (S47).

## 1. Question investigated

What happened, and who said what and when, between about 1 Nov and 5 Dec 2026 about the 13 Nov 2026 nationwide FAA ground stop? Specifically:
- when each official explanation of the cause first appeared and when it changed;
- when L3Harris was first named;
- when each funding figure ($30B, $50B, $50.1B) appeared, including claim C7 that the higher figure came "minutes after" the stop ended;
- which hearings were held, and who testified;
- what referrals and committee letters followed.

Claims covered: C1-C3 and C6-C9.

### Event identification (per coordinator correction): labels checked against primary sources
| case.md label | What primary sources show | Status |
|---|---|---|
| "13 Nov 2026 ground stop" | Confirmed. The FAA says a technical problem began about 3:30 p.m. ET on 13 Nov and traffic resumed at 8:15 p.m. (S84). DOT's transcript has Duffy saying instability began at 3:36 p.m. and the airspace reopened at 8:15 p.m. (S41) | CONFIRMED |
| "2 Dec Senate Commerce aviation subcommittee hearing" | Confirmed. Senate Commerce Subcommittee on Aviation, Space, and Innovation, "Preventing the Next Ground Stop: Modernizing America's Air Traffic Control System", Wed 2 Dec 2026, 10:00 a.m., SR-253. Moran presided. **Sole witness: Secretary Duffy** (S42, S43) | CONFIRMED |
| "the FAA representative(s)" at the hearing(s) | **No FAA witness appeared at the 2 Dec Senate hearing** (S42, S43). The FAA Administrator, Bryan Bedford, testified alone the day before, 1 Dec 2026, at the House Transportation & Infrastructure Aviation Subcommittee hearing "Examining the Delivery of the Brand-New Air Traffic Control System (BNATCS)" (S112, FAA primary; ABC S117) | DISCREPANCY: the FAA testimony was at a House hearing, not the Senate one |
| C1 "bad installation" (labelled INITIAL) | The phrase comes from Bedford's **oral** House testimony on **1 Dec** (S117, S50). That makes it HEARING phase, not INITIAL. It does not appear in his written testimony (S112), and I found it in no 13-17 Nov official statement | DISCREPANCY: phase is HEARING |
| "$30B / $50B / $50.1B" | $30B: per a Senate letter, DOT/OMB sent the request to Congress on 12 Nov (S44). $50B: reported on 13 Nov (S82). $50.1B: formal letter on 17 Nov (S78) | CONFIRMED with timing caveats (see C7) |
| Other House hearings on the ground stop (Appropriations THUD, Oversight, others) | None found in the timeframe. Searched via Nimble Search and the agent run. I did not search house.gov committee calendars one by one | NONE CONFIRMED (absence not proven) |

## 2. Findings

### Chronology
| Date | Precision | Event or claim | Source | Significance | Confidence |
|---|---|---|---|---|---|
| 11 Nov 2026 | exact (date) | INITIAL. Duffy says the White House is helping lobby for **$30B** for ATC upgrades (paraphrase) | S55 (agent-reported) | Baseline funding ask before the incident | medium-low |
| 12 Nov 2026 (Thu) | exact (date) | INITIAL. A **$30B** request is sent to Congress by DOT and OMB, as described in the Senate Democrats' 16 Nov letter. The DOT release of 17 Nov says "Last week, we urged Congress..." | S44, S78 | Establishes $30B as the formal ask the day before the stop | high (as described by the senators; DOT's 12 Nov letter itself not seen) |
| 13 Nov, 3:30-3:36 p.m. | exact (time) | INITIAL. Instability in radar and communications begins: "approximately 3:30 p.m." (FAA) and "At 3:36 p.m." (Duffy) | S84, S41 | Start of the event | high |
| 13 Nov, 3:54 p.m. (20:54Z) | exact (time) | INITIAL. Nationwide ground stop ordered "due to extraordinary circumstances and for reasons of safety" (ATCSCC advisory 111) | S49; S60 (agent-reported advisory) | Official start of the stop | high |
| 13 Nov, 4:16:46 p.m. | exact (time, decoded from post ID) | INITIAL. **@SecDuffy post 1**: FAA issued the stop "following a communication issue impacting all Air Route Traffic Control Centers"; technicians investigating. No funding figure in captured text | S45 (text via S51, S52 captures; x.com post not opened); S49 (time) | First official cause statement: communications issue, cause unspecified | high |
| 13 Nov, 4:34 p.m. EST | exact (time) | INITIAL. Politico story first published; its timestamp falls **during** the ground stop. The current headline and dek carry the quote "I want $50 billion" | S82 | Earliest timestamped report of the $50B figure. Which version first carried $50B is unresolved (see C7) | medium |
| 13 Nov, about 5:00 p.m. | approximate | INITIAL. DHS Secretary Mullin: "no indication... that this was a threat to the United States" | S49 | Cyber/threat framing ruled down early | high |
| 13 Nov, 5:02:47 p.m. | exact (decoded) | INITIAL. @FAANews post cites a "temporary telecommunications outage" (paraphrase via secondary captures) | S53 (not opened) | FAA's first cause label | medium |
| 13 Nov, 6:37 p.m. EST | exact (time) | INITIAL. Politico story updated, still before the stop ended. Body: Duffy "upped that ask to $50 billion" in "a plea that came Friday night after an hourslong, nationwide halt" | S82 | Body text and update stamp point in different directions (see C7) | medium |
| 13 Nov, 7:00 p.m. | exact | INITIAL. FlightAware: 3,719 cancellations, 10,218 delays | S49 | Interim counts | high |
| 13 Nov, 8:15 p.m. (01:15Z, 14 Nov) | exact | INITIAL. **Ground stop lifted.** Duffy: "At 8:15 tonight, Eastern Time, we've opened up the airspace... It's going to be slow." The stop lasted about 4 h 21 min from the 3:54 order | S41, S84, S49 | End of the stop. Duration claims elsewhere differ ("4-hour" S78; ~4 h 45 min S122; "nearly five-hour" S128) | high |
| 13 Nov, about 8:30 p.m. | approximate | INITIAL. White House briefing (Duffy, Mullin). Duffy blames old "TDM" telecom: "Our switches, our routers actually got overloaded with data... It's the old hardware that went down"; "our new IP switches did not go down"; "Give us the money to fix it." The DOT transcript excerpt contains **no new dollar figure** (only $12.5B and $15B) | S41; time S49 | First stated cause: **legacy equipment overload**. No contractor named. Funding pitch begins within about 15 minutes of the lift | high (for the excerpt; full video not reviewed) |
| 13 Nov, evening | approximate | INITIAL. Reuters reports the network was overseen by L3Harris, citing two unnamed airline officials | S57 (agent-reported) | Earliest public link to L3Harris, from unofficial sources | medium-low |
| 13 Nov, evening | exact (date) | INITIAL. House T&I Chair Graves and Ranking Member Larsen issue a joint statement promising committee review | S58 (agent-reported) | First congressional response | medium |
| 13 Nov, 9:15:13 p.m. | exact (decoded) | INITIAL. @SecDuffy post 2: briefing clip on "how this happened", linked by DOT | S46 (not opened), S41 | Official framing via social media, about 1 h after the lift | medium (content inferred from DOT's link label only) |
| 13 Nov, 9:25:48 p.m. | exact (decoded; matches X display) | INITIAL. **@SecDuffy post 3** (accessed): "Today's nationwide ground stop happened because our air traffic control system is operating on DECADES-OLD, analog equipment... $12.5 billion down payment... isn't ENOUGH... Give us the money to fix it. PASS THE MODERN SKIES ACT NOW." **No $50B figure** | S47 | About 70 min after the lift, the Secretary's own post asks for passage of the Modern Skies Act. An FAA release describes that bill as **$30B** (S56, agent-reported) | high (text); medium (that the bill is $30B) |
| 14 Nov, 10:51:36 a.m. | exact (decoded) | INITIAL. @SecDuffy posts the full DOT press conference video (ABC dates the briefing about 11:00 a.m.) | S48, S110, S49 | Timestamp for the press conference | high |
| 14 Nov, about 11:00 a.m. | approximate | INITIAL. **L3Harris first named by an official.** Duffy: a contractor doing copper-to-fiber "routine maintenance" at a remote FAA site; "That contractor... is L3Harris... L3Harris actually owns that network." The new router "started flooding other routers" (more than 1,000 connection attempts every 4-5 s). Fault undetermined: "user error or install error from L3Harris or did they install a faulty router?" Cyber: "we don't believe this was cyber at all." Bedford: router swap is "ordinary course-of-business", "not part of the... $12.5 billion modernization effort" | S110 | **Cause shifts** from "old hardware went down" (13 Nov) to a new router installed by a contractor. Accountability is framed as an open question between contractor error and a faulty device | high |
| 14 Nov | exact (date) | INITIAL. **L3Harris statement 1**: supporting the FAA investigation; more than 70% of the copper-to-fiber conversion complete; takes the stop "seriously". No admission and no cause offered | S86 | Contractor's first public response | high |
| 15 Nov (live by 17:33Z = 12:33 p.m.) | exact | INITIAL. **FAA Q&A** published. Legacy equipment destabilised by data flooding the FTI network. Two candidate sites, Amarillo TX and El Dorado AR. "L3 Harris... had been doing work at the El Dorado site, including deployment of a new router." No indication of a cyberattack. "Was safety compromised? No." Asked whether upgrades or modernization caused it: "No, this is due to the legacy TDM system." About 12,462 cancellations on 13 Nov (9,082 by major airlines). Duration/recovery: "slow and steady" | S84; archive S40 | First written official account. It says both "legacy TDM system" and "new router" (C2, C3) | high |
| 15-16 Nov | exact (Wayback captures) | INITIAL. **FAA Q&A edited**: four distinct content versions between 17:33Z on 15 Nov and 00:42Z on 16 Nov. The earliest says it disabled the "originating routers" and "approximately 60 similar routers". The current version says "originating **Juniper** routers", "more than 60 other Juniper routers", and adds "**we have paused installing them**" | S40 vs S84 | The router vendor and the installation pause were added after first publication. I compared only the first and current versions; the intermediate versions were not reviewed | high (for the first-vs-current diff) |
| 16 Nov (letter); 17 Nov (release) | exact | INITIAL. **All 13 Senate Commerce Democrats** (led by Cantwell) write to Duffy and Bedford. They say DOT attributed the disruption to "old switches [and] old routers" when "the new Juniper routers seem to be the problem". They say DOT/FAA "used this moment to call for $50 billion", "$20 billion more" than the 12 Nov request. They ask for a pause on Juniper deployment and answers by 23 Nov | S44 | First committee letter. Flags the cause tension and the funding escalation, as the senators' characterisation | high |
| 16 Nov | approximate | INITIAL. HPE (Juniper's owner) says the routers "functioned as configured to by the installer" | S63 (agent-reported) | Hardware vendor points toward installation | medium-low |
| 17 Nov | exact | INITIAL. **$50.1B formal request**: letter from Duffy, Bedford and OMB Director Vought to appropriators. Release: "aging infrastructure led to a 4-hour nationwide ground stop"; letter: "Less than 24 hours later... outdated, legacy equipment disrupted aircraft communications" | S78 | Formal escalation from $30B to $50.1B, **4 days** after the stop. DOT still frames the cause as legacy equipment, three days after naming a new router (S110) | high |
| 17 Nov | exact (date) | INITIAL. Duffy (Senate-side press event): the 69th router installation failed; agencies say "we weren't hacked"; root cause not yet clear (paraphrase) | S64 (agent-reported) | Cyber explanation formally excluded; root cause still open | medium |
| 18 Nov | exact (date) | INITIAL. CRS Insight IN12756 on the ground stop | S122 | Independent government-analyst context (duration, earlier nationwide stops) | medium (row added by another module) |
| 24 Nov | exact | INITIAL. **Senate hearing announced** (Moran) with Duffy as sole witness. Full Committee Chairman Cruz: "longest nationwide ground stop since September 11, 2001" | S43 | Hearing scheduled. C8 claim made by a committee chair | high |
| 24 Nov | exact (date) | INITIAL. House Democrats (Larsen, Carson and others) write to Bedford about validation of the SMART system | S66 (agent-reported) | Second committee-member letter; peripheral subject | low |
| 25 Nov | exact (date) | INITIAL. House T&I announces Bedford will testify on 1 Dec | S59 (agent-reported); hearing itself confirmed by S112 | Second hearing scheduled | medium |
| 30 Nov | exact | HEARING (pre-hearing). **L3Harris statement 2**: the investigation found "an incompatibility between two different types of network routers that was compounded after a recent copper-to-fiber upgrade"; mitigations in place; software fix requested from the router maker | S85 | The contractor's account (device incompatibility) differs from installer error (C11) | high |
| 1 Dec, 10:00 a.m. | exact | HEARING. **House T&I Aviation Subcommittee, BNATCS hearing.** Sole witness: FAA Administrator Bedford. Written: the ground stop shows the challenge of a "decades-old" system; requests $50.1B. Oral (reported): a first install attempt at El Dorado on 21 Oct failed; on 13 Nov the technician "ultimately forced it through" onto a faulty fiber line, causing a "firestorm"; "bad installation" was the preliminary root cause; protocols adopted after a 2009 router outage were not "effective" | S112 (written); S117, S50 (oral) | **C1/C9.** The FAA account narrows to installation error plus a faulty line. The FAA official's own testimony includes an admission that existing protocols were inadequate | high (written); medium-high (oral, via news) |
| 1 Dec | exact | HEARING. Bedford (via The Hill): the agency suspected "bad device, bad installation or bad configuration. It turns out that two of those three things are the root cause." | S50 | Exact wording behind the "bad installation" label | medium-high |
| 2 Dec, 10:00 a.m. | exact | HEARING. **Senate Commerce Aviation Subcommittee hearing**; sole witness Duffy. On oversight (NPR audio quotes): "Does the FAA and the DOT have a duty to do oversight? A hundred percent." Asked whether they had done it: "not to the level that we should have"; "There should have been far better oversight". He blames the contractor and suggests L3Harris withheld information/logs. Promises a cost estimate within 60 days for the $50B request | S4 (NPR, fetched); S42; S128, S121 (other modules' rows) | **C5/C9 context.** Cause framed as contractor error; partial admission on FAA oversight | high (NPR quotes) |
| 2 Dec, by 2:54 p.m. | exact (story time) | HEARING (post-hearing). **DOT IG referral**: memo to Deputy IG Mitch Behm asking whether L3Harris "violated contractual obligations, misrepresented material facts, or submitted false claims", and asking for an audit of FAA oversight of the FTI contract. L3Harris "welcomes the investigation" | S50; memo URL listed there (PDF fetched but unreadable) | **C6 confirmed** as a referral (an allegation-level request, not a finding) | high (via The Hill; memo text not read directly) |
| 2-3 Dec | exact (date) | HEARING. L3Harris says it let the FAA review logs from the day of the outage at its headquarters | S4 | Counter-statement to the claim that logs were withheld (C11) | medium-high |
| 1 Nov-5 Dec | n/a | No GAO referral about the event was found. A prior GAO report (GAO-26-107992, Sept 2026) on the FTI rebuild is agent-reported | S65 (agent-reported) | Absence of evidence only | low |

### Claim-by-claim results
- **C1** ("bad installation"): The words are confirmed as Bedford's, but they were said at the **1 Dec House hearing**, not in the INITIAL phase (S117, S50). In the INITIAL phase Duffy posed installer error versus a faulty router as an open question (S110, 14 Nov). Re-label C1 as HEARING.
- **C2** (initial cause statements): Verified sequence:
  1. 13 Nov, 4:16 p.m.: "communication issue" (S45).
  2. 13 Nov, about 8:30 p.m.: old switches and routers overloaded; "It's the old hardware" (S41).
  3. 14 Nov: a new router installed by L3Harris during copper-to-fiber work flooded the network; installer error or faulty device still undetermined; not cyber (S110).
  4. 15 Nov FAA Q&A: legacy equipment destabilised by flooding from a site where L3Harris deployed a new router; "No" to whether upgrades caused it (S84).
  5. 17 Nov: "aging infrastructure" / "outdated, legacy equipment" (S78).

  Cyberattack was ruled down from 13 Nov (Mullin, S49) and ruled out in writing on 15 Nov (S84).
- **C3** (duration and safety): Duffy at 8:15 p.m. said recovery was "going to be slow" (S41). The FAA said it had "never" compromised safety, that "every aircraft landed safely", and that recovery would be "slow and steady" (S84). Both are verified.
- **C6**: Verified. The DOT IG referral came on 2 Dec, after the hearing (S50, S4).
- **C7** ("minutes after"): **Not supported as phrased, and partly unresolved.**
  - The earliest timestamped report of the $50B figure (Politico, published 4:34 p.m., updated 6:37 p.m. EST) carries stamps from **before** the 8:15 p.m. lift (S82).
  - Its body, however, places the plea "Friday night after" the halt. No Wayback copy exists to show which version first carried $50B, so the minute is unresolved.
  - DOT's own transcript of the 8:30 p.m. briefing (about 15 min after the lift) shows a funding plea with **no dollar figure** (S41).
  - Duffy's 9:25 p.m. post urges the Modern Skies Act, which an FAA release describes as $30B (S47, S56).
  - The **$50.1B** figure was formalised **4 days later**, on 17 Nov (S78).

  Supported: the higher ask surfaced on the day of the stop and was tied to it publicly (S82, S44). Not established: that it was announced "minutes after" the stop ended. Source S6 (routes-news.com) could not be fetched (host blocked), so its basis for "minutes after" is unknown.
- **C8** (longest since 9/11): Made by Committee Chairman Cruz on 24 Nov (S43). Duration figures vary: about 4 h 21 min (computed from S49/S41), "4-hour" (S78), about 4 h 45 min (S122), "nearly five-hour" (S128). Sources also disagree on whether this was the second or third nationwide stop since 2001: "only the second" (S61) versus "third-ever" (S62). The CRS Insight (S122) is reported to list January 2023 as a prior nationwide stop.
- **C9** (the FAA representative at the hearings): Bedford testified on **1 Dec in the House**, not at the 2 Dec Senate hearing (S112, S42, S43). His account: installation forced through onto a faulty fiber line, plus an admission that existing protocols were ineffective (S117).

### Sequencing observations (observations, not conclusions about intent)
1. **Funding ask and incident timing.** The $30B request went to Congress on 12 Nov (S44). The stop began about 24 hours later. The $50B figure was reported the same afternoon or evening (S82), and the $50.1B letter followed on 17 Nov, citing the stop (S78).
2. **"Legacy equipment" framing alongside new-router facts.** On 14-15 Nov, officials identified a newly installed router and contractor work as the flooding source (S110, S84). The 15 Nov Q&A (S84) and the 17 Nov funding release (S78) still described the cause as legacy or aging equipment, and the Q&A answered "No" to whether upgrades caused it. The Senate Democrats' letter flagged this tension on 16 Nov (S44).
3. **The contractor's account comes before the official narrowing.** L3Harris's "incompatibility" statement (30 Nov, S85) came one day before Bedford's "bad installation" testimony (1 Dec, S117). L3Harris's account places the cause in device interaction; the FAA's emphasises installer conduct.
4. **The referral follows the oversight admission.** Duffy conceded oversight shortfalls during the 2 Dec hearing (S4). The IG referral naming L3Harris and asking for an audit of FAA oversight was reported by 2:54 p.m. the same day (S50).
5. **An official page was edited.** The FAA Q&A was revised at least three times within about seven hours of first capture. The vendor name (Juniper) and the installation pause were added (S40 vs S84).

## 3. Contrary evidence
- **Against C7 "minutes after":**
  - Politico's timestamps (4:34 and 6:37 p.m.) precede the 8:15 p.m. lift (S82). If accurate, the $50B figure was voiced **during** the stop, not after it.
  - The DOT briefing excerpt (S41) and the 9:25 p.m. post (S47) contain no $50B figure.
  - In the other direction, Politico's body text says the plea came "Friday night after" the halt. The briefing video was not reviewed, so a $50B mention at the 8:30 p.m. briefing cannot be excluded.
- **Against a simple "blame shift" narrative:**
  - L3Harris was named by Duffy on 14 Nov, the day after the stop (S110), not first at the hearing.
  - Duffy's 2 Dec testimony included an admission of FAA oversight shortfalls (S4).
  - Bedford's 1 Dec testimony included an admission that protocols were ineffective (S117).
  - The FAA's 15 Nov Q&A named L3Harris and the new router while still calling the cause legacy-system instability (S84). The framing was mixed from the start.
- **Contractor counter-position:** L3Harris says the cause was an incompatibility between router types (S85) and that it gave the FAA access to the logs (S4). HPE says the routers worked "as configured to by the installer" (S63, agent-reported). No independent technical finding exists yet. The IG referral is a request, not a result.

## 4. Confidence and limitations
- **Overall confidence: medium-high** for the dated chronology of official statements, hearings, the letter, the referral and the $50.1B request: core rows were verified on primary pages (S40-S47, S78, S84, S86, S85, S110, S112) and on NPR/ABC/The Hill. **Low-medium** for the exact minute of the $50B announcement (C7).
- **Not accessed:**
  - Duffy's written Senate testimony PDF and the DOT OIG memo PDF. Nimble returned raw PDF bytes, and direct download was blocked by the proxy (403).
  - house.gov pages (Nimble timed out).
  - Two @SecDuffy posts and the @FAANews post. Their timestamps were decoded from post IDs; post 1's text comes from secondary captures.
  - routes-news.com (S6; DNS blocked).
  - Hearing videos and full transcripts.
- **Agent-reported rows (S55-S66)** were not verified by me. The agent run (S54) made at least one verifiable error: it called Cruz "Ranking Member", but S43 shows he is Committee Chairman. Treat its other details with caution.
- **Wayback:**
  - No snapshot of the Politico article exists.
  - The FAA Q&A and the 13 Nov DOT release have snapshots: the DOT release's content digest changed once between 13:48Z and 15:06Z on 14 Nov. That change was not diffed.
- **Ledger hygiene:** IDs S100, S101 and S104 are each used twice in sources.md (by other modules). I avoided citing them and created separate rows (S42, S44) for those URLs.
- Cancellation counts differ by source and method: FAA ~12,462 (S84); FlightAware 3,719 at 7 p.m. (S49); other figures in other modules' rows. They are not reconciled here.

## 5. Next best research action
Get the time-coded video of the 13 Nov White House briefing (linked in S41) and the 14 Nov press conference video (S48). Find the first moment Duffy says "$50 billion" relative to the 8:15 p.m. lift. Then get Politico's earliest cached version, or a newswire time-stamp, for the "$50 billion" quote. Together these settle C7.
