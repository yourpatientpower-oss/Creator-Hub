# Source Auditor: GD-20261205-jensen-huang

Run date: 2026-12-05 (Wave 3). Tools: Nimble Extract and Nimble Search, plus Bash for parsing. WebFetch could not resolve the Scribd asset host. Every source named below as "opened" was opened by me in this run. Anything else is marked as the earlier modules' reading. I edited only the Origin ID, Independent? and Archive columns of existing `sources.md` rows. New rows are S300-S307.

## 1. Question investigated
Does each major conclusion in `claim-auditor.md` and `timeline-analyst.md` rest on a source that exists, supports the exact statement and is independent? This run had three priorities set by the coordinator:
- read the released House transcript (S2) itself, not the committee's citations or news paraphrase;
- check the C4 quotes against text derived from the video of the 2026-12-03 Senate hearing;
- collapse sources that share one origin, and verify the Singapore MHA statements (S12/S190/S191) and the DOJ-Commerce statement (S192).

## 2. Findings

### 2a. House transcribed interview (S2/S303): what I could read
- **Access.** Scribd's normal page serves only page 1. The page assets on `html.scribdassets.com` are blocked by the proxy (curl got 403; WebFetch got ENOTFOUND). A headless render of the Scribd **embed** page (Nimble vx10, `start_page` parameter) returned the text layer for **printed pages 1, 4, 12-16, 19, 22, 30, 31, 34, 37, 41-45, 70 and 72-76**. That is about 23 of 253 pages.
  - These pages did not load: 17-18, 20-21, 32-33, 35-36, 148-149, 212-213 and 238.
  - I found no official mirror. Both committee releases (S1, S194) link only to Scribd, and I did not find a govinfo or congress.gov copy.
- **Document facts.** The PDF has 253 pages, which settles the "253 vs nearly 300" discrepancy in favour of 253. The uploader account is "brianmastforeignaffairs". Page 1 reads "Tuesday, December 1, 2026", Room 2172 Rayburn, starting 8:59 a.m., "Present: Representatives Mast, Moolenaar, Meeks, and Khanna." Counsel for NVIDIA was Williams & Connolly. Counsel for Huang were Levy Firestone Muse and Paul, Weiss.
- **Ligatures.** The text layer drops "ti", "tt" and "ft" ligatures (for example "relaonship"). The quotes below restore them. No other wording was changed.
- **Page citations do not match.** The committee's page/line citations (S1) do not line up with the printed page numbers of the released PDF. The cited passages appear **1 to 2 pages later**:
  - p.14-16 is at p.15-17;
  - p.30 is at p.31;
  - p.32-33 is at p.33-34;
  - p.42-43 is at p.43-44;
  - p.73 is at p.75.
  The committee may have cited an earlier pagination. Treat its citations as approximate.

