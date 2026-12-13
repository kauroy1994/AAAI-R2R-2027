![R to R: Reasoning to Readiness and Neuro Symbolic and Verifiable AI for Safe Intelligent Systems](assets/banner.svg)

# Reasoning to Readiness (R to R)

### Neuro Symbolic and Verifiable AI for Safe Intelligent Systems

**A proposed AAAI 2027 Spring Symposium · March 22–24, 2027 · Santa Clara University, California**

[Call for papers](cfp.html) · [Express interest](https://forms.gle/RUvA879SEs7ypqVc9) · [Official AAAI call](https://aaai.org/conference/spring-symposia/aaai-2027-spring-symposium-series-call-for-proposal/)

## Overview

**How can we tell when an AI system is ready for use beyond a demonstration?**

R to R (Reasoning to Readiness) brings together researchers and practitioners studying how AI systems use memory, knowledge, rules, causal models, and verification to support reliable behavior. The symposium preserves its original focus on practical evaluation of AI agents while widening the conversation to health AI, neuro-symbolic learning and reasoning, formal verification, and AI safety.

Participants will compare research and case studies, examine what works and where systems fail, and work through two practical labs. The aim is to develop useful guidance on what to test before a pilot, how to report evidence and limitations, and which decisions should remain with people.

The program connects communities that often publish separately but face shared challenges: uncertainty, robustness, fairness, human oversight, causal reasoning, and safety guarantees. It will welcome real use cases, positive and negative results, reproducible artifacts, and discussion of evidence that can inform AI policy.

The supplied proposal gives a broad attendance range of **40–75 participants**. The existing R to R working target remains **50–65**; as of November 17, 2026, **65 potential participants** had responded to the interest form.

## Research agenda

### 01 · Cognitive architectures and memory

How should memory, learning, planning, and human review work together? Topics include tracking where stored information came from, updating outdated knowledge, reusing skills across tasks, and checking whether learning a new task harms earlier capabilities.

### 02 · Neuro-symbolic reasoning and action

How can knowledge graphs, ontologies, rules, logic, and executable checks improve an AI system’s decisions? We will examine which components check or authorize actions, what those checks cover, and how systems respond to missing or conflicting information.

### 03 · Causal reasoning and decision support

What can an AI system conclude about the effects of an action? Topics include causal models, interventions, counterfactual questions, and uncertainty. Contributions should explain the assumptions behind a conclusion and when a system should ask for more information or human help.

### 04 · Evaluation and practical use

What should be measured before an AI system is used in a real workflow? Topics include integration with existing systems, access permissions, changes in data or operating conditions, error detection, recovery, cost, and the time required for human review.

### 05 · Reliable and equitable health AI

How can clinical prediction, decision support, medical imaging, and monitoring remain calibrated, robust, fair across populations, and clinically meaningful? The discussion will connect health research to transparent evaluation and clearly assigned human responsibility.

### 06 · Formal verification and AI safety

How can verification and assurance methods establish useful properties of neural networks, agents, multi-agent systems, and AI-enabled software? Topics include robustness, uncertainty, specification failures, oversight, misuse, and human-compatible system design.

## Industry readiness

We will discuss each system’s data, reasoning, permissions, reliability, cost, and human oversight.

| Area | Main question | What to report |
| --- | --- | --- |
| Knowledge and data | Is the information suitable and up to date? | Sources, versions, permissions, and known gaps. |
| Reasoning | Do the tests support the system’s claims? | Assumptions, comparisons, results, and limitations. |
| Permissions and security | Can the agent act only within its authority? | Access controls, approval checks, and security tests. |
| Reliability and recovery | What happens when something goes wrong? | Error detection, human intervention, and recovery tests. |
| Cost and usefulness | Does it improve on a reasonable alternative? | Task success, response time, computing cost, and staff effort. |
| Human responsibility | Who reviews decisions and changes? | Review procedures, responsibilities, and incident handling. |

Reports should describe test conditions, sample sizes, findings, uncertainty, and the limits of the evaluation. Comparisons should give competing approaches similar information and resources where possible.

### Labs

**Lab 1: Designing an agent.** Groups will work with a fictional supplier-delay and approval process. They will identify the information and permissions an agent needs, compare possible designs with a simpler approach, and decide how to test them.

**Lab 2: Testing failures and recovery.** Groups will examine outdated information, conflicting instructions, missing approvals, and tool failures. They will specify how the agent should respond and which decisions require human review. A second case from service operations will test whether the same methods are useful in a different setting.

**Panel discussion.** Researchers and practitioners will review example cases and discuss whether the available results support a pilot and what further testing is needed.

Paper worksheets and simple local examples will be available. Coding is optional, and participation will not require paid APIs or specialized hardware. Exercises will use fictional, public, or approved material.

## Symposium format and expected outcomes

The proposed program combines invited talks, short lightning talks, contributed oral presentations, moderated discussion, an artifact demonstration session, two practical labs, and a poster session. The artifact session is intended for tools, datasets, benchmarks, verification methods, and working prototypes; demonstrations are not a separate publication track.

The meeting aims to produce a shared research agenda, candidate benchmarks and evaluation questions, evidence-based guidance for AI policy, new cross-disciplinary collaborations, and a curated set of reproducible artifacts. With contributor consent, a public follow-up summary will identify open problems, promising methods, and opportunities for shared infrastructure.

## Program

All times are local to Santa Clara (Pacific Daylight Time, UTC−7). This is a preliminary program; speaker availability, acceptance, and final session details remain subject to confirmation.

### Monday, March 22: Architectures and applications

| Time | Session |
| --- | --- |
| 09:00–09:15 | Welcome and introduction to the symposium questions. |
| 09:15–09:35 | Proposed lightning talk: Suchi Saria (Johns Hopkins University) — computational health, clinical prediction, and decision support. |
| 09:35–09:55 | Proposed lightning talk: Artur d’Avila Garcez (City St George’s, University of London) — neuro-symbolic learning, logic, and interpretable reasoning. |
| 09:55–10:15 | Proposed lightning talk: Clark Barrett (Stanford University) — automated reasoning, neural-network verification, formal methods, and AI safety. |
| 10:15–10:30 | Application challenges from research and industry; questions for the speakers. |
| 10:30–11:00 | Coffee break. |
| 11:00–12:30 | Contributed talks on memory, knowledge representation, and planning, followed by discussion. |
| 12:30–14:00 | Lunch. |
| 14:00–15:30 | Lab 1: designing an agent for supplier delays and approval decisions. |
| 15:30–16:00 | Coffee break. |
| 16:00–17:00 | Group reports and discussion of the proposed designs. |
| 18:00–19:00 | AAAI series reception. |

### Tuesday, March 23: Evaluation and failure analysis

| Time | Session |
| --- | --- |
| 09:00–09:40 | Invited talk and discussion: Nigel Glenday (Graphite Atlas). |
| 09:40–10:20 | Invited talk and discussion: Raj Krishnan (AI For Services). |
| 10:20–10:30 | Joint questions and discussion. |
| 10:30–11:00 | Coffee break. |
| 11:00–12:30 | Lab 2: testing outdated information, missing approvals, and tool failures. |
| 12:30–14:00 | Lunch. |
| 14:00–14:45 | Artifact demonstrations: tools, datasets, benchmarks, verification methods, and reproducible systems. |
| 14:45–15:30 | Panel and audience discussion: when is an agent ready for a pilot? |
| 15:30–16:00 | Coffee break. |
| 16:00–17:00 | Poster session: accepted papers and poster abstracts, with discussion at each poster. |
| 18:00–19:00 | AAAI series plenary. |

### Wednesday, March 24: Open questions and next steps

| Time | Session |
| --- | --- |
| 09:00–10:30 | Lab reports and discussion of the results. |
| 10:30–11:00 | Coffee break. |
| 11:00–12:00 | Discussion of open research questions and possible joint studies. |
| 12:00–12:30 | Closing discussion and next steps. |

The 90-minute contributed-paper session will include short talks and questions. Accepted papers not selected for an oral talk, together with accepted poster abstracts, will be presented in the Tuesday poster session. Authors will be available to discuss their work at their posters. Both labs are open to all participants; coding is optional.

## Participation

### Express interest now

Complete the **[interest form](https://forms.gle/RUvA879SEs7ypqVc9)** with your name, affiliation, and interests, or contact [Dr. Kaushik Roy](mailto:kroy2@ua.edu?subject=R%20to%20R%202027%20expression%20of%20interest). You can express interest without committing to attend.

In the form, please indicate whether we may include your name and affiliation in the proposal and whether you agree to a public listing.

### Proposed contribution formats after acceptance

The **[call for papers and participation](cfp.html)** gives the topics, submission guidance, and review process.

| Contribution | Proposed length |
| --- | --- |
| Long research and position papers; industry and operational case studies | Up to 4 pages |
| Short research and position papers; demonstrations | Up to 2 pages |
| Poster abstracts; participation statements | Up to 1 page |

**Oral talks and posters.** A limited number of accepted papers will be selected for the 90-minute contributed-paper session. Other accepted papers and accepted poster abstracts will be presented in the **poster session on Tuesday, March 23, 16:00–17:00**. Authors will discuss their work with participants at their posters. The same review criteria apply to papers presented orally and as posters.

We welcome early work and negative results. Reviews will consider relevance, clarity, the methods and results appropriate to the submission, and its value for discussion. Reviewers with a conflict of interest will not assess a submission.

Submissions will open if AAAI accepts the symposium. Final deadlines, formatting, submission instructions, and publication arrangements will be announced after coordination with AAAI.

### Attendance and accessibility

Presentations, including posters, will be in person, and all participants, including organizers, must register with AAAI. Registration, travel, accommodation, and visa information will follow AAAI’s processes. [Official guidance](https://aaai.org/conference/spring-symposia/aaai-2027-spring-symposium-series-call-for-proposal/)

We will provide readable materials, allow time for questions, and offer written ways to contribute during sessions. Accessibility and any livestream requests will be discussed with AAAI and the venue. AAAI’s event Code of Conduct applies. [Series information](https://aaai.org/conference/spring-symposia/aaai-2027-spring-symposium-series/)

## Speakers

The Verifiable AI proposal lists prospective invitees; it does not identify a separate, confirmed lightning-talk slate. The three Monday talks below are proposed selections from that prospective list. Availability and participation remain to be confirmed.

### Proposed Monday lightning talks

<div class="people-grid">

<div class="person-card speaker-card">
<div class="portrait-placeholder" aria-hidden="true">SS</div>
<h3>Suchi Saria</h3>
<p><strong>Monday, March 22 · 09:15–09:35</strong><br />Johns Hopkins University</p>
<p>Suggested focus: computational health, clinical prediction, and decision support.</p>
</div>

<div class="person-card speaker-card">
<div class="portrait-placeholder" aria-hidden="true">AG</div>
<h3>Artur d’Avila Garcez</h3>
<p><strong>Monday, March 22 · 09:35–09:55</strong><br />City St George’s, University of London</p>
<p>Suggested focus: neuro-symbolic learning, logic, and interpretable reasoning.</p>
</div>

<div class="person-card speaker-card">
<div class="portrait-placeholder" aria-hidden="true">CB</div>
<h3>Clark Barrett</h3>
<p><strong>Monday, March 22 · 09:55–10:15</strong><br />Stanford University</p>
<p>Suggested focus: automated reasoning, neural-network verification, formal methods, and AI safety.</p>
</div>

</div>

### Invited speakers on Tuesday

<div class="people-grid">

<div class="person-card speaker-card">
<img src="assets/organizers/nigel-glenday.jpg" alt="Nigel Glenday" loading="lazy" width="180" height="180" />
<h3>Nigel Glenday</h3>
<p><strong>Tuesday, March 23 · 09:00–09:40</strong><br />Graphite Atlas</p>
<p>Nigel Glenday is the founder and CEO of Graphite Atlas, which maps business processes and develops automation and AI systems. He previously held CFO and COO roles in asset management. His work connects business operations with the practical use of AI.</p>
<p><a href="https://www.graphiteatlas.com/">Company profile</a> · <a href="mailto:nglenday@graphiteatlas.com">Contact</a></p>
</div>

<div class="person-card speaker-card">
<img src="assets/organizers/raj-krishnan.jpg" alt="Raj Krishnan" loading="lazy" width="180" height="180" />
<h3>Raj Krishnan</h3>
<p><strong>Tuesday, March 23 · 09:40–10:20</strong><br />Founder and CEO, AI For Services</p>
<p>Raj Krishnan is the founder and CEO of AI For Services, a company developing AI applications for business processes. Its work includes automating requests for proposals and customer-support workflows, and connecting AI applications with existing enterprise systems.</p>
<p><a href="https://aiforservices.com/">Company website</a> · <a href="mailto:raj@aiforservices.com">Contact</a></p>
</div>

</div>

Talk titles will be announced. The three proposed lightning-talk speakers are prospective invitees, not confirmed participants.

## Organizers

### Organizing Committee

The existing R to R organizers are retained below, together with the additional organizers named in the supplied Verifiable AI proposal.

<div class="people-grid">

<div class="person-card">
<img src="assets/organizers/kaushik-roy.jpg" alt="Dr. Kaushik Roy" loading="lazy" width="180" height="180" />
<h3>Dr. Kaushik Roy</h3>
<p><strong>Lead organizer · Scientific program</strong><br />Assistant Professor of Computer Science, The University of Alabama.</p>
<p>Program planning, paper review, invitations, and coordination with AAAI.</p>
<a href="https://eng.ua.edu/eng-directory/dr-kaushik-roy/">UA faculty profile</a>
<p><a href="mailto:kroy2@ua.edu">kroy2@ua.edu</a></p>
</div>

<div class="person-card">
<img src="assets/organizers/shahram-rahimi.jpg" alt="Dr. Shahram Rahimi" loading="lazy" width="180" height="180" />
<h3>Dr. Shahram Rahimi</h3>
<p><strong>Faculty organizer · Research program</strong><br />Professor and Head of the Department of Computer Science, The University of Alabama.</p>
<p>Invitations to researchers and discussions across AI research and industry.</p>
<a href="https://eng.ua.edu/eng-directory/dr-shahram-rahimi/">Faculty profile</a>
<p><a href="mailto:srahimi1@ua.edu">srahimi1@ua.edu</a></p>
</div>

<div class="person-card">
<img src="assets/organizers/subash-neupane.jpg" alt="Dr. Subash Neupane" loading="lazy" width="180" height="180" />
<h3>Dr. Subash Neupane</h3>
<p><strong>Faculty organizer · Evaluation</strong><br />Assistant Professor, The University of Alabama.</p>
<p>Evaluation, explainability, and AI applications in healthcare and other settings.</p>
<a href="https://eng.ua.edu/eng-directory/dr-subash-neupane/">Faculty profile</a>
<p><a href="mailto:sneupane4@ua.edu">sneupane4@ua.edu</a></p>
</div>

<div class="person-card">
<img src="assets/organizers/noorbakhsh-amiri-golilarz.jpg" alt="Dr. Noorbakhsh Amiri Golilarz" loading="lazy" width="180" height="180" />
<h3>Dr. Noorbakhsh Amiri Golilarz</h3>
<p><strong>Cognitive systems · Lab design</strong><br />Assistant Professor of Computer Science, The University of Alabama; Director of the BRAINS Lab.</p>
<p>His research includes AI, computer vision, robotics, and cognitive neuroscience. He will contribute to lab design and discussions of cognitive systems and applications.</p>
<p><a href="https://eng.ua.edu/eng-directory/dr-noorbakhsh-amiri-golilarz/">UA faculty profile</a> · <a href="https://sites.ua.edu/brains/team/">BRAINS Lab</a></p>
<p><a href="mailto:namirigolilarz@ua.edu">namirigolilarz@ua.edu</a></p>
</div>

<div class="person-card">
<img src="assets/organizers/himanshu-tripathi.jpg" alt="Himanshu Tripathi" loading="lazy" width="180" height="180" />
<h3>Himanshu Tripathi</h3>
<p><strong>Student organizer</strong><br />The University of Alabama.</p>
<p>Student organizing support and symposium coordination.</p>
<a href="https://sites.ua.edu/brains/team/">BRAINS Lab profile</a>
<p><a href="mailto:htripathi@crimson.ua.edu">htripathi@crimson.ua.edu</a></p>
</div>

<div class="person-card">
<img src="assets/organizers/ashraf-abdul-muumin.jpg" alt="Ashraf Abdul-Muumin" loading="lazy" width="180" height="180" />
<h3>Ashraf Abdul-Muumin</h3>
<p><strong>Student organizer</strong><br />The University of Alabama.</p>
<p>Student organizing support and symposium coordination.</p>
<a href="https://github.com/chirix33">Profile</a>
<p><a href="mailto:aashraf@crimson.ua.edu">aashraf@crimson.ua.edu</a></p>
</div>

<div class="person-card proposal-organizer">
<div class="portrait-placeholder" aria-hidden="true">AN</div>
<h3>Apurva Narayan</h3>
<p><strong>General chair · Health and trustworthy AI coordination</strong><br />Western University.</p>
<p><a href="mailto:Apurva.narayan@uwo.ca">Apurva.narayan@uwo.ca</a></p>
</div>

<div class="person-card proposal-organizer">
<div class="portrait-placeholder" aria-hidden="true">RSN</div>
<h3>Runjhun Saran Narayan</h3>
<p><strong>Program coordination · Participant and artifact logistics</strong><br />University of Waterloo.</p>
<p><a href="mailto:runjhun.saran@uwaterloo.ca">runjhun.saran@uwaterloo.ca</a></p>
</div>

<div class="person-card proposal-organizer">
<div class="portrait-placeholder" aria-hidden="true">HQ</div>
<h3>Hong Qin</h3>
<p><strong>Technical program coordination · Verification-focused sessions</strong><br />Old Dominion University.</p>
<p><a href="mailto:hqin@odu.edu">hqin@odu.edu</a></p>
</div>

<div class="person-card proposal-organizer">
<div class="portrait-placeholder" aria-hidden="true">UR</div>
<h3>Umair Rehman</h3>
<p><strong>Outreach · Industry engagement and demonstrations</strong><br />Western University.</p>
<p><a href="mailto:urehman6@uwo.ca">urehman6@uwo.ca</a></p>
</div>

<div class="person-card proposal-organizer">
<div class="portrait-placeholder" aria-hidden="true">IS</div>
<h3>Ilia Sucholutsky</h3>
<p><strong>Human–AI alignment · Program committee and invited-speaker outreach</strong><br />Purdue University.</p>
<p><a href="mailto:isucholu@purdue.edu">isucholu@purdue.edu</a></p>
</div>

<div class="person-card proposal-organizer">
<div class="portrait-placeholder" aria-hidden="true">DL</div>
<h3>Dhanashree Lele</h3>
<p><strong>Applied machine learning and deployment · Practitioner engagement</strong><br />University of Illinois System.</p>
<p><a href="mailto:dhanashree.lele.24@gmail.com">dhanashree.lele.24@gmail.com</a></p>
</div>

<div class="person-card proposal-organizer">
<div class="portrait-placeholder" aria-hidden="true">BS</div>
<h3>Biplav Srivastava</h3>
<p><strong>Neuro-symbolic and trusted AI · Theory-to-practice, use cases, policy evidence, and benchmarks</strong><br />University of South Carolina.</p>
<p><a href="mailto:biplav.s@sc.edu">biplav.s@sc.edu</a></p>
</div>

<div class="person-card proposal-organizer">
<div class="portrait-placeholder" aria-hidden="true">AM</div>
<h3>Abhinav Mathur</h3>
<p><strong>Responsible AI and platform integrity · Industry deployment</strong><br />Google.</p>
<p><a href="mailto:abhinavmathur@google.com">abhinavmathur@google.com</a></p>
</div>

<div class="person-card proposal-organizer">
<div class="portrait-placeholder" aria-hidden="true">PS</div>
<h3>Pragya Sharma</h3>
<p><strong>Risk analytics and statistical modeling · High-stakes evidence and evaluation</strong><br />Nationwide.</p>
<p><a href="mailto:sharmp7@nationwide.com">sharmp7@nationwide.com</a></p>
</div>

<div class="person-card proposal-organizer">
<div class="portrait-placeholder" aria-hidden="true">BK</div>
<h3>Björn Krüger</h3>
<p><strong>Digital health and telemedicine · Clinical deployment and wearable sensing</strong><br />University of Bonn.</p>
<p><a href="mailto:bkrueger@uni-bonn.de">bkrueger@uni-bonn.de</a></p>
</div>

</div>

### Steering Organizers

Scientific direction for the symposium’s scope and research program.

<div class="people-grid">

<div class="person-card steering-card">
<img src="assets/organizers/alessandro-oltramari.jpg" alt="Dr. Alessandro Oltramari" loading="lazy" width="180" height="180" />
<h3>Dr. Alessandro Oltramari</h3>
<p><strong>Steering organizer</strong><br />Senior Manager, Bosch Research; President, Carnegie Bosch Institute.</p>
<p>His research connects knowledge representation, learning, and neuro-symbolic AI.</p>
<p><a href="https://carnegiebosch.cmu.edu/team/bios/oltramari-alessandro.html">Profile</a></p>
<p><a href="mailto:aoltrama@andrew.cmu.edu">aoltrama@andrew.cmu.edu</a></p>
</div>

<div class="person-card steering-card">
<img src="assets/organizers/amit-sheth.jpg" alt="Prof. Amit Sheth" loading="lazy" width="180" height="180" />
<h3>Prof. Amit Sheth</h3>
<p><strong>Steering organizer</strong><br />Professor of Computer Science and Engineering, University of South Carolina; founding director of its Artificial Intelligence Institute.</p>
<p>His research includes knowledge graphs, natural language processing, and AI systems that combine knowledge with learned models.</p>
<p><a href="https://sc.edu/study/colleges_schools/engineering_and_computing/faculty-staff/amitsheth.php">Faculty profile</a></p>
<p><a href="mailto:amit@sc.edu">amit@sc.edu</a></p>
</div>

</div>

## Dates and status

| Milestone | Date or status |
| --- | --- |
| Organizer proposal due to AAAI | November 17, 2026. |
| AAAI proposal decisions | Scheduled for December 8, 2026; this page continues to mark acceptance as pending. |
| AAAI series registration opens | December 29, 2026. |
| R to R paper/case submission deadline | Not announced; contingent on symposium acceptance. |
| Invited speakers | Nigel Glenday and Raj Krishnan, Tuesday, March 23; talk titles to be announced. |
| Proposed lightning talks | Suchi Saria, Artur d’Avila Garcez, and Clark Barrett, Monday, March 22; proposed invitations, not confirmed. |
| Proposed symposium | March 22–24, 2027 at Santa Clara University. |

## References

**R1.** John E. Laird, Christian Lebiere, and Paul S. Rosenbloom. 2017. A Standard Model of the Mind: Toward a Common Computational Framework across Artificial Intelligence, Cognitive Science, Neuroscience, and Robotics. *AI Magazine*, 38(4), 13–26. [doi:10.1609/aimag.v38i4.2744](https://doi.org/10.1609/aimag.v38i4.2744).

**R2.** Artur d’Avila Garcez and Luis C. Lamb. 2023. Neurosymbolic AI: the 3rd wave. *Artificial Intelligence Review*. [doi:10.1007/s10462-023-10448-w](https://doi.org/10.1007/s10462-023-10448-w).

**R3.** Bernhard Schölkopf, Francesco Locatello, Stefan Bauer, Nan Rosemary Ke, Nal Kalchbrenner, Anirudh Goyal, and Yoshua Bengio. 2021. Toward Causal Representation Learning. *Proceedings of the IEEE*. [doi:10.1109/JPROC.2021.3058954](https://doi.org/10.1109/JPROC.2021.3058954).

**R4.** Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and Yuan Cao. 2023. ReAct: Synergizing Reasoning and Acting in Language Models. *ICLR*. [NSF public-access record](https://par.nsf.gov/biblio/10451467-react-synergizing-reasoning-acting-language-models).

**R5.** Sayash Kapoor, Benedikt Stroebl, Zachary S. Siegel, Nitya Nadgir, and Arvind Narayanan. 2024. AI Agents That Matter. *arXiv:2407.01502*. [Preprint](https://arxiv.org/abs/2407.01502).

**R6.** Edoardo Debenedetti, Jie Zhang, Mislav Balunovic, Luca Beurer-Kellner, Marc Fischer, and Florian Tramèr. 2024. AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents. *NeurIPS Datasets and Benchmarks*. [Proceedings](https://proceedings.nips.cc/paper_files/paper/2024/hash/97091a5177d8dc64b1da8bf3e1f6fb54-Abstract-Datasets_and_Benchmarks_Track.html).

**R7.** National Institute of Standards and Technology. 2023. Artificial Intelligence Risk Management Framework (AI RMF 1.0). *NIST AI 100-1*. [Publication](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10).
