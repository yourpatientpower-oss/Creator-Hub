# Grift Detective Investigation Report

**Case ID:** GD-20261205-jensen-huang
**Subject:** Jensen Huang, CEO of NVIDIA, and, as a second subject, his accusers in Congress
**Investigation date:** 2026-12-05
**Scope / jurisdiction:** United States (export controls, DOJ, Commerce/BIS, Congress), with Singapore and China where relevant. 2022 to 2026-12-05.
**Question investigated:** Are the accusations against Huang/NVIDIA supported by evidence? They concern (a) chip smuggling to China, (b) the Alice Huang / Megaspeed "spy" matter, (c) the Senate Banking hearing of 2026-12-03 and (d) the closed-door House transcribed interview of 2026-12-01. Or are they unsupported, overstated or performative?
**Materials reviewed:** Four module files (claim-auditor, timeline-analyst, countercase-analyst, source-auditor) and the source ledger (about 150 rows, S1-S307).
- Primary sources opened directly: the DOJ-Commerce Megaspeed statement (S3/S192); the Senate Banking hearing page (S193); the House committee releases (S1, S194, S202, S207); Warren's office transcripts (S4, S5); NVIDIA's late-filing notice (S6); Singapore MHA statements (S190, S191); NVIDIA's 2026-11-30 compliance release (S200).
- The released 253-page House transcript, as a DocumentCloud text layer (S203). Pages 1-45 were read in full, about 25 further passages were read in targeted fashion, and the whole text was keyword-searched. About 23 pages were separately read from the Scribd render (S303).
- CNN human rush transcripts of the Senate hearing broadcast (S301, S302).
- **Verification round (coordinator, added the same day):** the official 253-page transcript PDF from the Select Committee's own server (S400; SHA-256 recorded), with all 253 pages converted to text (140 from the text layer, 113 by OCR). The pages that had been unverified were read, and the quotes taken from scanned pages were checked against the page images. Also the Tech Policy Press transcript of the Senate hearing (S401, user-supplied), read in full.

**Research limitations:**
- **Modules.** Four of seven modules ran: claim-auditor, timeline-analyst, countercase-analyst and source-auditor. money-mapper, harm-accountability-analyst and pattern-analyst were skipped at the user's request to limit usage, and their questions were folded into the others. Sections 4, 6 and 8 below are therefore thinner than in a full run.
- **House transcript.** The coordinator has the official PDF (S400). The verification round read the disputed and previously unverified pages and ran a phrase count over all 253 pages, but no one has read the transcript cover to cover. 113 pages are OCR, which can drop or garble words, so the phrase count may undercount slightly.
- **Senate hearing.** No official transcript or caption file was reachable. Quotes were checked against CNN's broadcast rush transcript (S301, S302) and the Tech Policy Press transcript (S401). S401 is machine-generated and ends partway through Sen. Kim's questions, so later questioners (including Banks) are covered only by CNN and news reports.
- **Archives.** The Wayback Machine (web.archive.org) was still unreachable after the network change, so no source has been archived. The official PDF's SHA-256 hash is recorded in S400 so the copy can be checked later.
- **Indirect reading.** Many secondary rows (DOJ case pages, lobbying figures, bill cosponsor lists, the AG Blanche statements, the FBI/CIA assessments) were read through a Nimble search agent or as snippets. Each is marked in `sources.md`.
- **Post-training events.** All events in this case fall after the coordinating model's training data. Nothing here rests on prior knowledge.

## 1. Executive finding

The record does **not** support the gravest accusations. No court, prosecutor or regulator has charged or found against Huang or NVIDIA on smuggling or espionage. Every DOJ smuggling case reviewed names third parties. No primary source says Alice Huang is a spy: that claim traces to anonymous sourcing in a single NYT report, and agencies reportedly disagree on it.

The record **does** support a narrower set of serious facts, mostly in Huang's own sworn words and NVIDIA's own filings:
- His 2025 public statements that there was "no evidence of any AI chip diversion" were wrong as spoken. He testified that NVIDIA "started to learn about diversion and smuggling" in 2024.
- He hid his relationship with Megaspeed's CEO from the compliance staff who were screening Megaspeed.
- He kept in contact with her into mid-2026.
- He routinely deletes messages.

The accusers' *presentation* was partly performative: the questioners sponsor the bills, the timing ran against the NDAA deadline, and the committee's excerpts were selective. But their core factual premises held up under oath.

**Verification round (same day):** the official House transcript and an independent Senate transcript confirmed these findings without changing them. The committee's "138 I do not recall" count is roughly right, but its "122 I don't know" count was not reproduced (about 85 in Huang's own answers). See section 13.

**Key uncertainty:** Huang's state of mind, meaning whether the false statements were knowing. Several bodies are positioned to settle it, and all are still open: the DOJ Megaspeed probe, NVIDIA's board review, a reported SEC inquiry and a California AG subpoena.

## 2. How the operation works

This was not a grift operation. It is a dispute over whether a company's export compliance and its CEO's candour failed. The documented mechanics are these:
1. Under U.S. export controls, NVIDIA's top GPUs need licences to go to China (2022 onward).
2. NVIDIA sells through server makers and resellers, not directly to cloud firms like Megaspeed (S203 p.145, OCR).
3. Third parties diverted servers containing NVIDIA chips through Singapore, Malaysia and Thailand to China. DOJ has 17 defendants in six investigations (S192).
4. Commerce opened a Megaspeed probe in 2024 and asked NVIDIA for Megaspeed records in May 2025. NVIDIA put Megaspeed on its no-sell list in June 2025 (S192).
5. Huang meanwhile publicly denied any evidence of diversion (May and November 2025) while lobbying against new export restrictions (S114, S133, S218).
6. He had an undisclosed relationship with Megaspeed's CEO, Alice Huang. When it surfaced in October and November 2026 alongside anonymous espionage claims, it triggered his resignation (effective 11/11, announced 11/12) and reinstatement (board action 11/22, announced 11/23; see section 14), and then the House interview, the Senate hearing and a push for chip bills in the NDAA, all in the same week (S100, S183, S194).

## 3. Claim audit

All statuses below reflect the source-auditor's downgrades and the countercase cross-checks.

