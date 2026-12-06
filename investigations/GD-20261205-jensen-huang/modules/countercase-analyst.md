# Countercase Analyst: GD-20261205-jensen-huang

Run date: 2026-12-05. Module owner: countercase-analyst. Sources are cited by ledger ID. This module added S200-S236. Claim IDs come from `case.md`.

**Scope.** This module does two jobs, and it scrutinises both sides equally.
- (A) The strongest honest case *against* the accusations against Huang/NVIDIA (C1-C4, C8).
- (B) The same scrutiny turned on the accusers (C7, the "performative" reading).

Motive is not observable, so this module reports documented incentives and timing only and never asserts intent. It does not turn any accusation into a finding of innocence. Absence of charges is not exoneration while the DOJ Megaspeed probe, NVIDIA's board review, a reported SEC inquiry and the California AG subpoena remain open.

**Disclosure.** Anthropic, the developer of the model that wrote this module, appears in one source (S222) among firms that reportedly lobbied on the chip-export bills. That fact is reported neutrally below and carries no weight in any conclusion.

## How the primary record was accessed (read this first)

**House transcribed interview, 2026-12-01 (C8).** The full 253-page redacted transcript was read as a text rendering of the committee-released PDF. The rendering came from DocumentCloud's public text layer (S203) and was fetched through Nimble Extract.
- The official committee-hosted PDFs (S204 majority, S205 minority) could not be opened from this environment. The proxy refused them, and Nimble's connection dropped.
- Scribd (S2/S171, also logged as S206) rendered only the cover pages.
- Some pages in S203 are clean text. Others are OCR of scanned pages, with garbled names and spellings and some unreadable lines; staff names are redacted.
- Page numbers below are the transcript's own page numbers. Where a page is OCR-rendered, the number is marked "approx." (±1 page).
- **Portion read.** Pages 1-45 were read in full, plus the opening statement (pp. 10-14). Targeted passages were read on pp. 49-51, 59, 63-71, 75-76, 84-88, 116-117, 129-130, 144-145, 171-172, 180-181 and 225. The rest of the 363,696-character text was keyword-searched for terms such as Megaspeed, smuggl*, divert*, recall, no evidence, Fleet, no-sell, delete, ballroom, OVERWATCH, Chip Security, redact and thoughtful. **The full document was not read line by line.**
- Exact quotes below come only from clean-text pages unless they are marked "(OCR)".

**Senate Banking hearing, 2026-12-03 (C4).** No official transcript or caption file was reachable.
- The committee hearing page (S7/S193, opened directly) offers a Flash-era webcast embed and the written testimony, and no transcript.
- C-SPAN's full YouTube upload (S232, C-SPAN channel, 3:59:49) was verified. Its caption track could not be retrieved: Nimble's YouTube transcript template timed out three times, the page carries no caption text, and the C-SPAN program page returned "video could not be found".
- One video labelled "full official Senate video" (S233) was uploaded by a third-party channel ("Bloom Verdantly", about 134 views) that links to an unrelated blog. **It is not a committee or C-SPAN upload, and nothing here relies on it.**
- The only video-derived text obtained is a set of **auto-caption excerpts** from news-outlet clip uploads, surfaced through a search index: USA Today (S234) and a highlights upload by an unidentified channel (S235). These are partial and possibly inaccurate; the auto-captions render "Huang" as "Wong"/"Wrong" and "Nvidia" as "Invidia".
- **No full-hearing, video-derived transcript was reachable.** For that reason this module does not measure time spent on accusation versus substance at the Senate hearing.

## 1. Question investigated

1. What is the strongest evidence against the accusations against Huang/NVIDIA (smuggling C1/C2, the Alice Huang/Megaspeed "spy" matter C3, the Senate hearing C4, the House interview C8)?
2. What benign or legitimate explanation fits the facts?
3. What evidence would change the conclusion, in either direction?
4. Do source conflicts or selection effects distort the picture?

For C7, a fifth question: which documented incentives fit a "performative" reading of the accusers' conduct, and which evidence cuts against it?

## 2. Findings

### 2.1 Strongest evidence against the accusations

**a. No formal charge or finding against Huang or NVIDIA. Officials have spoken favourably of NVIDIA, though they are not neutral.**
- Every DOJ smuggling case reviewed names third parties as defendants (S13-S17).
- The DOJ/Commerce joint statement names only Megaspeed as a criminal subject. It records that NVIDIA put Megaspeed on its no-sell list in June 2025, one month after Commerce's records request (S3).
- AG Blanche said on 2026-11-24 that he had "no reason" to call NVIDIA anything but "a good corporate citizen" (S226, via agent). On 2026-12-03 he reportedly said DOJ's chip-sale investigations "do not include investigations in Nvidia" (S227, via agent).
- Caveat: Blanche is a political appointee of an administration that intervened in Huang's reinstatement, so this is not independent exoneration. It is still the only on-record prosecutorial statement.

**b. Under oath, Huang testified that NVIDIA helped DOJ bring a large diversion case.**
- Transcript pp. 64-66: he described an internally substantiated diversion case in which "our teams worked with the intelligence organization and law enforcement and indictments were made."
- The questioner identified it as the Supermicro case (about $510M of NVIDIA chips) and stated that NVIDIA "knew about and had information about Supermicro … provided it to the DOJ" (p. 65-66, S203).
- Huang said Teter supervised that case. This is the most concrete exculpatory fact in the record about NVIDIA's *institutional* conduct, and it does not appear in the committee's highlights (S1/S194).