**Excerpt-by-excerpt check against Huang's words**
| S1 excerpt | What the transcript shows | Framing gap |
|---|---|---|
| 3. "refuses to repeat previous denials ... finally ... admits there is evidence of AI chip smuggling" (p.14 l.19-p.16 l.13) | p.15-16: Mast quotes Huang's 2025 "fake news and Huawei propaganda" remarks (Mast's attribution; the original was not checked). He asks whether Huang still says there is no evidence of diversion. Huang does not repeat the denial. He describes investigations ("in some cases, have brought indictments"), then says: "I've seen reports. And, when we see reports in the news or if the intelligence community were to bring it to our attention, it is my understanding that Nvidia's legal and finance team investigate those situations." Then: "It is my personal belief that Nvidia has strong export controls that, when issues are brought to our attention -- that we do investigate them". The readable text ends at p.16 l.24. The explicit concession quoted by CNN ("I don't dispute that there is smuggling", S27) is not on pages I could read; it is probably on p.17 | "Refuses to repeat previous denials" is accurate for p.15-16. "Admits there is evidence" is **not verified** at the cited lines. Elsewhere, in his own words, Huang says (p.70): "In 2024, when we started to learn about diversion and smuggling, we realized that ... we have to do more than just complying ourselves." That supports the narrower point that he acknowledges smuggling occurs |
| 4. "claims to lack basic knowledge of Megaspeed" | p.41-45: the "I don't know" answers cluster on corporate-registry details: Swidata's registration date, a director change, the date Megaspeed was approved as a preferred cloud partner, and NVIDIA's market value in Q4 2023. Huang: "It is not unusual for me to not see diligence of companies as they're being screened to become Nvidia customers." He describes Alice Huang as "a high-level business development executive at Megaspeed." On p.42 his counsel asks to be shown the Straits Times article before Huang answers about it | The characterisation is fair as to the answers. The release omits that most of the questions were granular registry and date questions |
| 6. "claims to not recall whether he actively holds a U.S. security clearance" (p.30) | p.31: asked whether he has a clearance, he says "From time to time, sir." Asked which clearance he holds: "I'm not certain, sir." Then "I don't know, sir" (twice) and "I'm not familiar with those, sir." | Substance supported. His words were "not certain" and "don't know", not "not recall". TNW's quote "I believe so" (S26) was not on the pages I read |
| 7. fails to recall whether he reported the relationship (p.32-33) | p.34: communication with Alice Huang from 2023 to 2026 was "Sporadically". Asked whether he disclosed it to the U.S. Government: "Not that I recall." (twice) | Supported |
| 8. Alice Huang "could have had access to his devices" (p.34-35) | p.35-36 did not load | **Rests on the committee's framing and news (S25, S26)** |
| 12. discussed Megaspeed with GC Teter but does not recall details (p.42-43) | p.43-44: "Not in 2023. Maybe in 2024." with "Tim Teter, my GC." Counsel interjects: "These are attorney-client privilege communications". Huang: "I don't recall the reason for the conversation." | Supported. The release omits counsel's privilege caution |
| 13. "routinely deletes his messages" (p.73) | p.75: "I don't keep messages routinely." Later: "On a routine basis, I remove messages." The medium was "Messenger". p.76: he does not recall whether he deleted messages with the President or with Secretary Lutnick | Supported, near-verbatim |
| 5, 9, 10, 11 (Chinese intelligence interest; Kang Wei; Blackwells) | Pages did not load. On p.22, Moolenaar asks about FBI warnings on Chinese espionage in Silicon Valley and Chinese national-security laws. Huang answers "Not that I recall, sir." three times | 9-11 **rest on the committee's framing**. p.22 shows that "not recall" answers also occur on substantive awareness questions |
| 2 (other affairs) | Out of scope (personal life). Not audited | n/a |

**Exculpatory or context passages the release left out (pages read):**
- **Opening statement, p.14.** "It is my belief that Nvidia has complied with all applicable export control and national security laws." He says he did not believe Alice Huang was an intelligence asset or a spy, and that he never received a defensive briefing.
  - This matters for the Senate record. Sen. Warner said at the hearing that this sentence was dropped from Huang's Senate statement (S302), and the House text confirms Warner's premise.
- **p.30.** "By the time I'm aware of these reports, my team has already investigated."
- **p.31.** "I never thought she was a Chinese intelligence asset or a spy. No one in the U.S. Government gave me a defensive briefing."
- **p.70.** Complying with export law "requires no executive order, no CEO decision ... It is mandatory." Assisting law enforcement does not need his permission.

**"138 I do not recall / 122 I don't know" (C8b)**
- **One origin.** The figure comes only from S1. S169, S170, S176, S26 and the other outlets repeat it (Origin O-HFAC-TI), and none shows a count method.
- **Sample.** On the 20 Q&A pages I read (15-16, 19, 22, 30-31, 34, 37, 41-45, 70, 72-76), the literal phrase **"I do not recall" occurs 0 times**. The variants occur often: "Not that I recall" 14 times, "I don't recall" 9 times, "I don't know" 14 times.
  - At least two of the "I don't know" hits are not memory lapses by Huang. One is spoken by Mast (p.45). One is Huang's "I don't know the definition of close" (p.72).
- **Plausibility.** Extrapolated to about 238 Q&A pages, this rate makes 138 and 122 plausible in order of magnitude. The sample is not random, though, and the committee's label "I do not recall" must group several phrasings.
- **Where they cluster.** Partly on routine questions: dates, corporate registry, contact frequency and communication channels (p.41-45, 74-76). Partly on substantive ones: awareness of Chinese espionage (p.22), clearance training (p.31) and disclosure to the government (p.34).