| ID | Claim | Evidence for | Evidence against | Status | Confidence |
|---|---|---|---|---|---|
| C1 | Huang/NVIDIA took part in or knowingly enabled smuggling | NVIDIA chips were smuggled by others (S13-S17, S192). Huang concedes smuggling happens (S203 pp.66-68; S301) | All DOJ cases name third parties. NVIDIA put Megaspeed on its no-sell list in 6/2025 (S192). Huang testified that NVIDIA supplied evidence for the Supermicro indictment (S203 pp.64-66; not yet confirmed by the court record) | **Unsupported** as to Huang/NVIDIA. Third-party smuggling is **supported** | Medium |
| C2 | NVIDIA's controls were deliberately weak | Material weaknesses disclosed by NVIDIA, including unreported relationships and hotline reports not escalated (S6). Sales continued after the 2024 probe began (S192) | The weaknesses concern financial-reporting controls, not export findings. The no-sell listing, site visits and Fleet Intelligence tracking all date from 2025 (S200, S203 pp.28, 50-51) | **Partly supported** (gaps). **Unsupported** that they were deliberate | Medium |
| C3a | Undisclosed relationship with Megaspeed's CEO | Huang under oath: disclosure to the government "Not that I recall" (S303 p.34). "Nobody knew about my personal relationship with Alice" (S203 p.117). NVIDIA disclosed the reporting failure itself (S6) | None | **Supported** | High |
| C3b | Alice Huang is a Chinese spy | Anonymous U.S. officials (NYT 10/29, origin O-NYT-1029). A Rubio memo reportedly says so | Singapore MHA: "not investigated for espionage" (S190, opened). This is neutral on whether she is a spy, and the same statement says she gave police inaccurate information. The FBI reportedly assessed she was not an asset (S225, via agent). No charge | **Unsupported on the public record.** It cannot be tested publicly | Low |
| C3c | Huang was the target of an intelligence operation; device access | **Image-verified (S400 pp.35-36).** Asked "Did Alice Huang ever have unmonitored access to any of your devices?" he answered "I don't believe so." Asked whether he ever fell asleep or stepped out of a room where his devices were and she had access, he answered "Yes": "I believe in Shanghai", "I believe in 2024." The devices were "a PC and a smartphone" holding nonpublic NVIDIA information ("Yes"). In the Senate he answered Kennedy's "you gave Ms. Huang … unsupervised access to your phone and to your computer, didn't you?" with "I did not, sir. However, I needed to be more careful" (S401). These answers are **consistent as worded**: he denies *giving* access but concedes the *opportunity* | Congressional staff were reportedly told there was no evidence the Chinese intelligence service directed the affair (S100). Sourcing is anonymous | Device-access opportunity **supported** (OCR pages). Being the target of an operation is **untestable** | Low-Medium |
| C3d | Huang passed sensitive information or acted as an agent | None found. Named accusers do not allege it | Huang under oath: never provided sensitive information, and she never asked him to lobby on export policy ("Absolutely not", S203 pp.14, 31, 87) | **Unsupported** | Medium |
| C4a | Warren: Huang "lied" that there was no evidence of smuggling | The statement was false as spoken. Huang dates NVIDIA's awareness of diversion to 2024 (S203 p.70) and agrees he had evidence by early 2026 (pp.67-68) | Huang says it concerned Megaspeed and NVIDIA's own responsibility (S203 pp.66-67, 144; S5, S234). Warren cut off his explanation at least three times (S5, S302) | **Partly supported** (false). A *knowing* lie is unproven | Medium |
| C4b | Warren: he lied that he "counted every one" of Megaspeed's chips | Megaspeed is under DOJ criminal probe (S192) | **Confirmed by two independent transcripts (S401) and the full transcript (S402):** the only words Warren marks as Huang's quote are "studied all the deployments of our GPUs". She then says "And you counted every one" and, later, "you said, I counted every one of those chips, and I know where they went" (S402 [46:50], [47:43]). In her opening she says he "quote, counted every one" (S402 [24:21]). Van Hollen repeats it as "studied all of mega speed's deployments … and counted every single one" (S402 [90:21]). **Corrected 2026-12-06:** the earlier note that Warren "dates the interview inconsistently" is withdrawn. S402 shows she cites two different Bloomberg interviews: November 2025 ("chased down every single concern") and one "two months ago" (about October 2026, which Van Hollen also gives) for "studied all the deployments". The October 2026 interview itself was not opened. The Shanghai claim is press-only | **Downgraded.** No text opened shows Huang saying "counted every one"; it is presented as his words by two senators. The substance is untestable | Low |
| C4c | Licence filings said China's military was unlikely to depend on U.S. chips | Statement confirmed (S5, S302). The committee's release of BIS licence records shows every NVIDIA and AMD application rated diversion risk "low", and all but two NVIDIA H200 applications named Maginfra/Beijing New Matrix as possible installers (S571, S510; S400 pp.166-167) | The sales were Commerce-licensed. **Updated 2026-12-06:** the only traceable source for "nearly a million" is the 879,868 chips **approved** (of 3,444,160 requested) across NVIDIA **and AMD** licences, mostly unshipped (S571, S510, S522). Read that way, "sold nearly a million" is **contradicted** | **Partly supported** (the filings' "low" risk ratings exist). Calling it a lie is opinion. The "sold nearly a million" figure is contradicted as worded | Low-Medium |
| C4d | He "lied about his affair with a suspected Chinese spy" | Non-disclosure is documented (S6, S203 p.117) | No affirmative false statement found | **Partly supported** (non-disclosure only) | Medium |
| C4e | A "deliberate strategy" of selling to front companies | Megaspeed bought billions in NVIDIA hardware (S203 p.25) | No finding that Megaspeed is a front company. Megaspeed was cut off in 6/2025. No evidence of intent | **Unsupported** | Medium |
| C4f | Commerce "muzzled" Megaspeed investigators | Anonymous reporting (S30). Huang testified that his GC contacted Commerce after Alice Huang's detention (S301) | Denied by DOJ/Commerce (S192) and by Lutnick's spokesman | **Untestable / disputed.** Lutnick is reportedly due to testify 12/17 | Low |
| C4g | Donations bought access and his reinstatement | **Huang under oath (S402):** NVIDIA gave $25M to the ballroom ("not for President Trump's ballroom, for United States' ballroom", [116:33]) and "I believe we did" give $1M to the inaugural fund ([85:56]). During the 11 days he was out, Trump called him twice ("he would be delighted if I would come back", [73:49]) and Vance once, offering the board "access to the administration" and assurances that his return "would not pose a national security risk and that the Justice Department felt that there's no evidence" against him ([75:32]) | He denies paying $1M for the Mar-a-Lago dinner ([85:43]) and denies any expectation of return ("Absolutely not", [64:40]; [77:42]). FEC and inaugural filings not checked | **Partly supported:** the donations and the administration's intervention in his reinstatement are now documented by his own sworn account. That they *bought* anything is **untestable** | Medium (facts) / Low (exchange) |
| C4h | NVIDIA lobbied against the chip bills | LDA filings list GAIN AI, Chip Security and AI OVERWATCH; $4.97M in 2025 (S218-S221, via agent) | Lobbying is lawful | **Supported** (lawful conduct) | Medium |
| C4i | Banks: "recklessness" put chips in adversaries' hands | Factual premise: third-party diversion (C1). **Quote found (S402 [165:41]):** "Your recklessness led to your chips ending up in the hands of our biggest adversary." The transcript places these words inside a turn it labels "Speaker 216", between Huang's answers; the exchange context makes Banks the speaker | Found in one transcript of unknown origin with known speaker-label errors; not in S401, which ends before Banks | **Quote located (single source; speaker inferred from context).** It is opinion | Low-Medium |
| C4j | Warren: the conduct would violate multiple laws; he "should be prosecuted" if crimes are found | Quote verified (S5, S302) | No charge or finding | **A senator's conditional legal opinion, not a finding** | High |
| C5a | Huang: "no evidence of any AI chip diversion" (5/2025) | n/a | Third-party convictions and pleas (S13, S130). His own later testimony (S203 pp.67-70). The "tall tales" quote is unverified and dropped | **Contradicted** | High |
| C5b | Huang: never sold to a customer he believed was diverting; believed Megaspeed was not diverting | No-sell action in 6/2025 (S192). Site visits found "no substance" (S203 pp.28, 171) | Commerce flagged Megaspeed to NVIDIA by 5/2025 (S192). Board review open (S6) | **Untestable** (state of mind) | Medium |
| C6 | Any formal charge or finding against Huang/NVIDIA on C1-C4 | n/a | None found in DOJ, SEC or NVIDIA filings, or in committee sources. DOJ subpoenas reportedly treat NVIDIA as a witness (S29) | **Contradicted** as of 2026-12-05. This rests on absence of evidence, and the probes remain open | Medium-High |
| C7 | The accusations are performative | Questioners sponsor the bills (S212-S217). The transcript release urges legislation by year end (S194). A same-day selective summary (S202). Timing against the NDAA deadline (S168) | The bills and letters predate the scandal by up to about 18 months. The coalition is bipartisan. Core premises are confirmed under oath. No competitor lobbying *for* the bills was found | **Partly supported** as to framing and timing. **Unsupported** that the accusations are baseless | Medium |
| C8a | "Willful blindness" | Many non-answers on substantive questions (S203 pp.17-23, 41-44) | A characterisation, not a finding | Opinion | n/a |
| C8b | "I do not recall" 138 times and "I don't know" 122 times | **Full count over all 253 pages (S400; script in the verification note below).** In Huang's attributed answers: "I don't recall" 63, "Not that I recall" 59 (recall family **122**), plus "Not to my recollection" 8; "I don't know" **85**, plus "Not to my knowledge" 9. Counting every speaker: recall family about 143-153, "I don't know" 103. The recall figure is in the committee's range | The literal phrase "I do not recall" appears in no answer, so the committee's label merges several phrasings. **The "122 I don't know" figure was not reproduced:** about 85 in Huang's answers and 103 across all speakers, though OCR could undercount a little. Many non-answers followed leading or off-scope questions (S203 pp.23-27, 32, 37-38) | **Partly reproduced.** The recall count is about right in substance, the "I don't know" count looks overstated, and both blend evasion with question design | Medium-High |
| C8c | He admitted evidence of smuggling; "admitted chips were diverted" | **Verified on S400:** p.17, asked whether NVIDIA chips are being smuggled to China, he says "I see reports of it. And I'm not denying it." p.66: "I don't dispute that there is smuggling." p.67: "I acknowledge that there are chip diversion and smuggling." pp.67-68: he agrees that by early 2026 he had evidence of chip diversion into China ("That's correct") | He places diversion downstream of NVIDIA's customers and denies NVIDIA's own shipments were diverted (S302). The minority leader contradicted himself on this point (S207 vs S209) | **The narrow claim is supported.** "Admitted NVIDIA chips were diverted" overstates it | Medium |
| C8d | Lacks basic knowledge of Megaspeed | Could not answer on Megaspeed's ownership, affiliates or volumes (S203 pp.17-19, 41-44) | Many of the questions were granular registry and date items. The release omits counsel's privilege caution (S303 pp.43-44) | **Partly supported** | Medium |
| C8f | Unsure whether he holds a clearance or reported the relationship | "I'm not certain, sir"; "Not that I recall" (S303 pp.31, 34) | None | **Supported** (with wording corrected) | Medium |
| C8g | Routinely deletes messages | "On a routine basis, I remove messages" (S303 p.75) | No preservation duty or violation shown. He committed to preserving messages going forward (S207) | **Supported.** The implied wrongdoing is unshown | Medium |
| C8h | Blackwell / China-training answers | **Verified on S400, but on pp.219-220 and 247, not the cited pp.212-213 and 238.** On whether NVIDIA supports Chinese labs training on Blackwells: "I don't know for a fact. I have no direct knowledge," calling it hypothetical, and adding that Chinese firms can rent Blackwells from U.S. clouds in Southeast Asia ("theoretically, what you're saying is possible"). On selling Blackwells to China: "It would be good for America. It'd be good for Nvidia," conditional on the U.S. government allowing it and China reopening its market | Policy advocacy is lawful. The committee's citation is off by about 7-9 pages here | **Supported** as a description of his testimony. No wrongdoing implied | Medium |
| C8j | Tension between his Senate and House answers on Megaspeed red flags | Senate: "No red flags from our work with Megaspeed was ever raised to me" (to Kennedy, S401; S402 [96:29]). He told Rounds he learned of the Commerce probe of Megaspeed "sometime in 2024" (S401; S402 [65:26]). **New in S402:** he testified that Teter put Megaspeed on the no-ship list because "we got the impression they did not want us to look at some of the boxes" ([67:59]–[68:25]); that he learned this reason only between the House interview and the hearing ([151:20]); and, asked whether he knew before June 2025 that Megaspeed was suspected of diversion, "I believe so" ([151:45]). In the House he could not recall viewing or being briefed on any Megaspeed diligence (S400 pp.17-18). He dined with Alice Huang in Taipei on 2025-05-22 (S400 p.144) | He distinguishes the investigation from "red flags" in NVIDIA's own work, and the refusal reached Teter, not him. NVIDIA's site visits found the claims unsubstantiated (S401; S400 pp.28, 171) | **Documented tension, strengthened:** a customer resisting inspection is a red flag within NVIDIA, though his words were that none was raised *to him*. Not a proven contradiction | Medium |
| C4k | NEW (S402). Huang misled NVIDIA's board about his relationships (Sen. Blunt Rochester, citing Wired and the WSJ) | Reported: he denied an inappropriate relationship with a Megaspeed executive when the board asked last year (Wired, as cited at S402 [148:57]); the board reportedly found a lack of candour (WSJ, as cited) | Under oath: "I did not volunteer my affairs to the board"; "The board did not ask me directly until recently" ([149:29]–[149:43]); he resigned and was not asked to ([95:08]). Wired and WSJ not opened | **Untestable** here: press reports against his sworn denial | Low |
| C4l | NEW (S402). NVIDIA stopped disclosing Singapore revenue to hide diversion risk (Sen. Alsobrooks) | July 2025 filing showed Singapore at 22% of revenue; the October 2025 filing dropped that line (as stated at S402 [170:51]) | Huang: Singapore is "a billing and procurement entities hub", and much of that revenue's destination is the U.S. ([172:11], [174:04]). The filings were not checked | **Untested.** The filings could settle the factual part; the motive is the senator's inference | Low |
| C3e-add | NEW (verification round). He relied on legal advice not to report the relationship for his clearance | Senate, to Cortez Masto: "My understanding is that I did not have to disclose Alice in the form. I had a conversation with my attorneys and they had advised me so." He recalls "seeing a video" but not a security briefing (S401) | Whether that advice was correct is unknown | **Supported** as his sworn account (previously news-only). Whether a legal duty applied is still untestable | Medium |
| C8i | Meeks: the ballroom donation was linked to the H200 approval | About one month apart | Huang denies any link | **Untestable** | Low |

## 4. Money and incentives

The money-mapper module was skipped, so this section is limited.
- **Documented:**
  - Megaspeed revenue to NVIDIA was "roughly a few billion dollars" (S203 p.25).
  - NVIDIA took an H20 charge in 2025 (S109), so China access was worth a great deal to it. *(Corrected 2026-12-06, see section 14: $5.5B was the expected charge; the booked figure was about $4.5B, S528.)*
  - The U.S. government set a 15% and then a 25% take on licensed China sales (S124, S134), giving it a financial stake of its own. *(Corrected 2026-12-06, see section 14: the 15% arrangement was never formalised (S529), and the 25% is a Section 232 tariff on the chips (S524, S525), not a revenue share. Huang called it a Commerce "license fee" in the House, S400 pp.166-167.)*
  - NVIDIA spent $4.97M on federal lobbying in 2025 and $4.69M through Q3 2026, with filings naming the chip bills (S218-S221, via agent).
- **Confirmed by Huang under oath (S402, added 2026-12-06):** NVIDIA's $25M ballroom donation and, "I believe", a $1M inaugural donation. He denies paying $1M for the Mar-a-Lago dinner. FEC and inaugural records were still not checked.
- **Accusers' incentives:** they sponsor bills the hearings advanced (C7). An advocacy group, Americans for Responsible Innovation, sent questioners suggested lines of questioning (S224); its funding was not researched.
- **Unknown:** campaign contributions to the accusers from NVIDIA's competitors (a limited search found none); any quid pro quo.

## 5. Timeline

Key rows only. The full chronology is in `modules/timeline-analyst.md`.

| Date | Event or claim | Source | Significance | Confidence |
|---|---|---|---|---|
| 2022-10-07 | BIS advanced-chip rule | S102 | Baseline controls | High |
| 2024 (Sept) | Commerce opens Megaspeed probe | S192 | U.S. concern predates Huang's denials | High |
| 2024 | NVIDIA "started to learn about diversion and smuggling" (Huang under oath) | S203 p.70 | Undercuts the 2025 denials | Medium-High |
| 2025-05 | Commerce requests NVIDIA's Megaspeed records | S192 | NVIDIA on notice | High |
| 2025-05-17 | Huang: "no evidence of any AI chip diversion" | S114 | C5a, false as spoken | High |
| 2025-06 | NVIDIA no-sell lists Megaspeed; Alice Huang interviewed (6/24) | S192, S190 | Compliance action before any public accusation | High |
| 2025-11-20 | Huang: "found no diversion" | S133 | Second denial | High |
| 2026-02-26 | Singapore: insufficient evidence on Alice Huang's declaration offences; warning issued | S190 | Only formal outcome about her; not espionage | High |
| 2026-03-19 | SDNY indicts three (Supermicro co-founder) for about $510M of diverted servers | S138 | Huang says NVIDIA supplied the evidence | High (indictment) |
| 2026-10-29 | NYT spy report, from anonymous officials | S100, S143 | Start of C3, 5 days before the midterms | High (that it was reported) |
| 2026-11-12 | Huang resigns (effective 11-11 per 8-K snippets, S540/S600); Singapore MHA: "not investigated for espionage" | S183, S190 | | High |
| 2026-11-17 | DOJ-Commerce Megaspeed statement; NVIDIA board creates an export oversight committee | S192, S153 | | High |
| 2026-11-23 | Huang reinstated (board action 11-22, announced 11-23; S542/S602); Megaspeed added to the Entity List | S100 | | High |
| 2026-12-01 | House transcribed interview; same-day majority "Top Five Takeaways" | S194, S202 | C8 | High |
| 2026-12-03 | Scott clears chip bills for the NDAA; Senate Banking hearing | S168, S193 | C4; C7 timing | High |
| 2026-12-04 | House transcript released, urging legislation by year end | S194 | C7 timing | High |

## 6. Patterns and tactics

The pattern-analyst module was skipped. The coordinator noted these patterns from the module files:
- **Overbroad public denials while lobbying** (May and November 2025). Counterevidence: the narrower Megaspeed-specific reading Huang now offers, and the June 2025 no-sell action.
- **Selective excerpting by accusers.** The committee release omits the Supermicro cooperation, the site-visit findings, Fleet Intelligence, "we support many elements" of the bills, and counsel's privilege objection. Warren's office put "counted every one" in quotation marks as if Huang said it. Counterevidence: Warren's office transcripts are otherwise faithful to the broadcast record, and the committee's "deletes messages" and "did not report" excerpts match the transcript.

## 7. Risk matrix

| Dimension | Score / Unknown | Rationale | Counterevidence |
|---|---|---|---|
| Knowing participation in smuggling | Low (on public record) | No charge; all cases name third parties; no-sell action | Open DOJ probe and board review |
| Export-compliance failure (institutional) | Medium | Sales continued after the 2024 probe; NVIDIA's disclosed material weaknesses | Supermicro cooperation (unconfirmed); 2025 controls |
| Candour / misleading public statements | Medium-High | 2025 denials contradicted by his own sworn timeline | State of mind not adjudicated |
| Counterintelligence exposure | Medium (risk, not harm) | Concealed relationship; unattended devices; contact into 2026 | No public evidence information passed; FBI reportedly doubts the spy claim |
| Espionage (Huang as agent) | Low / Unknown | No evidence; denied under oath | Classified record unavailable |
| Accusers overstating | Medium | "Lied", "deliberate strategy", the spy framing, a misattributed quote, selective excerpts | Core premises confirmed under oath |

## 8. Harm and accountability

The harm-accountability module was skipped. Covered elsewhere:
- **Documented harm:** NVIDIA chips reached China in breach of U.S. controls through third parties. That is national-security harm as U.S. law defines it, not consumer harm.
- **Potential harm:** counterintelligence exposure from the concealed relationship.
- **Responses:**
  - Resignation, then reinstatement.
  - A board export-control oversight committee and a new Chief Compliance Officer.
  - Mandatory Fleet Intelligence for non-U.S. cloud providers (S200).
  - A commitment to preserve messages going forward.
- **Formal findings:** none against Huang or NVIDIA on these matters. China's SAMR made an unrelated preliminary antitrust finding (S126).
- **Open:** the DOJ Megaspeed probe, NVIDIA's board review, a reported SEC inquiry, a California AG subpoena and a shareholder class action.

## 9. Strongest countercase

The best-fitting account that does not involve wrongdoing by Huang combines four elements:
1. **Third-party diversion** through a multi-tier sales channel, at the server-maker and reseller layer.
2. **A CEO who delegated export compliance** to his general counsel and had poor situational awareness. The transcript shows he did not know why Megaspeed was put on the no-sell list (S203 pp.117, 172).
3. **Overbroad denials made while lobbying.** They were false as spoken, but not shown to be knowing.
4. **A personal-conduct and governance failure** (the concealed relationship), separate from any export crime.

This account fits the documented facts. It does **not** clear Huang. It equally fits wilful indifference to red flags at a multi-billion-dollar customer, and the record cannot tell the two apart.

The four countercase questions:
- **Strongest evidence against the accusations:** no charge; third-party-only cases; the June 2025 no-sell action predating any accusation; sworn testimony of Supermicro cooperation; anonymous sourcing behind the spy claim.
- **Benign explanation:** delegated compliance plus overbroad lobbying-season statements, as above.
- **What would change the conclusion:**
  - *Toward the accusations:* a target letter or charge; a board finding of export violations; 2024-25 internal documents showing knowing sales to diverters; declassified intelligence that information passed; the Teter transcript contradicting Huang.
  - *Toward Huang:* the SDNY Supermicro docket confirming NVIDIA supplied the evidence; the DOJ probe closing without action; the Teter transcript matching Huang's account.
- **Distortions:**
  - The spy claim and the "138" count each trace to a single origin.
  - Both sides selected excerpts.
  - Hearing video is available only in dramatic clips.
  - Interested parties sit on both sides: Trump, AG Blanche and China's foreign ministry on the defense side; bill sponsors on the accusing side.

## 10. Conclusion

- **Established:**
  - Third parties smuggled NVIDIA chips to China.
  - No charge or finding exists against Huang or NVIDIA.
  - Huang's 2025 "no evidence" statements were false as spoken. He testified the company learned of diversion in 2024.
  - He concealed a relationship with Megaspeed's CEO from compliance staff and kept contact into mid-2026.
  - He routinely deletes messages.
  - NVIDIA lobbied against the chip bills.
  - *(Added 2026-12-06, S402.)* Trump called Huang twice and Vance once while he was out, and Vance offered the board administration assurances about his return. NVIDIA gave $25M to the White House ballroom. Both rest on Huang's own sworn account.
  - The accusers sponsor the bills and timed their actions against the NDAA deadline.
- **Plausible but unproven:**
  - That the 2025 statements were knowing lies.
  - That NVIDIA tolerated red flags for commercial reasons.
  - That Alice Huang was a Chinese intelligence asset.
  - That NVIDIA supplied the evidence behind the Supermicro case.
- **Contradicted:**
  - That a formal finding exists against Huang or NVIDIA.
  - That Huang said he "counted every one" of the chips (a misattributed quote).
  - That he "admitted NVIDIA chips were diverted" (he did not, in those terms).
- **Unknown:** the classified intelligence; the Teter transcript; the outcome of the DOJ probe and the board review.

## 11. Next research actions

1. ~~Get the full transcript text~~ **Done in the verification round** (S400; see section 13).
2. **Pull the SDNY Supermicro docket** (indicted 2026-03-19) on CourtListener or PACER. It would confirm or refute Huang's sworn claim that NVIDIA supplied the evidence. This is the strongest exculpatory claim and the one most easily checked.
3. ~~Get a full Senate hearing transcript~~ **Partly done 2026-12-06** (S402, user-supplied, producer unknown; see section 15). An official record or C-SPAN captions would still be needed to confirm speaker labels. Original item: **Get the official Senate hearing record or C-SPAN captions.** That would cover the questioners after Sen. Kim, whom S401 omits (including Banks, to check the unverified quote), and measure how the questioning was split between accusation and substance.
4. **Track the Teter transcript** (it may be released) and Lutnick's testimony, reportedly due 12/17.
5. **Spot-check LDA, FEC and inaugural-committee records** for the lobbying and donation claims.
6. **Archive the key pages** (S1, S2/S203, S4, S5, S190-S194) from an environment that can reach the Wayback Machine.

## 12. Sources

The full ledger, with URLs, access dates, origin IDs and independence ratings, is in `sources.md`. The most-relied-on sources are:
- **S192 / S3.** DOJ-Commerce joint statement on Megaspeed, 2026-11-17 (primary; opened). Supports the probe timeline, the no-sell action and that NVIDIA is not named as a subject.
- **S203.** DocumentCloud text of the House transcribed-interview transcript, released 2026-12-04 (primary text; partly OCR). Supports all C8 and transcript citations.
- **S303 / S2.** Scribd render of the same transcript (about 23 pages read). Used for page-citation and quote checks.
- **S194 / S1 / S202.** House committee releases, 12/1 and 12/4 (primary; the accusers' statements). Support what was alleged and the push for legislation.
- **S4, S5.** Senator Warren's office transcripts of the 12/3 hearing (the accuser's own text). Faithful except for "counted every one".
- **S400.** Official House transcript PDF (Select Committee host; SHA-256 in the ledger). The primary text for every C8 finding after the verification round.
- **S401.** Tech Policy Press transcript of the 12/3 Senate hearing (user-supplied; machine-generated; ends partway through Sen. Kim). A second, independent check on the C4 quotes.
- **S301, S302.** CNN rush transcripts of the 12/3 broadcast (independent of the accusers; not official). Used for the quote checks and Huang's answers to other senators.
- **S190, S191.** Singapore MHA statements, 11/12 and 10/31 (primary; opened). Support "not investigated for espionage" and the outcome of the declaration-offence probe.
- **S6.** NVIDIA late-filing notice (primary filing). Supports the material weaknesses and the board review.
- **S200.** NVIDIA compliance release, 11/30 (the subject's own statement). Supports Fleet Intelligence and the new oversight roles.
- **S13-S17, S130, S138.** DOJ smuggling case releases (primary; read via agent). Every defendant is a third party.
- **S100, S143.** Tertiary and anonymous-source reporting behind the spy claim (origin O-NYT-1029). Used for leads only.

## 13. Verification round (coordinator, 2026-12-05)

This round was added after the user opened the network to the House committee hosts and supplied a Senate transcript. Its effects are applied in sections 3 and 11 and logged in `changelog.md`.

- **Official transcript obtained (S400).** The committee-hosted PDF was downloaded (253 pages, SHA-256 in the ledger). The PDF page number equals the printed page number. 140 pages have a text layer; the other 113 are scans, which were converted with Tesseract OCR. The pages that had been unverified (17-18, 20-21, 35-36, 148-149, 212-213, 238) were read. Quotes used from OCR pages were checked against the rendered page images (for example pp.35-36).
- **The committee's page citations are unreliable as locators.** They are off by 1-2 pages in most places, and by about 7-9 pages for the Blackwell excerpts (cited pp.212-213 and 238; actual pp.219-220 and 247).
- **Phrase count.** Reproduce it with `python3 tools/count_recall_phrases.py <dir of per-page text files>`. The script attributes "A" answers and "Mr. Huang." turns to Huang, normalises common OCR errors ("|" for "I") and counts each phrase. Result: the recall family is 122 in Huang's attributed answers (about 143-153 across all speakers), and "I don't know" is 85 (103 across all speakers). The committee's 138 recall figure is close; its 122 "I don't know" figure is not reproduced. Limits: OCR may drop some instances, and speaker attribution on scanned pages is approximate.
- **Device access (C3c).** The House and Senate answers were compared directly. They are consistent as worded: he denies giving or knowing of unmonitored access, but concedes leaving his devices in a room she had access to in Shanghai in 2024.
- **Senate transcript (S401).** It confirms that "counted every one" is Warren's gloss, now from two independent transcripts. It confirms his sworn account of legal advice on the clearance disclosure, his 2024 awareness of the Megaspeed probe, and his repeated claim that NVIDIA helped the system-maker (Supermicro) indictment. It shows Van Hollen repeating Warren's gloss as if it were Huang's words.
- **Net effect on the conclusion.** None of the section 1 or section 10 conclusions changed. The verification moved several C8 items from "committee framing" or "news" to "verified on the official record", and it **narrowed one accuser claim** (the "122 I don't know" count) and **confirmed another misattribution** (C4b).

## 14. Supplied briefing (S500)

*Added 2026-12-06. The four modules each wrote an addendum ("Addendum 2026-12-06: supplied briefing (S500)") in `modules/`. New ledger rows: S510-S532 (claim-auditor), S540-S565 (timeline-analyst), S570-S577 (countercase-analyst), S600-S614 (source-auditor). The briefing's own source IDs are written as "brief S22" etc.*

**What it is.** An unattributed "client briefing" on export controls, licences and NVIDIA's China revenue, last updated 2026-12-04. Neither the author nor the commissioning client is named. It compiles an earlier brief and a dataset (events.csv), and neither was supplied.

**Reliability (source-auditor).** **Medium-low as evidence, useful as a finding aid.** It is internally consistent and no fabricated citation was found. Against it: the author is unknown, it is a compilation, and most of its sources share a few origins. Brief S22, S23, S24, S29 and S30 all trace to one committee release (O-HFAC-ECRA-1119), and brief S21 and S25 trace to NVIDIA itself. It is not cited directly as a source for any finding in this report.

**Grades for the sources it cites** (from snippets; see limits below):

| Brief source | What it is | Grade |
|---|---|---|
| brief S18 | BIS H200 rule, 91 FR 1684, 2026-01-15 | A- |
| brief S26 | BIS remote-access rule, released 11-16, published and effective 11-19 | B+ |
| brief S27 | NVIDIA 8-K, CEO resignation | B |
| brief S28 | NVIDIA 8-K, CEO reinstatement | B |
| brief S21 | NVIDIA Q3 FY27 CFO commentary | B- |
| brief S29 | China revenue figures (Alibaba) | C+ |
| brief S22 | House Foreign Affairs licence-records PDF | C |
| brief S30 | Tesla, Li Auto and Great Wall figures | C |

**Who released brief S22.** HFAC Chairman Brian Mast (majority) released the BIS licence records on 2026-11-19 under ECRA (S510/S570; Scribd copies uploaded by the chairman's account, S571/S572). Ranking Member Meeks said the release was approved by unanimous consent. The records came from a Meeks-Warren ECRA demand of 2025-12-22 (S609). The URL the briefing cites sits on the minority's website (S513/S607), but the letterhead was not seen. Both parties on the committee therefore stand behind the release; it is the accusers' release, not a neutral one.

### What the briefing adds, after checking

- **CEO resignation and reinstatement (C7 context).** The briefing's dates hold, with one refinement. Per search-index snippets of the 8-Ks (accessions 0001045810-26-000082 and -000090; S540/S600, S542/S602), the resignation took effect **2026-11-11** and was filed 11-12, and the reinstatement was a board action on **2026-11-22**, announced 11-23. Kress was interim CEO and stayed CFO. Our "11/23" is the announcement date and the briefing's "11/22" the board date; both are correct. **No module could open the filings themselves** (sec.gov blocked), so Item 5.02 wording and exact filing dates are unverified.
- **Licensed sales (C2, C4c).** The records show 3,444,160 chips requested and **879,868 approved** across 21 H200 and MI325X applications from NVIDIA **and AMD**, as of a BIS summary dated 2026-05-11 (S571). These are **approvals, mostly unshipped, not sales and not smuggling.** They included 75,000 for Alibaba, 150,000 for Tencent, 43,000 for Baidu and 4,000 for BYD. Every application rated diversion risk "low". All but two NVIDIA applications named Maginfra, Beijing New Matrix, ZTE Kangxun or Lenovo as entities that "may install the systems" (S571). In the House, Huang said he was "not aware" of the installer pattern (S400 pp.166-167). Calling those installers "fake companies" or "smuggling fronts" is Mast's characterisation; the committee's own summary says only that public reports "rais[e] questions about diversion risks" (S570 vs S571).
- **Military-list buyers.** Alibaba, Baidu and BYD were added to the Pentagon's 1260H list around 2026-06-08 (S574, S575, S530), **after** most approvals. The 1260H list does not legally bar licences. Calling the 2025-26 buyers "Chinese Military Companies" applies a later label retroactively.
- **Government's own role.** BIS approved about a quarter of the chips requested and turned some down: a real government check, not a rubber stamp. The government set the 15% and 25% terms. The 15% was never formalised (S529), and the 25% is a Section 232 tariff (S524, S525).
- **H200 halt (2026-11-17).** Announced by interim CEO Kress on the Q3 FY27 call while Huang was out, with China largely refusing the chips (S550, S527, S613). It cannot be credited to Huang. Source is news coverage of the call; the CFO commentary was not opened.
- **BIS rule of 2026-11-19.** It added Singapore, Malaysia, Indonesia, Thailand and Brazil to the advanced-computing licence requirements, restricted remote access and formally rescinded the AI Diffusion rule (S515-S518, S552-S555). It targets countries and names no company. It was released 11-16 and published 11-19, which explains the date gap with ledger S147.
- **First H200 licence.** Unresolved. NVIDIA's FY2026 10-K reportedly says February 2026 (S560, S562), but reporting says approvals ran from December 2025, before the 2026-01-15 rule (S559). NVIDIA applied on 2025-12-19 for 445,000 H200s for Tencent (S571).
- **Teter interview (new lead, accuser-framed).** The HFAC majority's "Top Five Takeaways" from NVIDIA general counsel Tim Teter's transcribed interview, dated 2026-12-02 (S573), say:
  - He shared draft H200 conditions with Alibaba and ByteDance, at BIS Under Secretary Kessler's request.
  - Chinese firms asked NVIDIA to use Maginfra and New Matrix.
  - He directed a Megaspeed block in **October 2025**. This conflicts with the DOJ-Commerce "June 2025" no-sell date (S192); they may be different steps.
  - The committee says one "must consider the possibility" that Huang sought BIS engagement as a favour to Alice Huang. **That is speculation by the accusers, not a finding.**
  
  The transcript has not been released.

### Claim-table changes

| ID | Change | Basis |
|---|---|---|
| C2 | Status unchanged (partly supported as gaps; deliberate design unsupported). Adds the licence-application evidence: uniform "low" risk ratings while naming installers flagged in press reports. That is a diligence question about lawful licensed sales, not evidence of smuggling | S571, S400 pp.166-167 |
| C4c | **Updated in section 3.** The "low" ratings are confirmed. Warren's "sold nearly a million" traces only to 879,868 chips *approved* for NVIDIA and AMD, mostly unshipped, so "sold" is contradicted as worded | S571, S510, S522 |
| C5 (new C5e) | Huang called the 25% a Commerce "license fee" and agreed it was "25 percent of the revenue". It is legally a Section 232 tariff. **Partly supported** (imprecise, not material to C1-C4) | S400 pp.166-167; S524, S525 |
| C6 | Unchanged. The briefing records no charge or finding against Huang or NVIDIA | S500; all modules |
| C7 | Adds timing observations, not motive. The H200 halt, the BIS rule, the DOJ-Commerce statement and Mast's records release all fell in the 11-day window while Huang was out. Reinstatement cited input from senior U.S. officials and fell on the same day as the Megaspeed Entity List addition. The board reversed its 11-17 "no reinstatement" position within 5 days (S548, S549). Mast's release used stronger words than its own summary. Status unchanged: **partly supported** as to framing and timing | S540-S550, S570, S571 |

### Corrections applied elsewhere in this report

- **Section 4:** "$5.5B H20 charge" was the expected figure; the booked charge was about $4.5B. The "15% then 25% revenue share" is reworded: the 15% was never formalised and the 25% is a tariff. Both are annotated in place.
- **Sections 2 and 5:** resignation and reinstatement dates now show both the event and the announcement dates.

### Disagreements between modules

- **The 8-chip licence dated 2026-04-16.** The source-auditor found it in no source and treated it as unsupported. The countercase-analyst found the row in the committee's licence-status table (S572, Scribd copy, opened with curl). The row exists, but the text layer interleaves columns, so the row pairing is low confidence. The briefing's statement is **plausible, not confirmed**.
- **Duplicate ledger rows.** Modules working in parallel logged the same URLs under different IDs, for example S510 = S570, S540 = S600, S542 = S602, S513 = S556 = S607, S514 = S552. The rows are kept as an append-only record. Cite the lowest ID.

### Limits of this round

- **No Nimble tools were available to the modules.** All four used WebSearch, WebFetch and curl.
- **Blocked by the proxy:** sec.gov, investor.nvidia.com, govinfo.gov, democrats-foreignaffairs.house.gov, sec-api, C4ADS, NPR and TechCrunch. **None of the briefing's SEC sources (brief S21, S27, S28) and none of the Federal Register texts were opened.** Their grades rest on search snippets.
- The committee's licence documents were opened only as Scribd HTML (S571, S572; hashes in the ledger), not as the official PDF.
- Web.archive.org returned no response, and the archive.org API returned HTTP 429. Nothing was archived.
- Module confidence: medium-low throughout.

### Effect on the conclusion

**Section 10 does not change in substance.** The briefing is about lawful, licensed sales and the government's own approvals. It adds nothing on smuggling by Huang or NVIDIA, or on the spy claim. Its most relevant facts cut both ways:
- **Against NVIDIA's diligence:** applications rated diversion risk "low" while naming flagged installers, and buyers later put on the military list.
- **For Huang:** the government approved and priced these sales itself, and the halt came while he was out.

The Teter takeaways move to "unknown: accuser-framed leads pending the transcript".

**What would change the conclusion:**
- evidence that licensed chips were diverted through the named installers;
- a BIS licence revocation;
- the Teter transcript;
- the 8-Ks and CFO commentary read in full.

**Next actions:**
1. Allow sec.gov and govinfo.gov, then open accessions 0001045810-26-000082, -000088 and -000090.
2. Fetch the official HFAC licence PDF.
3. Track release of the Teter transcript.
4. Reconcile the June-vs-October 2025 Megaspeed block dates.

## 15. Full Senate hearing transcript (S402)

*Added 2026-12-06 by the coordinator. The user supplied a transcript of the whole 2026-12-03 hearing, from the opening at [16:02] to adjournment at [207:01]. Timecodes below are the transcript's own, in minutes:seconds.*

**The source.** Producer, method and original URL are unknown. It looks machine-generated: 305 turns are labelled only "Speaker N", and some lines sit under the wrong speaker. Banks's "recklessness" line, for example, sits inside a turn placed between Huang's answers. Where it overlaps S401 (through Sen. Kim), every quote this report relies on reads the same. Those quotes are:
- Warren's "studied all the deployments" and "counted every one".
- "No red flags from our work with Megaspeed was ever raised".
- "sometime in 2024".
- "I did not have to disclose Alice in the form".
- Warren's conditional "should be prosecuted" ([51:14]).

**What changes:**

| ID | Before | After | Key passage |
|---|---|---|---|
| C4i | Paraphrase only | **Quote located** in one transcript; speaker inferred from context. Still opinion | [165:41] |
| C4g | Untestable | **Partly supported.** By his own account: two calls from Trump, one from Vance offering the board assurances that DOJ "felt there's no evidence", $25M to the ballroom and, he believes, $1M to the inaugural fund. Quid pro quo still untestable | [73:36]–[75:32], [85:43]–[85:56], [116:33] |
| C4b | Downgraded; "Warren dates the interview inconsistently" | Status unchanged. The dating note is **withdrawn**: Warren cites two separate Bloomberg interviews, November 2025 and about October 2026. Two senators present "counted every one" as Huang's words; no text shows him saying it | [44:36], [46:29]–[47:43], [90:21] |
| C8j | Documented tension | **Strengthened.** Megaspeed was cut off after it seemed not to want NVIDIA to inspect some boxes. Huang learned that reason only after the House interview, and he believes he knew of the diversion suspicion before June 2025 | [67:59]–[68:25], [151:20]–[151:45] |
| C4k (new) | n/a | Board candour: press reports (Wired, WSJ) against his sworn "did not volunteer … the board did not ask me directly until recently". **Untestable** | [148:57]–[149:43] |
| C4l (new) | n/a | Singapore revenue disclosure dropped in October 2025: an accusation; Huang says Singapore is a billing hub. **Untested**; NVIDIA's filings would settle the factual part | [170:51]–[174:04] |

**What it confirms without changing a status:**
- **C4c:** Warren's opening says NVIDIA "sold nearly a million advanced chips to China" ([23:44]). Section 14 found this traces only to 879,868 chips *approved* for NVIDIA and AMD, so it remains contradicted as worded.
- **C4j:** her "should be prosecuted" is conditional ([51:14]), and Gallego's "we will fully try to prosecute" is conditional too ([145:37]).
- **C8c:** in the Senate too, Huang concedes smuggling happens: "Regretfully, I do believe that computers are being smuggled with our chips in it" ([38:30]). Later he says he has "great confidence that NVIDIA chips are not being diverted" by NVIDIA's own customers ([189:48]). That is the same customer-versus-downstream distinction.
- **C1:**
  - He repeats that NVIDIA "helped law enforcement ultimately come to an indictment" of a system maker's employees ([52:57]–[53:04]). The court record is still unchecked.
  - Sen. McCormick cites reporting on 72 Blackwell chips at a Shanghai data center linked to Alice Huang, and prosecutors' allegation that 58 Blackwell servers reached two Chinese entities ([189:13]). Those are third-party cases, and the reporting was not opened.
- **C3e-add:**
  - Lawyers advised that the clearance forms "were filled out properly". He says he did not fill them out himself ([145:07]–[145:31]).
  - His first inkling that Alice Huang might be compromised came from the New York Times report ([145:57]).
- **C6:**
  - He is "aware that there's SEC discussions" ([170:25]).
  - The DOJ "no evidence" message reached the board through the Vice President ([75:32]). That is a political assurance relayed by Huang, not a prosecutorial finding.
  - He says NVIDIA is part of investigations into smuggling and is supporting them ([200:23]). No charge or finding is mentioned.
- **C4f context:**
  - A senator's question puts Teter's call to Under Secretary Kessler about Alice Huang's detention in "late 2025, the summer". Huang says he does not recall details beyond asking Teter ([42:14]–[42:53]).
  - He says he does not "exactly know" about the reported sharing of draft BIS conditions with Chinese firms, and is "fairly certain" Commerce would have known ([134:10]). That is consistent with the Teter takeaways in section 14 (S573).
- **Timeline:** before adjourning, the committee approved by voice vote Sen. Tillis's motion authorising a subpoena for Secretary Lutnick if he does not appear on 2026-12-17 ([205:56]–[206:38]).

**Effect on the conclusion.** The section 10 findings stand. Two items move from "reported" to "established by Huang's own sworn account": the administration's intervention in his reinstatement, and the $25M ballroom donation. Neither shows an exchange. The red-flag tension (C8j) is sharper. One supporting detail against Warren (the dating note in C4b) is withdrawn, but her "counted every one" remains unshown as Huang's words. Banks's quote is now located. Nothing in S402 shows a charge or finding against Huang or NVIDIA, or that he knowingly enabled smuggling.

**Limits.**
- One transcript of unknown origin; speaker labels are unreliable for "Speaker N" turns.
- Read by targeted search and section reading, not cover to cover.
- The reports senators cited (Wired, WSJ, Bloomberg, the Washington Post) were not opened.

---
This report is an evidence summary, not a legal finding. Accusations are not findings. Seek qualified legal review before any public use.
