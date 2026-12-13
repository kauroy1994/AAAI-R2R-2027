![R to R: Reasoning to Readiness and Neuro Symbolic and Verifiable AI for Safe Intelligent Systems](assets/banner.svg)

# Reasoning to Readiness (R to R)

### Neuro Symbolic and Verifiable AI for Safe Intelligent Systems

**A proposed AAAI 2027 Spring Symposium · March 22–24, 2027 · Santa Clara University, California**

[Call for papers](cfp.html) · [Express interest](https://forms.gle/RUvA879SEs7ypqVc9) · [Official AAAI call](https://aaai.org/conference/spring-symposia/aaai-2027-spring-symposium-series-call-for-proposal/)

## Overview

**What evidence shows an AI system is ready for use beyond a demonstration?**

Reasoning to Readiness asks what evidence is needed before an AI system can be trusted in practice. Healthcare is a starting point: a system used for clinical prediction, decision support, imaging, or monitoring must show where it works, where it fails, and when a person should intervene. Similar questions arise in industry, public services, and other domains. We invite research that uses neuro-symbolic or causal reasoning, formal verification, and empirical evaluation to answer those questions.

The program pairs research talks with two practical labs, an artifact demonstration session, posters, and a panel. We welcome real deployment cases and negative results, including methods that worked in the lab but did not hold up in practice.

## Research agenda

### Reliability in healthcare and other domains

How do systems perform when data are incomplete, workflows change, or results differ across populations? We welcome work on clinical prediction, imaging, and monitoring alongside studies in industrial operations, public services, and other settings.

### Neuro-symbolic reasoning, memory, and action

How do knowledge graphs, logic, constraints, and memory change what a system can infer or do? Studies may examine where knowledge comes from, how it is updated, or how a system handles conflicting evidence.

### Causal reasoning and decision support

What assumptions justify a claim about the effects of an action? We welcome work on interventions, counterfactuals, and uncertainty, including when a system should request more information or defer to a person.

### Formal verification and safety

Which properties can be established, under what assumptions, and which failure modes still need testing? Topics include verification of models, agents, and AI-enabled software, as well as specification, oversight, and recovery.

### Deployment evidence and reproducibility

What evidence would justify a pilot or continued use? We welcome evaluations against current practice, benchmarks, reusable artifacts, and reports of methods that did not work as expected.

## Readiness in healthcare and other domains

We will compare how teams evaluate systems before deployment, from a hospital checking whether a tool flags missing information to a public agency or company checking how an agent handles an incomplete record. In each setting, we will ask what can be tested in advance, what needs to be monitored, and who is responsible when the system is unsure.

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

**Lab 2: Testing failures and recovery.** Groups will examine outdated information, conflicting instructions, missing approvals, and tool failures. They will specify how the agent should respond and which decisions require human review. Participants will compare the findings across two fictional settings: service operations and clinical referrals. In both cases, they will test how a system handles incomplete information and when it asks a person to review the next step.

**Panel discussion.** Researchers and practitioners will review example cases and discuss whether the available results support a pilot and what further testing is needed.

Paper worksheets and simple local examples will be available. Coding is optional, and participation will not require paid APIs or specialized hardware. Exercises will use fictional, public, or approved material.

## Symposium format and expected outcomes

The program pairs clinical evaluation and formal assurance with hands-on agent testing. It brings together invited and contributed talks, two practical labs, posters, an artifact session, and a panel. In the artifact session, short demonstrations will be followed by discussion. Where possible, contributors should bring documentation and an executable example. Demonstrations are not a separate publication track.

The meeting aims to produce a shared research agenda, candidate benchmarks and evaluation questions, evidence-based guidance for AI policy, new cross-disciplinary collaborations, and a curated set of reproducible artifacts. With contributor consent, a public follow-up summary will identify open problems, promising methods, and opportunities for shared infrastructure.

## Program

All times are local to Santa Clara (Pacific Daylight Time, UTC−7). This is a preliminary program; speaker participation and session assignments remain subject to confirmation.

### Monday, March 22: Reasoning, applications, and oversight

| Time | Session |
| --- | --- |
| 09:00–09:15 | Welcome and introduction to the symposium questions. |
| 09:15–09:35 | Prospective lightning talk: Suchi Saria (Johns Hopkins University) · clinical prediction and decision support. |
| 09:35–09:55 | Prospective lightning talk: Artur d’Avila Garcez (City St George’s, University of London) · neuro-symbolic learning and interpretable reasoning. |
| 09:55–10:15 | Prospective lightning talk: Clark Barrett (Stanford University) · formal verification of AI systems. |
| 10:15–10:30 | Joint discussion and questions. |
| 10:30–11:00 | Coffee break. |
| 11:00–12:30 | Contributed talks on reliable health AI and on memory, knowledge representation, and causal reasoning in other settings, followed by discussion. |
| 12:30–14:00 | Lunch. |
| 14:00–15:30 | Lab 1: designing an agent for supplier delays and approval decisions. |
| 15:30–16:00 | Coffee break. |
| 16:00–17:00 | Group reports and discussion of the proposed designs. |
| 18:00–19:00 | AAAI series reception. |

### Tuesday, March 23: Evaluation, artifacts, and deployment

| Time | Session |
| --- | --- |
| 09:00–09:40 | Invited talk and discussion: Nigel Glenday (Graphite Atlas). |
| 09:40–10:20 | Invited talk and discussion: Raj Krishnan (AI For Services). |
| 10:20–10:30 | Joint questions and discussion. |
| 10:30–11:00 | Coffee break. |
| 11:00–12:30 | Lab 2: testing outdated information, missing approvals, and tool failures. |
| 12:30–14:00 | Lunch. |
| 14:00–14:45 | Artifact demonstrations: tools, datasets, benchmarks, and verification methods for healthcare, industry, and public services. |
| 14:45–15:30 | Panel and audience discussion: when is an agent ready for a pilot? |
| 15:30–16:00 | Coffee break. |
| 16:00–17:00 | Poster session: accepted papers and poster abstracts, with discussion at each poster. |
| 18:00–19:00 | AAAI series plenary. |

### Wednesday, March 24: Verification and next steps

| Time | Session |
| --- | --- |
| 09:00–10:30 | Lab reports and discussion of which safety properties can be verified and which require more testing. |
| 10:30–11:00 | Coffee break. |
| 11:00–12:00 | Discussion of open research questions and possible joint studies. |
| 12:00–12:30 | Closing discussion and next steps. |

The 90-minute contributed-paper session will include short talks and questions. Accepted papers not selected for an oral talk, together with accepted poster abstracts, will be presented in the Tuesday poster session. Authors will be available to discuss their work at their posters. Both labs are open to all participants; coding is optional.

## Participation

### Express interest now

Complete the **[interest form](https://forms.gle/RUvA879SEs7ypqVc9)** with your name, affiliation, and interests, or contact [Dr. Kaushik Roy](mailto:kroy2@ua.edu?subject=R%20to%20R%202027%20expression%20of%20interest). You can express interest without committing to attend.

In the form, please indicate whether we may include your name and affiliation in the proposal and whether you agree to a public listing.

### Proposed contribution formats after acceptance

We welcome clinicians, public-health researchers, computer scientists, and practitioners from industry, government, and other fields. Methods papers need not include a healthcare application. The [call for papers and participation](cfp.html) explains formats and review criteria.

| Contribution | Proposed length |
| --- | --- |
| Long research and position papers; industry and operational case studies | Up to 4 pages |
| Short research and position papers; demonstrations | Up to 2 pages |
| Poster abstracts; participation statements | Up to 1 page |

**Oral talks and posters.** A limited number of accepted papers will be selected for the 90-minute contributed-paper session. Other accepted papers and accepted poster abstracts will be presented in the **poster session on Tuesday, March 23, 16:00–17:00**. Authors will discuss their work with participants at their posters. The same review criteria apply to papers presented orally and as posters.

We welcome early work and negative results. Reviews will consider relevance, clarity, the strength of the evidence for the type of contribution, and what it adds to the discussion. Reviewers with a conflict of interest will not assess a submission.

Submissions will open if AAAI accepts the symposium. Final deadlines, formatting, submission instructions, and publication arrangements will be announced after coordination with AAAI.

### Attendance and accessibility

Presentations, including posters, will be in person, and all participants, including organizers, must register with AAAI. Registration, travel, accommodation, and visa information will follow AAAI’s processes. [Official guidance](https://aaai.org/conference/spring-symposia/aaai-2027-spring-symposium-series-call-for-proposal/)

We will provide readable materials, allow time for questions, and offer written ways to contribute during sessions. Accessibility and any livestream requests will be discussed with AAAI and the venue. AAAI’s event Code of Conduct applies. [Series information](https://aaai.org/conference/spring-symposia/aaai-2027-spring-symposium-series/)

## Speakers

The Monday lightning-talk lineup is not yet confirmed. The three proposed speakers and their suggested topics are listed in the [preliminary program](#program). The invited industry speakers below are listed in the preliminary program; times and talk titles are subject to confirmation.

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

Talk titles will be announced.

## Organizers

### Organizing Committee

The organizing committee brings together the two proposal teams. For symposium questions, contact [Dr. Kaushik Roy](mailto:kroy2@ua.edu).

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

<div class="person-card">
<div class="portrait-placeholder" aria-hidden="true">AN</div>
<h3>Apurva Narayan</h3>
<p><strong>Health and trustworthy AI</strong><br />Western University.</p>
</div>

<div class="person-card">
<div class="portrait-placeholder" aria-hidden="true">RSN</div>
<h3>Runjhun Saran Narayan</h3>
<p><strong>Program coordination · Participant and artifact logistics</strong><br />University of Waterloo.</p>
</div>

<div class="person-card">
<div class="portrait-placeholder" aria-hidden="true">HQ</div>
<h3>Hong Qin</h3>
<p><strong>Technical program coordination · Verification-focused sessions</strong><br />Old Dominion University.</p>
</div>

<div class="person-card">
<div class="portrait-placeholder" aria-hidden="true">UR</div>
<h3>Umair Rehman</h3>
<p><strong>Outreach · Industry engagement and demonstrations</strong><br />Western University.</p>
</div>

<div class="person-card">
<div class="portrait-placeholder" aria-hidden="true">IS</div>
<h3>Ilia Sucholutsky</h3>
<p><strong>Human–AI alignment · Program committee and invited-speaker outreach</strong><br />Purdue University.</p>
</div>

<div class="person-card">
<div class="portrait-placeholder" aria-hidden="true">DL</div>
<h3>Dhanashree Lele</h3>
<p><strong>Applied machine learning and deployment · Practitioner engagement</strong><br />University of Illinois System.</p>
</div>

<div class="person-card">
<div class="portrait-placeholder" aria-hidden="true">BS</div>
<h3>Biplav Srivastava</h3>
<p><strong>Neuro-symbolic and trusted AI · Theory-to-practice, use cases, policy evidence, and benchmarks</strong><br />University of South Carolina.</p>
</div>

<div class="person-card">
<div class="portrait-placeholder" aria-hidden="true">AM</div>
<h3>Abhinav Mathur</h3>
<p><strong>Responsible AI and platform integrity · Industry deployment</strong><br />Google.</p>
</div>

<div class="person-card">
<div class="portrait-placeholder" aria-hidden="true">PS</div>
<h3>Pragya Sharma</h3>
<p><strong>Risk analytics and statistical modeling · High-stakes evidence and evaluation</strong><br />Nationwide.</p>
</div>

<div class="person-card">
<div class="portrait-placeholder" aria-hidden="true">BK</div>
<h3>Björn Krüger</h3>
<p><strong>Digital health and telemedicine · Clinical deployment and wearable sensing</strong><br />University of Bonn.</p>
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
| Symposium acceptance | Not confirmed on this site. |
| AAAI series registration opens | December 29, 2026. |
| R to R paper/case submission deadline | Not announced; contingent on symposium acceptance. |
| Invited industry talks | Nigel Glenday and Raj Krishnan, provisionally Tuesday, March 23. |
| Opening lightning talks | Monday, March 22; speakers to be announced. |
| Proposed symposium | March 22–24, 2027 at Santa Clara University. |

## References

**R1.** John E. Laird, Christian Lebiere, and Paul S. Rosenbloom. 2017. A Standard Model of the Mind: Toward a Common Computational Framework across Artificial Intelligence, Cognitive Science, Neuroscience, and Robotics. *AI Magazine*, 38(4), 13–26. [doi:10.1609/aimag.v38i4.2744](https://doi.org/10.1609/aimag.v38i4.2744).

**R2.** Artur d’Avila Garcez and Luis C. Lamb. 2023. Neurosymbolic AI: the 3rd wave. *Artificial Intelligence Review*. [doi:10.1007/s10462-023-10448-w](https://doi.org/10.1007/s10462-023-10448-w).

**R3.** Bernhard Schölkopf, Francesco Locatello, Stefan Bauer, Nan Rosemary Ke, Nal Kalchbrenner, Anirudh Goyal, and Yoshua Bengio. 2021. Toward Causal Representation Learning. *Proceedings of the IEEE*. [doi:10.1109/JPROC.2021.3058954](https://doi.org/10.1109/JPROC.2021.3058954).

**R4.** Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and Yuan Cao. 2023. ReAct: Synergizing Reasoning and Acting in Language Models. *ICLR*. [NSF public-access record](https://par.nsf.gov/biblio/10451467-react-synergizing-reasoning-acting-language-models).

**R5.** Sayash Kapoor, Benedikt Stroebl, Zachary S. Siegel, Nitya Nadgir, and Arvind Narayanan. 2024. AI Agents That Matter. *arXiv:2407.01502*. [Preprint](https://arxiv.org/abs/2407.01502).

**R6.** Edoardo Debenedetti, Jie Zhang, Mislav Balunovic, Luca Beurer-Kellner, Marc Fischer, and Florian Tramèr. 2024. AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents. *NeurIPS Datasets and Benchmarks*. [Proceedings](https://proceedings.nips.cc/paper_files/paper/2024/hash/97091a5177d8dc64b1da8bf3e1f6fb54-Abstract-Datasets_and_Benchmarks_Track.html).

**R7.** National Institute of Standards and Technology. 2023. Artificial Intelligence Risk Management Framework (AI RMF 1.0). *NIST AI 100-1*. [Publication](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10).