### 2b. Senate Banking hearing, 2026-12-03: video-derived text
- **Official record.** There is no official transcript yet; the GPO printed record comes later. The Senate's archived webcast (S304) and the committee webcast were not opened.
- **C-SPAN.** C-SPAN's full YouTube upload (S300) exists, and its chapter list puts Warren's first round at 28:30. Its caption track could not be retrieved.
- **What I used.** I used CNN's **human rush transcript** of the live broadcast (S301, S302). It is broadcast-derived and independent of Warren's office. It is not official, and CNN marks it "may not be in its final form". Timestamps are CNN's on-air ET clock, not video offsets. No auto-captions were used.

**Fidelity of Warren's office's texts (S4, S5) against CNN (S301, S302)**
| Item | Warren office text | CNN rush transcript (time ET) | Assessment |
|---|---|---|---|
| Opening (C4a-C4g) | full text | about 10:05-10:10. Near-verbatim. Differences: "the suspected Chinese spy" (S4: "a suspected"); "popping up illegally in data centers at a data center project in Shanghai"; "Lutnick's family also" (S4: "family's company"); "golden-crusted" (probably a CNN mishearing of "gold-encrusted") | **Faithful.** No substantive omission found |
| Warren first round, Huang answers (C4a-C4c, C4j, C5b) | full text | 10:30-10:35. Matches. "I made truths. I made statements that were truthful." (S5: "I made truth --"). CNN also records a second cut-off: Huang "We sent --" after "I know where they went." S5 records only one "We sent teams --" | **Faithful.** Minor transcription variance. In both texts Warren cut off Huang's explanation at least three times ("Now, there's a very important --", "We sent teams --", "The reason --") |
| "counted every one" (C4b) | S4 puts it in quotation marks as Huang's words: he "counted every one" of Megaspeed's chips | In the Q&A (S5 and S302), the words Warren attributes to Huang are "studied all the deployments of our GPUs". "That means where they ended up. And you counted every one" is **Warren's own gloss** | **Downgrade.** In no source checked is "counted every one" shown as Huang's verbatim words. The Nov 2025 Bloomberg original was not checked |
| Licence applications (C4c) | "unlikely that the Chinese military would depend on American technology" | same, about 10:35 | Verified |
| Other context Warren's texts do not cover | n/a | about 10:24, Huang to Scott: "Regretfully, I do believe that computers are being smuggled with our chips in it." About 10:38, to Crapo: "The leakages did not happen from Nvidia shipping our chips that were diverted to China. It's somewhere down the road from our customer's, customer's, customer." About 10:50, to Rounds: first aware of the Megaspeed investigation "sometime in 2024"; Megaspeed was put on the no-sell list after it resisted inspection of boxes, and he "learned about that later". About 10:25, to Scott: when Alice Huang was detained in Singapore she called him, he called his GC, and the GC "did contact Commerce Department" | Material context for C1, C4a, C4f and the "admitted diversion" framing |

### 2c. Other primary checks
- **S12/S190 (MHA, 12 Nov 2026): opened, supported.**
  - Alice Huang "was not investigated for espionage".
  - SPF/AGC found "insufficient evidence" (Feb 2026), gave a stern warning and barred her from re-entry for giving inaccurate information, and returned her passport on 26 Feb 2026.
  - The BIS post-shipment verification (PSV) check on 24 Jun 2025 was "the first time Singapore came to know about the US's interest in Megaspeed".
  - SPF says Supermicro gave "limited cooperation", despite requests to DOJ and FBI.
- **S191 (MHA, 31 Oct 2026): opened, supported.** Singapore denies that its officials said this or that it investigated Alice Huang's ties to Chinese intelligence: "there were no such investigations conducted in respect of Alice Huang."
- **S192/S3/S148 (DOJ-Commerce):** one page, one origin. timeline-analyst opened it directly. I did not re-open it.
- **Wayback.** One retry of `archive.org/wayback/available`: HTTP 000, unreachable. **Nothing was archived.** The Archive column now records this for every key row.

