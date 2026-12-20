"""Generate the editorial source register from the complete unfiltered catalog."""
from pathlib import Path
from resources import r

topics = dict(line.split(' ',1) for line in """rules Locate controlling state and local rules, amendments and exceptions.
help Locate legal aid, self-help resources and referrals for urgent or individual issues.
kc Superior Court case search, e-filing, e-service and working copies are separate steps.
guide Account creation, email activation and access to KC Script.
kd District Court non-attorney registration and case access use a separate process.
ac Locate the appellate filing portal. No appellate training is provided.
apg Check individual appellate registration requirements.
fed After removal check the federal docket, orders and self-represented filing options.
fedg Check per-case CM/ECF authorization and electronic notices separately from PACER access.
opinions Find opinion text and publication status. Check later history separately.
taylor Former counsel fee entitlement and the importance of when settlement became practically certain, pp. 728–29.
tripp UIM settlement notice, impairment of recovery rights and prejudice. Check policy and facts.
med Conditional Medicare payments, recovery correspondence and final repayment amounts.
wac Insurer practices including the basis for denials or compromise offers under subsection (13).
ifcag Confirm the prescribed IFCA notice content, recipients, mailing and timing.
service OIC service eligibility, insurer domicile, delivery, copies and fees.
forms Find current local pleadings and Notice of Court Date forms.
lcr Ordinary civil motions, judicial-day schedule, limits, working copies and proposed orders.
kcarr Eligibility procedure, statement of arbitrability, schedule and objections.
sccar Trial de novo trigger, filing, signature, service, proof and time limit.
waiver King County waiver forms and submission steps.
lni Separate workplace retaliation from wage intake and check agency deadlines. Does not establish wage-release validity.
clark Check local AI disclosure requirements for covered materials and exceptions.
plain State agency plain-language policy and its limits outside agency communications.
pl Federal agency document scope and section 6 limits on judicial enforcement.
faretta Criminal self-representation subject to conditions. No general civil AI entitlement follows.
fedlaw Personal appearance or counsel in federal courts subject to court rules.
art Author attribution and context for the fictional motion and artistic commentary.
limit Potential three-year injury limitation under subsection (2), subject to accrual and exceptions.
start Tolling through commencement and the conditional 90-day second step.
lien Attorney lien basis and scope, distinct from entitlement and calculation.
uim Underinsured status and comparison of recoverable damages to applicable limits. Verify policy terms independently.
ifca First-party eligibility, unreasonable denial, advance notice, receipt and cure.
arb Arbitration agreement validity, enforceability and allocation of threshold issues.
trial Court arbitration trial de novo procedures and effect of an unchallenged award.
costs Fee and cost exposure when a requesting party fails to improve its position.
fees Fee exposure in qualifying actions under the statutory small-damages scheme.
upl Restrictions and penalties for unauthorized practice. Permission to view records is insufficient.
injury Amount sought in a personal injury complaint and separate statement procedure.
safety Safety retaliation complaint route and filing period.
gr14 Paper dimensions, margins and exceptions.
gr141 Citation and nonbinding status of qualifying unpublished decisions.
gr24 Practice of law, authorized exceptions and subsection (d) general information boundary.
gr31 Public access to court records, exclusions and personal identifiers.
gr34 Civil fee waiver eligibility, supporting documents and covered fees.
cr4 Summons and initial process, authorized service and proof.
cr5 Later filings, service recipients, methods and timing.
cr6 Time computation, extensions and service-related adjustments.
cr8 Pleading claims, defenses and requested relief.
cr10 Caption, form, numbered allegations and exhibits.
cr11 Signer responsibility and inquiry into fact and law, including AI-assisted filings.
cr12 Response periods, objections and potential waiver of defenses.
cr26 Discovery scope, litigation preparation material and protective measures.
cr36 Admission requests, response period and consequences of silence.
cr41 Voluntary dismissal requirements and effect on pending claims.
cr56 Summary judgment scheduling, supporting proof and response deadlines.
r22 Decisions appealable as of right.
r25 Issue preservation and scope of review.
r51 Initiating review and notice requirements.
r52 Time for notice of appeal or discretionary review, triggering orders and exceptions.
r92 Report of proceedings arrangements and timing.
r96 Designation of clerk’s papers and exhibits.
r102 Brief filing and service schedule.
r103 Required contents of briefs.
r104 Preparation and form of briefs.
r1817 Formatting, length limits and certification.
r181 Appellate fees, expenses, requests and deadlines.
r134 Petition for Supreme Court review, timing and grounds.
r2 Alias of r22 covering decisions appealable as of right.
spell Source and attribution for the author’s essay on language and control.
ham Full-limit credit discussion on printed p. 11. Central issue concerned IFCA after payment. Check reporter and subsequent history.
lcr40 King County motion calendar routing and assignment.
sccar12 Court arbitration scope, county authorization, action type, waiver and stipulation.
substitution UIM recovery rights and substitution of payment before settlement. Check timing and policy separately.
cr2a Proof of disputed agreements in pending proceedings.""".splitlines())