**c. The "spy" premise for Alice Huang is unproven on the public record.**
- Reuters reports, citing people briefed, that the FBI assessed the intelligence does not show she was an officer or asset of Chinese intelligence. The CIA view reportedly is that the reporting does not clearly show she held or passed sensitive information, and the intelligence was not shared with Congress (S225, via agent; a Rubio memo reportedly says the opposite).
- In his sworn testimony Huang repeated that he "never thought she was a Chinese intelligence asset or a spy. No one in the U.S. Government gave me a defensive briefing" (p. 31, S203). He also said he did not take part in either of the two defensive briefings reportedly given to NVIDIA (p. 39, approx.).
- He testified "Absolutely not" when asked whether she ever asked him to oppose export controls or to lobby the President on H200/Blackwell sales (p. 87, S203).

**d. Huang's 2025 denials have a consistent, narrower explanation (it does not clear him; see 2.1-against).**
- The House transcript (p. 144, OCR): asked whether he stands by "There's no evidence of any AI chip diversion," he said that at the time he believed Megaspeed did not divert chips to China.
- On pp. 66-67 he said the question he was answering then was whether NVIDIA was responsible for diversion. He added: "I don't dispute that there is smuggling … The system itself is incomplete in ensuring no smuggling and no diversion is possible."
- At the Senate hearing (auto-captions S234, approx. 0:43 into the USA Today clip), his answer to Warren's first question began that the investigations he knew of "largely were related to Mega Speed … we did not believe Mega Speed diverted chips to China. Now, there's a very important" before Warren interrupted. The captions match Warren's office transcript (S5) for this exchange.
- This explanation fits NVIDIA's internal site visits, which he says "concluded there was no substance in the claims" (p. 28, OCR; p. 171). It also fits the June 2025 no-sell action (S3).

**e. NVIDIA sold through a distribution channel, which supports a third-party diversion pattern.**
- p. 145 (OCR): "We don't sell directly to Megaspeed. We sell to a computer-maker who creates a server, who then sells to Megaspeed."
- Singapore's MHA (opened directly, S201 = S12/S190) says the servers were bought by companies under investigation and exported through Singapore to Malaysia. It sought cooperation from Supermicro, which "provided limited cooperation," and it has received "limited information or assistance" from DOJ and the FBI since September 2025.
- This places the diversion channel at the server-maker and reseller layer, not at NVIDIA itself. It does not show that NVIDIA lacked knowledge.

**f. NVIDIA's documented compliance steps predate the scandal.**
- No-sell listing of Megaspeed in June 2025 (S3).
- Post-shipment site visits (p. 28, OCR; p. 171; S200).
- Fleet Intelligence location-verification software, which the November 30 release describes as "Introduced in 2025" and covering more than 100,000 datacenter GPUs (S200). Huang testified it was deployed in 2025 (pp. 50-51).
- New Chief Compliance Officer and VP Global Intelligence roles, a board oversight committee, and mandatory Fleet Intelligence for non-U.S. neoclouds (S200, 2026-11-30).
- On Chip Security and AI OVERWATCH, Huang testified "We support many elements of them" (p. 85, S203).

**g. Bipartisan, non-accuser pushback exists.**
- Sen. Ted Cruz, who is not on the committee, called the attacks bad for America and said "crippling Nvidia is not standing up to China" (S228, via agent).
- President Trump defended Huang, though he is an interested party (S226, via agent).