### 2d. Origin collapse (applied in `sources.md`)
| Origin | Sources that count once | Effect |
|---|---|---|
| O-HFAC-TI | S1, S2, S169, S170, S171, S194, S303. Repeaters of the count or quotes: S23-S27, S172-S176 | The "138/122" count and all C8 excerpts are **one accuser origin** |
| O-HFAC-1201 | S156, S157 | "Admitted chips were diverted" is one majority summary plus a Meeks quote |
| O-NYT-1029 | S143, S9, S32, the spy items in S100, and the spy premise of S10/S11/S181 | The "spy" claim traces to anonymous NYT sourcing. Senators' statements relay it and do not add evidence |
| O-WB-1109 | S10, S11, S181 | one statement, mirrored |
| O-MHA-1112 | S12, S190 | one page |
| O-DOJ-MEGA | S3, S148, S192 | one page |
| O-SBC-HEAR | S7, S159, S193, S28, S161-S167, S300-S307 | one public event, reported independently. Quotes now checked against S301/S302 |
| O-HUANG-TEST | S8, S160 | one PDF |
| O-HUANG-NOEVID | S114, S115 | one remark |
| O-BBG-SUBP | S29, S158 | one Bloomberg report |
| O-DOJ-GATE, -HO, -ALX, -LIAW | S13 = S130; S14 = S132; S15 = S122 (+ S123); S16 = S138 | duplicate ledger rows, count once |

### 2e. Conclusion audit
"Primary" means primary for what was said, not for whether it is true.