RETRIEVED = set("rules help kc guide kd ac apg fed fedg opinions taylor tripp med wac forms lcr kcarr sccar waiver lni clark pl faretta fedlaw art limit start lien uim ifca arb trial costs fees upl injury safety gr14 gr141 gr24 gr31 gr34 cr4 cr5 cr6 cr8 cr10 cr11 cr12 cr26 cr36 cr41 cr56 r22 r25 r51 r52 r92 r96 r102 r103 r104 r1817 r181 r134 r2 spell ham cr2a".split())
INDEXED = {'plain','ifcag','service'}
NEW = {'substitution','sccar12','lcr40'}
# Scope is deliberately narrower than the topic column.
CHECKS = {
    'limit':'General three-year example under (2).',
    'start':'Conditional 90 days and order of acts.',
    'safety':'90 days from safety retaliation violation, possible extension.',
    'clark':'District LGR 30.I certification, editing and ordinary spelling/grammar exclusion.',
    'ham':'Hamilton discussion and pinpoint only. Precedential status open.',
    'ifca':'Subsection (8) recipients, receipt, resolution period and limited tolling.',
    'injury':'Prayer versus separate requested statement.',
    'lcr':'Ordinary 9/4/2 judicial days, 4:30 p.m., orders, working copies, numbering and word limits.',
    'cr56':'28/11/5 calendar days, special adjustment and separate cutoff.',
    'cr36':'General 30 days, defendant protection and court variations.',
    'kcarr':'Schedule and narrow 14-day objection provision.',
    'sccar':'Trigger, signature, 20 days, filing, service and late proof distinction.',
    'gr24':'General education boundary in (d) only.',
    'faretta':'Criminal self-representation context only.',
    'r52':'Route, entry, timely motions and exceptions before counting.',
    'service':'Review reports domestic-company exclusion. Direct text still needed.',
    'art':'Attribution only. Matching paper draft unconfirmed.',
    'uim':'Model arithmetic checked separately. Coverage and entitlement remain open.',
}

def register(course, extras):
    assert topics.keys()==r.keys()==RETRIEVED|INDEXED|NEW
    lines = ['# SEKDEK LEGAL / Editorial verification register','',
        'Editorial working document · Washington civil edition','',
        'Evidence comes from the author-supplied ChatGPT review dated 19 December 2026 of the original manuscript and register. The reviewer did not inspect this build. Retrieval means the reader returned material. It does not establish currency, precedential value, applicability or legal clearance. Selected checks summarize only the stated comparison. All other propositions remain open. No independent legal verification is claimed by this build.','',
        'Original inventory of 73 distinct URLs included 68 retrieved, three indexed only, one Kitsap error page and one inaccessible paper. Both failed references were retired. The Principle uses the local 52-page PDF. Its citations need separate review. Three new official links were supplied without individual retrieval results. The current catalog has 75 keys and 74 distinct URLs because r2 duplicates r22. Unused entries supply no lesson instruction.','',
        'Local proxy checks could not establish destination status. Chromium retries of the three indexed pages failed at the tunnel. The UIM arithmetic checks out under the listed assumptions. $40,000 minus $25,000 gives a $15,000 gap. If paid in full alongside $8,000, gross recovery is $23,000 and $17,000 remains uncompensated. No payment or higher offer is assured.','']
    lines += [f'- {i:02} · {lesson["t"]}' for i,lesson in enumerate(course,1)]
    lines += ['', '| Source | Sections | Proposition to check | External access | Substantive review |','|---|---|---|---|---|']
    for k,(label,url) in r.items():
        sections=[f'{i:02}' for i,c in enumerate(course,1) if k in c['refs']]
        for name,content in extras.items():
            if any(s.startswith('!') and k in s[1:].split() for s in content):
                sections.append({'library':'Reading room','privacy':'Privacy','about':'About'}[name])
        access='Retrieved' if k in RETRIEVED else 'Indexed only' if k in INDEXED else 'Added, retrieval unconfirmed'
        check=CHECKS.get(k,'Open')
        lines.append(f'| {k} [{label}]({url}) | {", ".join(sections) or "Unused"} | {topics[k]} | {access} | {check} |')
    return '\n'.join(lines)+'\n\n'+Path('deadlines.md').read_text()
