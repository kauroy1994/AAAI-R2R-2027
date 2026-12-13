# Submission checklist

> This checklist describes the repository’s original proposal package. A separate website-refresh branch may merge another proposal’s content into the public site without changing this archived submission package.

Reviewed November 17, 2026 against the [official AAAI 2027 Spring Symposium call](https://aaai.org/conference/spring-symposia/aaai-2027-spring-symposium-series-call-for-proposal/).

**Status: all eight organizers have agreed to serve; the five-page EasyChair submission copy includes all 65 potential participants and a summary of 17 statements.** This package has not been submitted to EasyChair.

## Prepared

- [x] Title, scope, research questions, and format.
- [x] Full preliminary program for March 22–24, 2027 at Santa Clara University.
- [x] Six organizers in the website and proposal: Kaushik Roy, Shahram Rahimi, Subash Neupane, Noorbakhsh Amiri Golilarz, Himanshu Tripathi, and Ashraf Abdul-Muumin.
- [x] Email addresses for all six organizers. Himanshu's and Ashraf's addresses were supplied by the lead organizer; the other four have public institutional sources. Dr. Amiri Golilarz's UA directory lists namirigolilarz@ua.edu.
- [x] The lead organizer has confirmed agreement to serve for all six organizers, including Dr. Noorbakhsh Amiri Golilarz on November 12, 2026.
- [x] Steering Organizers: Alessandro Oltramari and Prof. Amit Sheth. The lead organizer confirmed that both have agreed to guide the symposium’s scope and research directions. They are listed in the Steering Organizers subsection within Organizers.
- [x] Nigel Glenday is the invited speaker on Monday, March 22, 09:20–10:00; Raj Krishnan is the invited speaker on Tuesday, March 23, 09:00–09:40. Both are listed in Speakers, not Organizers. Talk titles are not yet supplied.
- [x] Lab 1: Monday, March 22, 14:00–15:30. Lab 2: Tuesday, March 23, 11:00–12:30.
- [x] Dedicated poster session: Tuesday, March 23, 16:00–17:00. Accepted papers without an oral slot and accepted poster abstracts will be presented there.
- [x] Website, call, proposal source, and five-page PDF use the same speaker assignments, lab times, and poster policy.
- [x] Published the [website](https://kauroy1994.github.io/AAAI-Symposium-Concept/), [draft call](https://kauroy1994.github.io/AAAI-Symposium-Concept/cfp.html), and [interest form](https://forms.gle/RUvA879SEs7ypqVc9). The form alone does not establish participant interest.

- [x] All **65 unique names and affiliations** from the supplied form export appear in Section 5 of the local submission proposal and PDF. No response labels are displayed; the list is described as potential participants.
- [x] Nigel Glenday and Raj Krishnan are already among the 65 respondents and are counted once each.
- [x] Respondent emails are omitted. A concise thematic summary of the 17 statements follows the full list; individual statements are not quoted.
- [x] The full submission PDF remains five pages, including all 65 names and the statement summary.
- [x] Removed the proposal download link from the website and excluded the entire proposal directory from GitHub Pages. The full submission files remain local.

## Required before submission


- [ ] Follow the EasyChair link on the official call; inspect portal-specific fields and upload restrictions, upload the local full-list submission PDF (`private/proposal-submission.pdf`, also supplied as the final download), submit, and save the receipt. The website no longer publishes proposal files. The public call sets **November 17, 2026**, with no submission timezone stated. Decisions are scheduled for **December 8, 2026**.

## Participant responses

The supplied export contains 65 potential participants. All are listed without response labels. Their inclusion records responses to the interest form and does not assert attendance commitments. The original responses remain in the local register. AAAI specifies no minimum number of expressions of interest in the public call.

The form notice allows names and affiliations to accompany the AAAI proposal. It does not establish public-listing permission. The full source, PDF, and local response register are under ignored `private/`; they are excluded from GitHub and Pages. No new respondent identities are published in the repository. Affiliations are taken from the responses, with job titles removed and obvious abbreviation/capitalization normalization; ambiguous abbreviations are retained.

For additional responses, update the local register and source, rebuild the submission copy, and verify the five-page limit.

## Committee breadth

The six organizing committee members are at the University of Alabama. The two steering organizers bring Bosch/Carnegie Bosch Institute and University of South Carolina perspectives and guide scientific scope and research direction. The website and proposal distinguish the committee and steering roles. AAAI prefers organizers from different sites; the organizing team now includes both groups.

## Affiliation review

Ashraf Abdul-Muumin's UA affiliation remains based on the lead organizer's information. Raj Krishnan is the founder and CEO of AI For Services, as confirmed by the lead organizer on November 13, 2026. The speaker assignments were supplied by the lead organizer. Biographical details and source links are recorded in SOURCES.md.

Confirmed keynotes and sponsors are not prerequisites in the public call. AAAI encourages committee collaboration and feedback from prospective participants.

## Evidence handling

Keep replies and correspondence privately. Use `resources/interest-register-template.csv` as a local register under the ignored `private/` directory. Distinguish reviewer-facing inclusion from public listing; a public participant list is optional. If respondents do not approve public disclosure, prepare the reviewer-facing interest list privately rather than committing it here.

## Validation

Run `python scripts/build_proposal.py` and `python scripts/validate.py` for the public copy. Build the submission copy with `python scripts/build_proposal.py --source private/proposal-submission.md --output private/proposal-submission.pdf`, then run `python scripts/validate_submission.py` to check all 65 names and affiliations, the statement summary, schedules, contacts, and page count. The validator checks the merged website roster, selected Monday lightning talks, Tuesday invited speakers, both lab sessions, the poster session, local links, portraits, and the separate proposal PDF's page count. Source provenance and remote URL results appear in [SOURCES.md](../SOURCES.md). Check main-branch validation and Pages deployment in [GitHub Actions](https://github.com/kauroy1994/AAAI-Symposium-Concept/actions).