| Conclusion (module) | Source IDs | Exists | Supports exact claim | Date/context OK | Primary? | Independent origins | Verdict (keep/downgrade/remove) |
|---|---|---|---|---|---|---|---|
| Hearing = Senate Banking, 2026-12-03, Huang sole witness (both) | S193, S301 | yes | yes | yes | primary + broadcast | 2 (committee, CNN) | keep |
| House event = sworn TI 2026-12-01, two committees, released 2026-12-04, 253 pp (both) | S1, S194, S303 p.1 | yes | yes; transcript p.1 lists Mast, Moolenaar, Meeks, Khanna present | yes | primary | 1 (accuser) | keep; resolve page count to 253 |
| "Spy affair" = Alice Huang/Megaspeed matter (both) | S190, S192, S194 | yes | yes | yes | primary | 3 | keep (user-confirmed) |
| C1: no evidence Huang/NVIDIA took part in or knowingly enabled smuggling; others smuggled NVIDIA chips (CA) | S3/S192, S13-S17 (agent-read), S301, S302 | yes | yes. Huang: computers with NVIDIA chips are smuggled, but not by NVIDIA's own shipments | yes | primary | DOJ, plus Huang's own testimony | keep (DOJ case pages not re-opened by me) |
| C2: weaknesses documented, deliberateness unsupported (CA) | S6, S3 | yes (S6 opened by CA) | yes | yes | primary filing | 1 + DOJ | keep |
| C3a: undisclosed relationship (CA) | S1 → S303 p.34; S6 | yes | yes ("Not that I recall") | yes | primary | 2 | keep; correct cite to S303 p.34 |
| C3b: Alice Huang is a spy is unsupported on the public record (CA/TA) | S12/S190, S191 verified; accusers S9-S11 | yes | yes | yes | primary (MHA) | the spy claim is one anonymous origin (O-NYT-1029) | keep; S12 is now directly verified |
| C3c: target of an operation untestable; device access "supported" (CA) | S9, S1, S25 | partly | device-access pages (35-36) not read | n/a | accuser + news | 1 | **downgrade** the device-access part to "committee and news say" |
| C3d/C5c: Huang denies sharing information and believing she was a spy (CA) | S303 p.14, p.31; S301 | yes | yes, verbatim | yes | primary | 2 venues | keep (now verified) |
| C3e: breach of company policy; legal duty untestable (CA) | S6, S303 p.34 | yes | yes | yes | primary | 2 | keep; "lawyers advised" claim still news-only |
| C4a: "no evidence" statement contradicted by information then available; knowing lie unproven (CA) | S5, S302, S303 p.70, S302 Rounds | yes | yes. Huang dates his awareness of the Megaspeed probe and of "diversion and smuggling" to 2024 | yes | primary + broadcast | 2 | keep. Warren's "front-page NYT" premise is uncited and unverified |
| C4b: Huang said he "counted every one" (CA) | S4, S5, S302 | yes | **no.** In the Q&A the phrase is Warren's gloss on "studied all the deployments of our GPUs" | Bloomberg original unchecked | accuser | 1 | **downgrade.** Do not attribute "counted every one" to Huang as a quote |
| C4c: licence-application statement made; "nearly a million" unverified (CA) | S5, S302 | yes | yes | yes | primary + broadcast | 2 | keep |
| C4d, C4e, C4g (CA) | S4, S301 | yes | the quotes match; the substance is untested | yes | accuser | 1 | keep (as allegations) |
| C4f: "muzzled investigators" untestable (CA) | S4, S30 (anonymous), S3 | yes | quote matches. Huang testified that his GC contacted Commerce after Alice Huang's detention (S301) | yes | mixed | 2 | keep; add the S301 context |
| C4h: lobbying (CA) | agent; S167 snippet | partly | "$5M" is "reported" only | n/a | secondary | 1 | keep at low (LDA unchecked) |
| C4i: Banks quote "Your recklessness led to your chips ending up in the hands of our biggest adversary" (CA) | agent only | not seen | not verified in any text opened | n/a | none | 0 | **downgrade to paraphrase.** Remove the exact quote until it is checked against video |
| C4j: Warren's "double handful" / "should be prosecuted" (CA) | S5, S302 | yes | verbatim | yes | broadcast | 2 | keep |
| C5a: Huang "no evidence of any chip diversion" contradicted; "tall tales" (CA) | S114/S115 (snippets), S5, S302 | yes | the "no evidence" quote is undisputed by Huang at the hearing. "Tall tales" is agent-only | yes | news | 1 (O-HUANG-NOEVID) | keep the first part; **downgrade/remove "tall tales"** (unverified) |
| C5b: Huang did not believe Megaspeed was diverting (CA) | S301, S302 | yes | verbatim | yes | primary + broadcast | 1 speaker | keep |
| C6: no charge or finding against Huang/NVIDIA (CA/TA) | S3/S192, S6, S21 | yes | yes (absence) | as of 2026-12-05 | primary | multiple | keep |
| C8a: "willful blindness" (CA) | S1 | yes | verbatim | yes | accuser | 1 | keep (opinion) |
| C8b: 138/122 counts (CA) | S1 + repeaters | yes | count unverified; literal phrase absent from the 20 pages read; plausible in magnitude | yes | accuser | **1** | **downgrade:** "committee's undocumented count, one origin" |
| C8c: Huang admitted evidence of smuggling (CA); HFAC summary "admitted chips were diverted" (TA) | S1, S27, S156, S157, S303, S301 | yes | acknowledges smuggling occurs: yes (S303 p.70; S301). "Admits evidence" at the cited lines: not shown on p.15-16. "Admitted NVIDIA chips were diverted": no; he places the diversion downstream and denies NVIDIA's own shipments were diverted (S302) | yes | primary | 2 | keep the narrow claim; **downgrade the "admitted chips were diverted" framing** |
| C8d: lacks basic knowledge of Megaspeed (CA) | S1, S303 p.41-44 | yes | partly. Answers are granular registry and date items; privilege caution omitted | yes | primary | 1 | keep as "partly supported", with context |
| C8e: device access (CA) | S1, S25, S26 | pages unread | not verified | n/a | accuser + news | 1 | **downgrade:** rests on the accusers' framing |
| C8f: clearance (CA) | S303 p.31 | yes | substance yes; wording "not certain" / "don't know" | yes | primary | 1 | keep; fix the wording |
| C8g: routinely deletes messages (CA) | S303 p.75-76 | yes | yes | yes | primary | 1 | keep |
| C8h: Blackwells (CA) | S1 | pages unread | not verified | n/a | accuser | 1 | **downgrade:** committee's framing only |
| C8i: Meeks ballroom/H200 (CA) | S23 (snippet) | snippet | unverified | n/a | news | 1 | keep as untestable |
| TA 2026-02-26 Singapore outcome | S100, S178 → S190 | yes | yes | yes | primary | 1 | keep; upgrade to High (primary verified) |
| TA 2026-11-12 MHA "not investigated for espionage" | S190 | yes | yes | yes | primary | 1 | keep (verified) |
| TA 2026-11-21/24 AG Blanche "not a target" / "good corporate citizen" | S100 only | tertiary | not checked | n/a | tertiary | 0 primary | **downgrade** to Low (lead only) |
| TA 2026-11-24 IC briefing details; 2026-03-30 Rubio memo; 2022 Alibaba introduction | S100 | tertiary | not checked | n/a | tertiary (anonymous) | O-NYT-1029 family | keep at Low (already labelled) |
| TA 2026-12-03 row: Huang acknowledges smuggling; Warren "repeatedly lied"; Scott "clean-up crew or cover-up crew" | S301 | yes | verbatim (Scott: "you can be part of the cleanup crew or the cover-up crew") | yes | broadcast | 1 event | keep |
| TA sequencing obs. 1 (denial against notice) | S148/S192, S114, S302, S303 | yes | strengthened by Huang's own "sometime in 2024" | yes | primary | 2 | keep |
| TA sequencing obs. 2 ("rescission after NVIDIA lobbying"; "intense lobbying") | S178, S189 (snippet/paywalled) | snippets | the characterisations are the outlets' | n/a | news | 1 each | **downgrade** the characterisations (dates keep) |
| TA exclusion of "clearance revoked" | n/a | n/a | the lead persists: a YouTube title says Energy Sec. Wright said the clearance was lost (seen in search, unverified) | n/a | none | 0 | keep excluded; treat as a lead |