**Evidence that cuts against the defense (recorded so the case is not cherry-picked):**
- **Company knowledge in 2024.** Huang testified that "In 2024, when we started to learn about diversion and smuggling, we realized …" (p. 70, S203). He also agreed that by "roughly early 2026" he had evidence of chip diversion into China (pp. 67-68). Both sit badly with public statements in May and November 2025 of "no evidence of any AI chip diversion" and "found no diversion" (S114, S133). The defense reading (that the statements concerned Megaspeed and NVIDIA's responsibility) is plausible, but the statements as spoken were broader.
- **Contact after notice.** Huang knew Singapore had questioned Alice Huang and taken her passport (p. 116). The interview took place on 2025-06-24 (S201). Huang testified the relationship ended only "toward the middle part of 2026", when his general counsel told him to cut contact (p. 181, S203). Banks says he met her in July 2025, after the no-sell listing (S167).
- **Hidden conflict.** "Nobody knew about my personal relationship with Alice" (p. 117, S203). This confirms that compliance staff screening Megaspeed did not know of the CEO's relationship with its CEO. It is consistent with the material weakness NVIDIA itself disclosed (S6).
- **Device access.** He first answered "I don't believe so" when asked about unmonitored access to his devices, then said yes: he fell asleep or stepped out in Shanghai in 2024 with his PC and phone present, and those devices hold nonpublic NVIDIA information (pp. 35-36, OCR).
- **Message deletion.** He said "On a routine basis, I remove messages." He did not recall whether he deleted messages with the President or the Commerce Secretary (pp. 75-76, S203).
- **Customer list not produced.** NVIDIA did not produce the full Southeast Asia/China customer list the Select Committee requested in 2025 (questioner's statement, p. 145, OCR; not independently verified).
- **Possible inconsistency on affairs.** He testified he had no other extramarital affairs from 2023 to the present (p. 40). Reporting says a second undisclosed relationship, with a subordinate, surfaced on 2026-11-11 (timeline-analyst, S100/S183), and his opening statement refers to "affairs". The dates of the second relationship are not established, so whether this is a real contradiction is **unresolved**.

### 2.2 Benign or legitimate explanation that fits the facts

The best-fitting benign account combines four elements. It is not the only account the facts allow.

1. **Third-party diversion through a multi-tier channel.** NVIDIA chips reached China through resellers and server makers (S13-S17, S201). NVIDIA's controls reached its direct customers and, from 2025, part of the installed base through Fleet Intelligence (S200, pp. 50-51). This is the ordinary structural limit of export compliance in the chip industry, and Huang's description of it is consistent across the House and Senate (p. 50; S236).
2. **Delegated compliance and poor CEO-level situational awareness, rather than deliberate design.** The transcript shows a CEO who had delegated export compliance to the general counsel (pp. 29, 62-70) and did not know why Megaspeed was placed on the no-sell list (p. 117; p. 172 "I didn't know it at the time"). This supports incompetence, poor governance or wilful indifference. Which one it is cannot be told from the record. None of these is the same as knowing participation in smuggling (C1), and the accusers' own term, "willful blindness" (S1), is a characterisation, not a finding.
3. **Overbroad public statements made in a lobbying context.** The 2025 denials came during intense lobbying against export restrictions (timeline observations 1-2). An aggressive but lawful lobbying posture produced statements that were wrong as worded. Whether they were knowingly false (C4a) turns on state of mind, which no tribunal has assessed.
4. **Personal misconduct and a governance failure, separate from export crime.** The relationship and the failure to disclose it are admitted (C3a, C3e). They create a counterintelligence *risk*, but no public evidence shows that information passed (C3d), and the FBI and CIA reportedly did not find that it did (S225).

The **H1-consistent alternative** cannot be excluded on the record. NVIDIA's leadership may have tolerated obvious red flags at a multi-billion-dollar customer (Megaspeed revenue "roughly a few billion dollars", p. 25) because of commercial interest. The open DOJ probe and NVIDIA's board review are the bodies positioned to test this.

### 2.3 What evidence would change the conclusion

**Toward H1 (accusations supported):**
- Any charge, information or deferred-prosecution agreement naming NVIDIA or its officers, or a target letter.
- An NVIDIA board review finding of export-control violations, or restated disclosures in the delayed 10-Q (S6).
- Internal NVIDIA documents from 2024-2025 showing that leadership knew Megaspeed or its affiliates were diverting while sales continued, for example hotline reports that were not escalated (S6).
- Evidence that the Megaspeed Entity List record (2026-11-23) cites NVIDIA conduct.
- Declassified intelligence showing that Alice Huang tasked or passed information.
- The Teter transcript (not released) contradicting Huang on what the CEO knew, as Mast alleges (timeline, S166).
- Recovered deleted messages.

**Toward H2 (unsupported or overstated):**
- DOJ formally closing the Megaspeed probe without action against NVIDIA, or a cooperation acknowledgement in the Supermicro court record (SDNY docket) confirming that NVIDIA supplied the evidence.
- The board review finding no export-control violation.
- Declassification confirming the FBI assessment that she was not an asset.
- Release of the Teter transcript showing consistency with Huang.
- Evidence that the committees' highlighted excerpts misstate the transcript context (partly shown below in 2.4).

**On C7 specifically:**
- Toward "performative": evidence that hearings or the transcript release were scheduled around legislative deadlines, such as internal communications, or that members fundraised on the hearing.
- Against "performative": continued, documented oversight with no bill vehicle, such as the 2027 House Democratic oversight Meeks has promised (S209).

### 2.4 Source conflicts and selection effects

1. **The committee's selection of excerpts (S1/S194) against the transcript (S203).** The 2026-12-04 release highlights about 13 page/line excerpts.
   - It **omits**: Huang's account of NVIDIA giving DOJ the evidence behind the Supermicro indictment (pp. 64-66); his explanation that NVIDIA sells through server makers (p. 145); the site-visit findings (pp. 28-29, 117, 171); Fleet Intelligence (pp. 50-51, 70-71, 225); "We support many elements" of the bills (p. 85); "Absolutely not" on whether Alice Huang asked him to lobby (p. 87); and his repeated statement that he received no defensive briefing (pp. 31, 39).
   - The release text **explicitly pushes legislation**: "Congress must act to pass export control legislation before the end of the year" (S194). Chairman Mast sponsors H.R.6875 (AI OVERWATCH), and Chairman Moolenaar sponsors H.R.5885 (GAIN AI) and is an original cosponsor of the Chip Security and MATCH Acts (S212, S214, S217; see 2.5).
   - The majority's "Top Five Takeaways" (S202, opened directly) was published on 2026-12-01, the day of the interview, before any transcript was public. Its takeaway #4 is fairly worded ("he had seen reports … did not deny it").
2. **The "138 / 122" counts measure question design as well as evasion.** The counts are the committee's own and are not reproduced here: OCR prevents a reliable count. A material share of the "don't know/recall" answers responded to questions that were repetitive, leading, or off the stated scope:
   - escalating revenue guesses ("over $3 billion? … 4 billion?", pp. 25-26; "not beyond 10 billion, yes or no?", p. 51);
   - a "$250 billion" hypothetical (p. 26);
   - "Should we start with what you do know?" (p. 23, OCR);
   - "do you have a memory disorder?" (p. 27, OCR; counsel objected);
   - "Would you say that you're a smart person?" (p. 32, OCR);
   - dates of sexual encounters and other affairs, where counsel objected to scope and the record went off for a discussion (pp. 37-38).
   Other questions were substantive and his non-answers are telling. He could not answer basic questions about Megaspeed's ownership history, its affiliates, its purchase volumes, or the diligence NVIDIA performed (pp. 17-19, 23, 41-44). His claimed unawareness of MSS interest and of FBI warnings (pp. 21-23) also fits this group. Both readings are documented, and the headline count blends them.
3. **The minority's account conflicts with itself.** Ranking Member Meeks's written statement (S207, 2026-12-01) says Huang "admitted under oath that he now agrees that some NVIDIA chips had been diverted to China." The same day Meeks told reporters Huang "did not say, to be clear, that there were Nvidia chips" (S209). Timeline-analyst cites only the second.
   - The transcript supports something between the two. On p. 17 (OCR) Huang says he sees reports and is "not denying it". On pp. 66-68, in the context of the Supermicro case involving NVIDIA chips, he says "I acknowledge that there are chip diversion and smuggling" and agrees he had evidence of diversion by early 2026.
   - He never testified that NVIDIA sold to a diverter it knew of.
4. **White House "guidance" framing.** Meeks says the White House gave Huang guidance to be "thoughtful", which he calls "a thinly veiled attempt to limit" testimony (S207). The White House Counsel email was read into the record. It says the White House "will not need to formalize a request to protect the confidentiality of executive branch equities or Presidential communications" and asks for "thoughtful consideration" of national-security impact (pp. 129-130, OCR). Counsel stated there was no instruction not to disclose (p. 58-59). Meeks's characterisation is opinion and is somewhat stronger than the email's text.
5. **Accuser-curated text.** The Senate quotes in claim-auditor rely on Warren's office transcripts (S4, S5). The partial auto-captions (S234, S235) agree with S5 on the opening exchange. They also show that Huang's answer was cut off mid-sentence, which S5 renders as "Now there's a very important –".
6. **Clip and highlight selection.** The only video-derived text available comes from news clips titled for drama ("most intense moments", S235). The full C-SPAN record (S232) could not be captioned. Any finding about the hearing's overall balance would rest on survivorship-biased clips, so none is offered.
7. **One origin repeated.** Most "spy" reporting traces to the NYT report of 2026-10-29 and anonymous officials (timeline, S100), and the "138 times" figure traces to S1. Both should be counted once.
8. **A dubious "official" upload.** S233 presents itself as an official Senate video but comes from an unaffiliated channel linking to an external blog. Other modules and the report should not cite it.
9. **Interested parties on the defense side.** The defense side has its own interested sources. China's MFA, which calls the claims a "fabricated" pretext for a "technological blockade" (S230), is a party to the dispute. Trump and Blanche are political principals. NVIDIA's own releases (S200) are statements by the subject.

### 2.5 C7: the accusers' documented incentives, and what cuts against a "performative" reading

**Documented incentives (facts, not intent):**
- **The questioners sponsor the bills the hearings were used to advance.**
  - Mast is sponsor of H.R.6875, the AI OVERWATCH Act, introduced 2025-12-18 (S212).
  - Moolenaar is sponsor of H.R.5885 (GAIN AI) and an original cosponsor of H.R.3447 (Chip Security) and H.R.8170 (MATCH) (S214, S217, via agent).
  - Meeks cosponsors H.R.6875, and Khanna cosponsored H.R.3447 on 2026-12-03, the day of the Senate hearing (S217, via agent).
  - In the Senate, Banks sponsors S.4456 (AI OVERWATCH) and S.3150 (GAIN AI). Warren is an original cosponsor of S.4456 and co-lead on GAIN AI. Ricketts and Cortez Masto are original cosponsors of S.4456, and Ricketts co-leads the Senate MATCH Act (S213, S215, via agent).
  - Kennedy and Alsobrooks cosponsor S.1705 (S216, via agent).
  - Chairman Scott cleared the three bills for the NDAA package on hearing day (S168, S231).
- **Timing.** The interview, the selective same-day summary, the Senate hearing and the transcript release all fell within 2026-12-01 to 12-04, against a 2026-12-11 funding/NDAA deadline (S231 is low-quality; Punchbowl via the agent). The House interview transcript came out one day after the Senate hearing, with a call to legislate "before the end of the year" (S194).
- **Partisan positioning on both sides.** Republicans framed the matter around chip bills and China. Democrats framed it around the Trump administration: Meeks wrote "Today was just the start of Congress engaging in long-overdue oversight of the Trump administration," and Democrats take the House gavels in January 2027 (S207, S209). Jeffries called the closed-door format "obstruction," and Himes objected to the Intelligence Committee being excluded (S229, via agent). Only four members were present (S203, p. 1). The appearance pages list Judiciary Committee and Minority Leader staff.
- **Advocacy input.** Americans for Responsible Innovation sent the six lead questioners suggested lines of questioning on 2026-11-30 (S224, via agent). Its funding was not researched.

**What cuts against a "performative" reading:**
- **The positions predate the scandal.** The bills were introduced between May 2025 and April 2026. Warren and Banks's letters to NVIDIA began in May 2025, about 17 months before the spy story (timeline observation 8; S116, S117).
- **The coalition is bipartisan and crosses the usual lines**, including Republicans breaking with a President of their own party (S228 reports Cruz as an outlier).
- **The accusers' main factual premises held up under oath.** The relationship and its non-disclosure, the device-access opportunity, routine message deletion, acknowledgement of diversion, evidence of diversion by early 2026, and company awareness in 2024 are all in the sworn record (S203).
- **Lobbying claims are supported by disclosures.** NVIDIA reported $4.97M of federal lobbying in 2025 and $4.69M through Q3 2026. Its LDA filings list H.R.5885 (GAIN AI), the Chip Security Act, AI OVERWATCH and the Remote Access Security Act (S218, S219, S221, via agent). This supports the accusers' claim that NVIDIA lobbied against the bills (C4h).
- **Competitor-driven accusation is not supported.** Documented lobbying *for* the bills by NVIDIA's competitors (AMD, Intel, Microsoft, Amazon, Oracle) was not found. Per Punchbowl, relayed by S222 (a crypto-news site; Punchbowl itself was not opened), Google, Intel and Anthropic lobbied *against* the bills' provisions alongside NVIDIA. No campaign-contribution link between such firms and the accusers was found (S220, via agent). This was absence of evidence after a limited search.
- **The accusers made few factual errors.** No formal retraction by any accuser was found. Errors found include Meeks correcting Khanna on whether Vance called the board or Huang (S209), and Meeks's own inconsistent characterisations of the testimony (2.4 item 3). The questioner's statement that the Chip Security Act "does not require" hardware in chips (p. 225) contradicts Huang's description of it. That was not checked against bill text here.

**Net on C7.** The incentives and timing are real and well documented, and the committees' public framing was selective in ways that favoured passing legislation. That fits a "partly performative *presentation*." It does not fit "performative *substance*", because the core factual premises are supported by Huang's own sworn testimony and NVIDIA's own disclosures. C7 status: **partly supported as to framing and timing; unsupported as to the accusations being baseless.** The claims that went beyond the evidence are the ones built on anonymous intelligence (C3b, C3c) and characterisations of intent ("lied", "deliberate strategy", C4a, C4e). The documented conduct itself is not in that category.

### 2.6 Findings in other modules that go beyond their sources

| Module / item | Issue | Suggested fix |
|---|---|---|
| claim-auditor §3, C3b ("Singapore MHA … directly undercuts the 'spy' framing") | MHA (S201, opened directly) says she "was not investigated for espionage". That is a statement about the scope of Singapore's probe, not evidence against espionage. MHA also found she "provided information which she knew to be inaccurate to SPF … to downplay her role in Megaspeed." Insufficient evidence related to the *declaration* offences only | Recast MHA as neutral on espionage and mildly adverse on credibility |
| timeline-analyst §3 ("Huang's admission is narrower …"; Meeks quote) | Cites only Meeks's spoken remark (S209) and omits his same-day written statement that NVIDIA chips were diverted (S207). The transcript (pp. 66-68) supports more than "U.S. chips generally" | Present both Meeks versions and anchor to transcript pp. 17, 66-68 |
| timeline-analyst observation 3 ("Tracking positions reversed") | The 2025 "No Backdoors" post concerned hardware kill switches. Fleet Intelligence software was "Introduced in 2025" (S200; pp. 50-51). The 2026-11-30 step made existing software mandatory for non-U.S. neoclouds | Call it "partly reversed / extended", not a reversal |
| claim-auditor §1 (C8 event: "members of both committees asked questions") | Transcript p. 1 lists only Mast, Moolenaar, Meeks and Khanna present | Correct to the four members plus staff |
| claim-auditor C3d / §3 (AG "no evidence" statement as an unverified lead) | Now sourced to NYT, Politico, Bloomberg and Fox via the agent (S226, S227), still not opened directly. Blanche is not independent | Keep as a lead and add the independence caveat |
| claim-auditor C8c, C8e, C8f, C8g | **Now checked against the transcript; supported in substance** (pp. 16-17, 31-36, 66-68, 75-76). C8g ("routinely deletes") is accurate. Huang also committed to preserve messages going forward (S207) | Upgrade from committee citation to transcript-verified |

## 3. Contrary evidence (against this module's own countercase)

- The 2024 company awareness (p. 70) and the early-2026 evidence (pp. 67-68) undercut the "statements were truthful" defense more than any accuser rhetoric does.
- Continued contact with Alice Huang until mid-2026, after the passport impoundment and the no-sell listing (pp. 116, 181), and the concealment of the relationship from compliance staff (p. 117) are serious governance facts that do not depend on the spy question.
- The exculpatory DOJ/AG statements come from political appointees in an administration that intervened in Huang's reinstatement. The FBI/CIA assessments are anonymously sourced (S225).
- The Supermicro cooperation account comes from Huang's own testimony and a questioner's premise (pp. 64-66). It is not yet confirmed by the court record.

## 4. Confidence and limitations

- **Overall: medium.**
  - High confidence that no formal finding exists against Huang or NVIDIA (C6) and that the accusers' bill sponsorship is documented (S212, S213 primary snippets; the rest via agent).
  - Medium confidence on the transcript analysis: OCR pages, partial line-by-line reading, and pages marked approx.
  - Low confidence on the Senate hearing framing, because there is no full caption transcript.
- **Accessed directly:** S200, S201, S202, S203 (text rendering), S207, S209, S222, S232 (metadata only), S7/S193 (hearing page).
- **Via the Nimble agent or search snippets only:** S211-S221, S223-S231, S234-S236. The agent's lobbying figures (OpenSecrets) and bill cosponsor lists (GovTrack, LegiScan) should be spot-checked on congress.gov and lda.senate.gov. My direct OpenSecrets extract timed out.
- Official committee PDFs (S204, S205) and DocumentCloud (by direct curl) were blocked by the proxy. chinaselectcommittee.house.gov does not resolve for WebFetch, so that host has to be allowed in the session's network settings to fetch it. Wayback was not attempted; earlier modules report it unreachable.
- Not researched: ARI's funding; FEC contributions by individual executives to the accusers; Teter's transcript (not released).

## 5. Next best research action

Pull the SDNY docket for the Supermicro diversion case (*United States v.* the three defendants indicted 2026-03-19; S16/S138) on CourtListener/PACER. Check whether the complaint, indictment or any cooperation or victim filing confirms that NVIDIA supplied the evidence, as Huang testified on pp. 64-66. That single primary record would most directly test the strongest exculpatory claim about NVIDIA's institutional conduct. Second priority: obtain the C-SPAN or committee caption file for the full Senate hearing, from an environment that can reach c-span.org or YouTube timedtext, so that time allocation and the full Warren exchanges can be measured.

## Addendum 2026-12-06: supplied briefing (S500)

Run date: 2026-12-06. Module owner: countercase-analyst. This addendum adds S570-S577. Earlier sections are unchanged. The briefing's own source IDs are written "brief S22" etc. and are **not** this ledger's IDs.

**How the material was accessed (read this first).**
- **The briefing (S500) was read in full.** It is a secondary compilation by an unknown author for an unnamed client. It is treated here as a set of leads, not as evidence.
- **Opened directly (via curl):**
  - Chairman Mast's 2026-11-19 release (S570).
  - The two committee documents it embeds, read from the Scribd pages uploaded by the committee's own account "brianmastforeignaffairs": the 2-page "HFAC Summary" (S571) and the 4-page BIS licence-status table (S572). This is brief S22's document. The minority-site PDF URL the brief cites was refused by the proxy.
  - The committee's 2026-12-02 "Top Five Takeaways" from General Counsel Tim Teter's transcribed interview (S573).
- **Could not be opened:**
  - **Every NVIDIA SEC filing the brief relies on** (brief S01-S21, S27, S28). curl got a proxy 403 and WebFetch got DNS failure on www.sec.gov. The charges ($4.538B and $0.4B), the $2.4B Q3 FY27 shipment figure, the outlook assuming no China revenue, the "15% expectation" wording, and the resignation and reinstatement 8-Ks are therefore **all unverified by this module**. They are the brief's account of company filings.
  - govinfo.gov (brief S17, S18, S26), c4ads.org, techcrunch.com, NPR (HTTP 503), fdd.org, thestar.com.my and timeslive.co.za were all blocked or failed.
  - S574-S577 are search-result summaries only.
- **No Nimble tools were exposed in this session.** WebSearch and curl were the only routes.
- **The S572 text layer interleaves table columns.** Totals and named rows that also appear in the S571 summary are reliable. Row-level pairings that appear only in S572 (date to buyer to quantity) are low confidence.

### A1. Question investigated

Does the supplied briefing change the countercase or report §10? Argue both directions:
- **For Huang/NVIDIA:** the charges and write-downs, the government's own licence approvals, the 15% and 25% arrangements, and the H200 halt.
- **Against:** diversion concerns, buyers on military-company lists, and the CEO resignation and reinstatement, which is treated as a claim.

**Ground rule throughout.** *Licensed sales* are lawful transactions the U.S. government approved. *Smuggling or diversion* means unlicensed movement, usually by third parties through third countries. Evidence about one is not evidence about the other unless a source links them.

### A2. Findings

#### A2.1 Strongest points FOR Huang/NVIDIA (against the accusation hypotheses)

1. **NVIDIA absorbed large losses rather than ship unlicensed.**
   - Per the brief (brief S10, S11, S20; not opened here), NVIDIA booked a **$4.538B** H20 charge in Q1 FY26 and a **$0.4B** H200 charge in H1 FY27.
   - It reported **$0** China data-center Hopper shipments in Q1 FY27 (brief S19).
   - A firm set on getting chips into China by any route would be unlikely to write off billions of dollars of China-specific inventory. This is the best documentary evidence in the brief that NVIDIA's **own direct sales channel** respected licence requirements.
   - **Limit:** it says nothing about downstream third-party diversion of other products (Blackwell through Southeast Asia, Megaspeed), which is the C1/C2 question.
2. **The disputed China sales were government-approved.**
   - BIS approved **879,868** H200/MI325X chips across **21 applications** as of 2026-05-11 (S571, primary; matches brief S23/S24).
   - Every approved row is marked "Approved, not shipped" at that date (S572).
   - Approval sat with BIS and the interagency reviewers, not with NVIDIA. Selling under an approved licence is lawful conduct. That holds even if one judges the policy unwise.
3. **BIS approved selectively.**
   - About 3.44M chips were requested and about 0.88M approved (S571).
   - Several applications were rejected or returned without action, including large Southeast Asia requests for ByteDance and Alibaba Cloud entities. That pairing is low confidence (S572 text layer), but consistent with brief S30.
   - The licensing gate operated as a real check, not a rubber stamp.
4. **The government had its own financial stake and set the terms.**
   - The President announced the 15% (H20) and 25% (H200) arrangements (brief S13, S16; this ledger's S124, S134).
   - Per the brief, the 25% is a **Section 232 tariff** on import for mandatory U.S. testing (brief S17), which NVIDIA says it absorbs. The 15% was an uncodified "expectation" with no disclosed payment (brief S14, S15).
   - Either way, the executive branch was a co-architect and beneficiary of the licensed channel. That weakens any framing of these sales as NVIDIA evading policy.
5. **NVIDIA halted H200 China sales on 2026-11-17.**
   - Multiple outlets report it, relaying the interim CEO's earnings call (S576, snippet; brief S21, S25). The filed outlook reportedly assumes no China data-center compute revenue.
   - This is a conservative compliance-direction step.
   - **Limits:**
     - It was announced while Huang was out of office.
     - No reason was given, and Beijing's import limits are a competing explanation.
     - Whether the halt survived his reinstatement is unknown.
     - It cannot be credited to Huang personally.
6. **The licensed volume is small.** The brief calculates $2.4B as 2.1% of Q3 FY27 revenue. That is hard to square with China access being worth deceiving the government for, though the earlier H20 figures ($4.6B in one quarter) were larger.
7. **The brief's own data check out where tested.**
   - The 8-chip NVIDIA licence dated 2026-04-16, which the brief "could not find" (brief S22), **is in the committee table**: exporter NVIDIA, consignee NVIDIA, 8 chips, approved and not shipped (S572). That is consistent with test or sample units.
   - The table's date column is headed "Date submitted". That confirms the brief's inference that the December 2025 dates are *application* dates, consistent with NVIDIA's "first licence February 2026".

#### A2.2 Strongest points AGAINST Huang/NVIDIA

1. **Approved buyers include Pentagon-listed "Chinese Military Companies."**
   - The committee states that approvals include 75,000 chips for Alibaba, 150,000 for Tencent, 43,000 for Baidu and 4,000 for BYD, all "identified as Chinese Military Companies in the Department of War's latest 1260H list from June 2026" (S571).
   - **Context that cuts back:**
     - Per reporting (S574, S575; snippets only), Alibaba, Baidu and BYD were added on about **2026-06-08**. That is *after* the approvals, whose applications date from Dec 2025 to Mar 2026. Tencent was reportedly listed in 2025, *before* its approval.
     - A 1260H listing is a DoD designation. It is **not** an export-control list and does not bar licences (S574/S575 summaries). The Entity List is the legal bar.
   - Whether these sales sit easily with certification (iv) of the January 2026 rule ("no military … end use or user", brief S18) is a **legal question for qualified counsel**. It is not a finding.
   - BIS, not NVIDIA, accepted the certifications.
2. **The NVIDIA applications named installers that have been flagged for diversion risk.**
   - "All but two" NVIDIA applications list Maginfra, Beijing New Matrix, ZTE Kangxun and Lenovo as entities that "may install the systems in the datacenter."
   - The committee cites "public reports raising questions about diversion risks posed by" Maginfra, New Matrix and Aivres.
   - "Every NVIDIA and AMD application stated that the proposed transfer posed a 'low' risk of diversion" (S571).
   - This is the documentary basis for report C4c. It shows NVIDIA rated risk "low" while naming flagged parties.
   - It does **not** show diversion through these installers. The underlying "public reports" were not opened, so the flag itself is unverified here.
3. **Teter interview (accuser summary only; S573).** This interview is new to the case, and its transcript has not been released. Per the majority's summary:
   - At BIS Under Secretary Kessler's request, Teter shared draft H200 national-security conditions with Alibaba, ByteDance and "perhaps Tencent and Baidu", consolidated their edits, and relayed their position on an interagency call.
   - Chinese buyers asked NVIDIA to use Maginfra and New Matrix. Teter "questioned whether preventing diversion within China mattered."
   - He "must consider the possibility" that Huang wanted him to engage BIS on Megaspeed "as a favor to Alice Huang."
   - NVIDIA "may not have communicated" its Alice-Huang-network sales block to its OEMs, who distribute in Southeast Asia.
   - He might not have treated an unconfirmed location for up to 50 Blackwells in 2025 as a sign of smuggling.
   - These are the most adverse new items. They bear on C2 (control gaps), C4f (the BIS contact) and the candour questions.
   - **They are the accusers' selections and paraphrases. Teter has stated "personal feelings" about Huang's reinstatement, so he may be an adverse witness.** The government-request element (Kessler) also cuts *for* NVIDIA: the consultation was government-initiated.
4. **The diversion environment was known.**
   - The brief records a 2023 licence requirement for some Middle East destinations because of diversion risk (brief S04).
   - It records the 2026-11-19 rule adding Indonesia, Malaysia, Singapore, Thailand and Brazil (brief S26).
   - It reports "media reports of licensees with empty offices" (brief §8, **unsourced in the brief**; not relied on).
   - Third-country diversion risk was officially recognised during the period of Huang's 2025 "no evidence" statements. That fits the report's existing C5a finding and adds nothing new.
5. **The CEO change is a claim, pending timeline-analyst.**
   - The brief gives resignation on 2026-11-12 with Kress as interim CEO (brief S27), and reinstatement on **2026-11-22** (brief S28, an 8-K filed 2026-11-23). The report says 11/23.
   - The SEC was not reachable from here.
   - The resignation fits a governance crisis. It is not evidence of export wrongdoing, and the reinstatement cuts the other way. **Neutral on C1-C4** until the 8-K text (stated reasons, if any) is read.

#### A2.3 Benign or legitimate explanation that fits the new facts

The licensing record fits **an aggressive but lawful seller working a channel the executive branch designed, priced and approved**:
- NVIDIA applied for very large volumes, rated risk "low" (as applicants typically do), and listed the installers its Chinese customers requested.
- BIS approved about a quarter of the volume and rejected the Southeast Asia requests.
- Beijing then blocked imports, NVIDIA wrote down inventory, shipped once, and halted.

Incompetence or over-optimism about diversion risk fits the Teter items as well as intent does. None of this touches the smuggling cases (third parties, unlicensed Blackwell-class servers), which run on a separate track.

#### A2.4 What would change the conclusion

- **Toward the accusations:**
  - Evidence that licensed H200s reached prohibited end users through Maginfra, New Matrix or other installers.
  - A BIS licence suspension or revocation citing NVIDIA's certifications.
  - The released Teter transcript confirming the "favor to Alice Huang" or "diversion within China" passages in context.
  - Proof that NVIDIA's OEMs kept selling to blocked Megaspeed-network entities after NVIDIA's block.
- **Toward Huang/NVIDIA:**
  - The Teter transcript showing the takeaways out of context.
  - The SEC filings confirming the charges, halt and outlook as the brief describes them.
  - Evidence that Tencent's approval complied with certification (iv) as BIS interpreted it.
  - The underlying "public reports" on Maginfra and New Matrix proving thin.

#### A2.5 Source conflicts and selection effects

- **The briefing's frame.** It is a licensing and revenue document for a client. Its subject is the *lawful* channel, so by design it neither supports nor rebuts smuggling or espionage. It flags its own unverified items (brief §11), which is a good sign. Author and client are unknown, so independence is unknown.
- **Accuser overstatement.** Mast's release says NVIDIA requested "to depend on possible chip-smuggling fronts" (S570). The committee's own summary says only that the entities "may install the systems" and that public reports "rais[e] questions about diversion risks" (S571). The release is stronger than its own document. Similarly, "Chinese Military Companies Helped Write U.S. National Security Conditions" (S573) describes a consultation that BIS requested and that Teter relayed.
- **Retroactive labelling.** Calling 2025-26 buyers "Chinese Military Companies" applies a June 2026 designation to earlier applications, in Alibaba's, Baidu's and BYD's cases.
- **Date conflict for the Megaspeed block.** Teter reportedly directed the block in **October 2025** (S573). The DOJ-Commerce statement says June 2025 (S3/S192). These may be different steps (the June "no-sell" listing versus a broader block that included Speedmatrix). This is unreconciled; timeline-analyst should check it.
- **Other date conflicts.** The remote-access rule is dated 2026-11-16 in timeline-analyst and 2026-11-19 in the brief (Federal Register publication). Reinstatement is 11/22 versus 11/23. Both are likely event-date versus filing-date differences.

#### A2.6 Overreach in the report and other modules (from the briefing)

| Item | Issue | Fix |
|---|---|---|
| report §4 "$5.5B H20 charge (S109)" | $5.5B was NVIDIA's *expected* charge (2025-04-15). Per the brief, the booked charge was $4.538B (brief S11; not opened here) | "up to ~$5.5B expected; $4.5B booked (per company filings as relayed by S500; verify)" |
| report §4 "The U.S. government took a 15% and then a 25% revenue share" | Per the brief, the 15% was an uncodified expectation with no payment disclosed, and the 25% is a Section 232 import tariff, not a revenue share. "Took" asserts payment that is not shown | "announced a 15% expectation (H20) and a 25% tariff mechanism (H200); payments not disclosed" |
| report C4c "'nearly a million' figure is unverified" | Now primary: 879,868 approved and 3,444,160 requested, covering NVIDIA and AMD combined (S571) | Update. NVIDIA's own share is not stated in S571 |
| report §10 "Unknown: … the Teter transcript" | The interview took place on 2026-12-02. Only the majority's takeaways are public (S573) | Keep as unknown (transcript), but note that the takeaways exist and are accuser-framed |
| brief §3 "8-chip licence … not found" | Found in S572 | Note for claim-auditor and source-auditor |

### A3. Contrary evidence (against this addendum's own pro-NVIDIA points)

- The charges, halt and outlook come from the brief's account of SEC filings that this module could not open.
- Government approval makes a sale lawful. It does not make NVIDIA's "low risk" certifications accurate. If the flagged installers diverted chips, the approval would not cure a false certification.
- The H200 halt's motive is unknown, and it happened without Huang.
- The Teter items, even discounted for framing, point to compliance gaps at the general-counsel level, and they postdate the June 2025 no-sell action.

### A4. Confidence and limitations

- **Medium-high:** the committee licence figures and installer listings (S571, a primary document read via the committee's own upload; S572 has a jumbled table layer).
- **Low-medium:** the Teter items, because they are accuser summaries with no transcript.
- **Low:** the 1260H listing dates and legal effect (snippets only); and all of the brief's financial figures, because SEC was blocked.
- No Nimble tools were available, and no archive copies were made.

### A5. Effect on report §10, and next action

**§10 should not change in substance.** The briefing concerns the licensed channel. It neither supports C1 (knowing smuggling) nor rebuts it, and it does not touch C3. Recommended edits:
1. **Established:** add "NVIDIA's post-2025 China data-center sales were made under U.S. licences. BIS approved 879,868 H200/MI325X chips across 21 applications, including to firms on DoD's 1260H list (three added after approval), and NVIDIA's applications rated diversion risk 'low' while naming installers flagged in public reports (S571)."
2. **Plausible but unproven:** add "That licensed chips were diverted through the named installers."
3. **Correct §4** as in the table above.
4. **Unknown:** note the Teter takeaways (S573) as accuser-framed leads pending the transcript.

**Next best research action:** from an environment that allows www.sec.gov, open the 2026-11-12 and 2026-11-23 8-Ks and the Q3 FY27 CFO commentary (brief S21, S27, S28). Then request release of the Teter transcript.
