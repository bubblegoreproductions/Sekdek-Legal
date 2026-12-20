# SEKDEK LEGAL · Prepublication review

Local review build. No publication or live-site changes. This record documents editorial safeguards and technical testing. Legal accuracy remains subject to independent review.

## Completed corrections

- Added the supplied homepage notice immediately between the opening description and the first action. Preserved the belt analogy, personal note, fictional firm, essay attributions and speculative paper.
- Expanded Privacy, Prompts and practice guidance on disclosure, protective orders, hidden OCR text and metadata, third-party access, backups, retention and clipboard sync. Local score reset has no effect on synced data.
- Clarified the scope of general information in About, with GR 24(d) flagged for verification. Limited examples of helping others to clerical activity. The course discourages choosing claims, advising, drafting, negotiating or appearing for others.
- Lessons 04–06 now distinguish arithmetic from entitlement. Lesson 04 identifies the one-person, one-driver, one-policy-per-side assumptions, established recoverable damages, fault allocation, available limits, full-limit credit, valid coverage, notice and release conditions, exclusions, offsets and deductions. Lesson 05 labels the gap. Lesson 06 considers a zero payment.
- Moved the [verification register](LEGAL_VERIFICATION.md) outside docs. Repository contents are public. The site contains no register link.
- Removed the obsolete Kitsap and inaccessible external paper links. Added LCR 40, SCCAR 1.2 and RCW 48.22.040. Corrected the Labeaume pinpoint and clarified the $17,000 as an uncompensated amount in the model.
- Clarified commencement order, safety retaliation timing, Clark District AI certification, IFCA notice, damages statements, service, ordinary motions versus summary judgment, admissions, arbitration objections and trial requests, and appellate timing. Updated quiz explanations. The ordinary LCR 7 diagram retains its judicial-day labels.

## Verified locally

- Original test suite including standalone editions, 100 questions, 40 lesson views, passing boundary, retry, reset, unavailable or invalid storage and script/style integrity.
- Chromium at 320, 390, 768 and 1440 CSS pixels. Course navigation, quizzes, local score persistence, practice and prompt controls and original PDF bytes. The additional Chromium review verified the skip link, Back/Forward, actual clipboard copy, print-to-PDF, quiz review, absence of the register from the web server and embedded paper in all ten locally fulfilled lesson files.
- axe-core 4.14.1 in an isolated test directory reported zero violations for the selected WCAG A/AA tags across 26 scans at 320 and 1280 pixels. These cover the home page, outline, expanded prompts, informational pages, progress, Lesson 02 opening and practice, quiz and results. Automated scans cannot establish conformance.

## Outstanding legal and editorial decisions

1. Verify the current text and application of GR 24(d), surrounding exceptions and RCW 2.48.180 with Washington counsel. Confirm that the fact-specific prompts and clerical example stay within the educational boundary. Do not treat the fictional motion, Faretta or 28 USC § 1654 as establishing a civil AI right.
2. Confirm the reported Labeaume opinion and subsequent history before treating its discussion as current authority. Verify coverage, credit, release, substitution and reimbursement under applicable policies and law.
3. Recheck effective rules and individual deadlines before release. Confirm the three newly linked texts, federal removal, wage releases, specific case orders, paper citations and quotations.
4. The external review reported 68 retrieved URLs, three indexed only and two unusable destinations in the original catalog. The register separates selected substantive checks from retrieval. All 75 current local requests lacked destination status. Chromium could not reach either OIC page or the state plain-language guidance. Retest these from an allowed network.

## Outstanding technical checks

- Firefox and WebKit binaries were unavailable and their downloads were denied. Test Firefox, Safari, physical touch devices, screen readers, high zoom, forced colors, PDF accessibility and direct disk use. Managed Chrome blocks file URLs. Browser simulation cannot establish these results.
- Confirm host logging, retention, TLS, security headers, content hashes and downloads under the final subpath before launch. Review shared-origin score visibility. Impact remains the first choice with installed fallbacks. Confirm font rights before distributing any font file.