## 3. Contrary evidence
- Some of the accusers' wording holds up better than expected:
  - Warren's office's transcripts (S4, S5) are faithful to the broadcast record.
  - The committee's "deletes messages" and "did not report the relationship" excerpts match Huang's words.
  - Huang's own House testimony (p.70) dates NVIDIA's awareness of "diversion and smuggling" to 2024. That cuts against his May 2025 "no evidence" remark.
- Against the accusers' framing:
  - At the cited lines, Huang did not "admit evidence"; that wording is the committee's. The committee's page citations are off by 1-2 pages.
  - "Counted every one" is Warren's paraphrase.
  - The release omits Huang's sworn compliance statements and his counsel's privilege objection.
  - Huang's admissions are about downstream smuggling, not NVIDIA's own shipments.
  - Singapore states it never investigated Alice Huang for espionage.

## 4. Confidence and limitations
- **Medium.**
- I read about 23 of 253 transcript pages. The cited pp.17-18, 20-21, 35-36, 148-149, 212-213 and 238 remain unread, so C8e, C8h and items 5 and 9-11 rest on the committee's framing.
- The Senate check uses CNN's rush transcript, not official text or captions. Timestamps are CNN clock times.
- DOJ case releases (S13-S17) were not re-opened by me.
- Wayback could not be reached, so nothing is archived.
- No legal conclusions are drawn.

## 5. Next best research action
From an environment that can reach `html.scribdassets.com`, or with a downloaded PDF of S2, extract the full text of all 253 pages. Then:
- read pp.17-18 (the exact smuggling concession), pp.35-36 (device access), 20-21, 148-149, 212-213 and 238;
- run a reproducible phrase count by speaker to test "138/122";
- archive S1, S2, S4, S5, S190 and S191 in the same session.

## Addendum 2026-12-06: supplied briefing (S500)

Scope: provenance and independence of `supplied/NVIDIA_China_Export_Briefing.md` (ledger S500; SHA-256 unchanged, 87742a52...4ab8f). The briefing's own IDs are written "brief S27" etc. New ledger rows: S600-S614.

**Access this round.** No Nimble tools were available in this session. sec.gov, govinfo.gov, democrats-foreignaffairs.house.gov, theinference.org and techi.com were all blocked (curl: proxy 403 "no rule allows this host"; WebFetch: ENOTFOUND). WebSearch worked, so every check below rests on **search-index snippets and search summaries, not full-text reads**. That limits every grade to "corroborated", not "verified".

### 1. Findings

| Brief source | What the brief attributes to it | Exists | Supports exact claim | Date/context OK | Primary? | Origin | Grade |
|---|---|---|---|---|---|---|---|
| brief S27 (8-K, CEO transition) | Huang resigns 2026-11-12; Kress interim CEO | yes (EDGAR URL in index; S600/S601) | yes, per snippet | **minor mis-date:** resignation effective **2026-11-11**; 11-12 is the filing date. The URL is the Ex-99.1 press release, not the 8-K cover (nvda-20261111.htm) | yes (subject) | O-NVDA-CEO-1111 | B: corroborated, not read |
| brief S28 (8-K, reinstatement) | Reinstated 2026-11-22; filed 2026-11-23 | yes (S602) | yes: "reinstated ... effective immediately" | consistent (file name nvda-20261122). The case report's "11/23" is likely the filing date | yes (subject) | O-NVDA-CEO-1122 | B: corroborated by snippet only. No independent press found by this search; Item 5.02 not confirmed |
| brief S21 (CFO commentary Q3 FY27) | $2.4B China DC Hopper shipments; $107.6B DC; $115.8B total; Q4 $130.0B with no China DC compute | URL not opened; same accession has q3fy27pr.htm (S614) | totals and outlook: yes (S614). $2.4B: yes as **call statement** via wire report (S613), not seen in the commentary text | yes. Arithmetic checks (2.23%, 2.07%) | yes (subject) | O-NVDA-Q3FY27 | B-: partly corroborated |
| brief S18 (91 FR 1684) | Case-by-case for TPP < 21,000 / DRAM < 6,500 GB/s, China/Macau, nine certifications, U.S. third-party testing | yes (govinfo index; S603) | thresholds, policy shift, testing: yes. The nine certifications were not individually checked | yes (published and effective 2026-01-15; BIS announced 2026-01-13, ledger S136) | yes | O-BIS-H200 | A-: metadata verified via index |
| brief S26 (remote-access IFR) | Effective 2026-11-19; five-country licenses; remote access; AI Diffusion rescinded; H200 policy retained; comments 2027-01-19 | yes (multiple law-firm summaries; S604-S606) | core claims: yes. "H200 case-by-case retained", D:1/D:4/UAE presumption of approval, FR Doc 2026-23529 and RIN 0694-AK50 not confirmed | released **2026-11-16**, published/effective 2026-11-19, which reconciles with ledger S147. Comment date conflict: 01-19 vs 01-18 | yes | O-BIS-1116 | B+ |
| brief S22 (House PDF) | License-level records as of 2026-05-11; Alibaba, Tencent, Tesla rows; **8-chip approval dated 2026-04-16** | **could not open.** The exact file name gets zero search hits | totals (879,868 / 3,444,160 / 21 applications / "Approved, not shipped" / Tencent 445,000 applied 2025-12-19) corroborated by secondary reports. **The 8-chip 2026-04-16 entry is found nowhere** | see release attribution below | primary but unread (by the brief and by me) | O-HFAC-ECRA-1119 | C: existence of the URL unverified; attributed content partly corroborated secondhand |
| brief S29 (The Inference) | Alibaba 948,950 requested / 75,000 approved / none shipped | page not surfaced in search; existence unverified | figures corroborated by other outlets (S612) | yes | no (relay) | O-HFAC-ECRA-1119 | C+: figures OK, page unverified, lower-tier outlet |
| brief S30 (TECHi) | Tesla Shanghai 4,000 (app. 2026-03-16); Li Auto 8,260; Great Wall 4,800; BYD 4,000 | yes (S611) | totals yes; Tesla mentioned. **Tesla 4,000, Li Auto, Great Wall not in snippet.** BYD 4,000 appears only in S612 | yes | no (relay) | O-HFAC-ECRA-1119 | C: automaker figures unverified |

**Who released brief S22.** News coverage (S608 and the aiweekly/fourweekmba results) attributes the 2026-11-19 public release to **HFAC Chairman Brian Mast (majority)**, invoking ECRA's chairman authority. Ranking Member **Gregory Meeks (minority)** said the disclosure was approved by unanimous consent. The records trace back to an ECRA demand by **Meeks and Sen. Warren on 2025-12-22** (S609), and they received the first license data in March 2026 (S610). The cited URL sits on the **minority's** website. That fits a minority-hosted copy, but I could not confirm the PDF's letterhead, its issuer, or that the file exists. So brief S22's publisher line ("House Foreign Affairs Committee") is plausible but unverified. The briefing's line "Chairman releases" matches the news. No Meeks press release on the release was found. His quote is secondhand.

**Independence collapse (key late-2026 claims).**
- O-HFAC-ECRA-1119: brief S22, S23 (CNBC), S24 (Yahoo), S29 and S30, plus S608, S611 and S612. **One origin.** Five citations count once, and that origin was never read by the briefing.
- O-NVDA-Q3FY27: brief S21, S25 (TechCrunch) and the NVIDIA statement in brief S24, plus S613 and S614. **One origin: the subject's own disclosure.**
- O-NVDA-CEO-1111 and O-NVDA-CEO-1122: brief S27 and S28. Subject filings. These now give primary-filing corroboration to ledger S100/S183 (O-WIKI, O-GU-TL) on the resignation and reinstatement.
- Government origins: brief S18 = O-BIS-H200 (ledger S136); S26 = O-BIS-1116 (ledger S147); S16/S36 = O-H200 (ledger S134); S13/S31 = O-15PCT (ledger S124); S01 = O-8K-2022 (ledger S101); S03 = O-BIS-2022 (S102); S09 = O-BIS-AID (S107); S10 = O-8K-2025 (S109); S15 = O-NVDA-10K26 (ledger S21, same URL).
- Net: the briefing's late-2026 narrative rests on **three origin families**: NVIDIA disclosures, BIS/White House actions, and one HFAC release. Only the last is independent of both the subject and the executive branch, and it is secondhand.

### 2. Overall rating of S500: **Medium-low as evidence; useful as a finding aid**
- For:
  - It is internally consistent. The 33 timeline rows match its "33-event dataset", and its percentages check out.
  - Every brief source I could locate exists, and its core figures are corroborated.
  - It labels its own weak points openly: the PDF was not read, the 8-chip entry is unverified, and the dates are application dates rather than approval dates.
  - It corrects an upstream "client brief" in places (the 8-K date).
  - I found **no sign of fabricated sources**.
- Against:
  - Authorship, client and conflicts are unknown.
  - It is a second-layer compilation of an unseen "client brief" and dataset. Internal event IDs such as "E02" and "E04" leak through, and events.csv and the appendix are missing.
  - It claims primary sources were "all read directly", which cannot be checked.
  - Two mis-labels: the resignation date uses the filing date, not the effective date, and brief S27 points to the exhibit rather than the 8-K.
  - It carries an 8-chip license that no source shows.
  - Its license-level data rests on lower-tier relays (The Inference, TECHi).
- **Do not cite S500 for any fact. Cite the underlying primary instead.**

### 3. Contrary evidence
- A search summary cites an FT report that ByteDance and Tencent each had about 10,000 H200s by August 2026. If true, this complicates the briefing's "none shipped" framing for later dates. The "none shipped" claim is valid only as of the 2026-05-11 snapshot. The FT report itself was not opened.
- One outlet reports an NVIDIA application for 610,000 chips for Alibaba, against the briefing's 948,950. This is unresolved.

### 4. Confidence and limitations
- **Medium-low.**
- No primary page was opened this round. All checks come from search snippets and summaries.
- Wayback, one attempt on 2026-12-06: web.archive.org returned HTTP 000 (unreachable), and the archive.org availability API returned HTTP 429. **Nothing archived.**

### 5. Next best research action
From an environment with sec.gov and house.gov access, or through Nimble Extract:
- Open the S607 PDF and record the letterhead and issuer.
- Check whether an NVIDIA H200 row for 8 chips dated 2026-04-16 exists.
- Check the Alibaba, Tencent and Tesla date columns: application or approval.
- Then read S600, S602 and the CFO commentary (brief S21) in full, and archive all four.
