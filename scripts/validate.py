#!/usr/bin/env python3
"""Validate the merged public site and the separate archived proposal package."""
from pathlib import Path
from urllib.parse import urlsplit
from html.parser import HTMLParser
import re
from pypdf import PdfReader

root = Path(__file__).resolve().parents[1]
readme = (root / 'README.md').read_text(encoding='utf-8')
proposal = (root / 'proposal/proposal.md').read_text(encoding='utf-8')
cfp = (root / 'cfp.html').read_text(encoding='utf-8')
layout = (root / '_layouts/default.html').read_text(encoding='utf-8')
pdf = PdfReader(root / 'proposal/proposal.pdf')
pdf_text = '\n'.join(page.extract_text() or '' for page in pdf.pages)

# The public pages merge two sources. The proposal directory remains the
# separate, pre-existing R to R submission package and is intentionally excluded
# from GitHub Pages, so its older program is checked as an artifact, not compared
# for equality with the refreshed website.
assert len(pdf.pages) == 5, 'Archived proposal must remain five pages.'
assert proposal.count('<!-- PAGEBREAK -->') == 4
assert all((page.extract_text() or '').strip() for page in pdf.pages)

proposal_title = 'Neuro Symbolic and Verifiable AI for Safe Intelligent Systems'
assert proposal_title in readme and proposal_title in cfp
assert proposal_title in (root / '_config.yml').read_text(encoding='utf-8')
for content in [readme, cfp, layout, (root / 'assets/favicon.svg').read_text(encoding='utf-8'), (root / 'assets/banner.svg').read_text(encoding='utf-8'), (root / '_config.yml').read_text(encoding='utf-8')]:
    assert 'R2R' in content, 'The R2R name must remain visible.'
    assert 'R to R' not in content and 'R TO R' not in content, 'Use R2R on the public site.'

existing_organizers = [
    'Kaushik Roy', 'Shahram Rahimi', 'Subash Neupane',
    'Noorbakhsh Amiri Golilarz', 'Himanshu Tripathi', 'Ashraf Abdul-Muumin',
]
proposal_organizers = [
    'Apurva Narayan', 'Runjhun Saran Narayan', 'Hong Qin', 'Umair Rehman',
    'Ilia Sucholutsky', 'Dhanashree Lele', 'Biplav Srivastava',
    'Abhinav Mathur', 'Pragya Sharma', 'Björn Krüger',
]
steering = ['Alessandro Oltramari', 'Amit Sheth']
organizer_section = readme.split('## Organizers\n', 1)[1].split('## Dates and status\n', 1)[0]
web_committee = organizer_section.split('### Steering Organizers\n', 1)[0]
web_steering = organizer_section.split('### Steering Organizers\n', 1)[1]
for name in existing_organizers + proposal_organizers:
    assert name in web_committee, f'Organizer missing from combined website roster: {name}'
for name in proposal_organizers:
    assert name in cfp, f'Proposal organizer missing from call page: {name}'
for name in steering:
    assert name in web_steering and name in cfp, f'Steering organizer missing: {name}'
    assert name not in web_committee, f'Steering organizer appears in the operating committee: {name}'
assert len(re.findall(r'class="person-card(?: [^"]*)?"', web_committee)) == 16
assert web_steering.count('class="person-card steering-card"') == 2

speakers_section = readme.split('## Speakers\n', 1)[1].split('## Organizers\n', 1)[0]
for name in ['Nigel Glenday', 'Raj Krishnan']:
    assert name in speakers_section and name in cfp, f'Invited speaker missing: {name}'
assert 'Monday lightning-talk lineup is not yet confirmed' in speakers_section
assert 'lightning-talk lineup is not yet confirmed' in cfp
# Check Monday's topic block, not a final speaker roster.
web_program = readme.split('## Program\n', 1)[1].split('## Participation\n', 1)[0].strip()
monday = web_program.split('### Monday', 1)[1].split('### Tuesday', 1)[0]
tuesday = web_program.split('### Tuesday', 1)[1].split('### Wednesday', 1)[0]
for slot, name in [
    ('09:15–09:35', 'Suchi Saria'),
    ('09:35–09:55', 'Artur d’Avila Garcez'),
    ('09:55–10:15', 'Clark Barrett'),
]:
    assert f'{slot} | Prospective lightning talk: {name}' in monday
    assert f'{slot}:</strong> Prospective lightning talk: {name}' in cfp
assert '10:15–10:30 | Joint discussion and questions.' in monday
assert '10:15–10:30:</strong> Joint discussion and questions.' in cfp
assert 'Nigel Glenday' not in monday and 'Raj Krishnan' not in monday
assert re.search(r'09:00–09:40 \| .*Nigel Glenday', tuesday)
assert re.search(r'09:40–10:20 \| .*Raj Krishnan', tuesday)
assert '14:00–14:45 | Artifact demonstrations:' in tuesday
assert '14:45–15:30 | Panel and audience discussion:' in tuesday
assert '14:00–15:30 | Lab 1:' in monday
assert '11:00–12:30 | Lab 2:' in tuesday
assert '16:00–17:00 | Poster session:' in tuesday

# Check that the timetable is chronologically valid and remains within the AAAI
# two-and-a-half-day schedule.
day_minutes = []
for day in web_program.split('### ')[1:]:
    minutes, previous_end = 0, 0
    for start, end, session in re.findall(r'^\| (\d{2}:\d{2})[–-](\d{2}:\d{2}) \| (.+) \|$', day, re.M):
        start_min = int(start[:2]) * 60 + int(start[3:])
        end_min = int(end[:2]) * 60 + int(end[3:])
        assert start_min >= previous_end and end_min > start_min, 'Overlapping or invalid sessions.'
        previous_end = end_min
        if not any(word in session.lower() for word in ['coffee break', 'lunch', 'aaai series']):
            minutes += end_min - start_min
    day_minutes.append(minutes)
assert day_minutes == [330, 330, 180], f'Incomplete timetable: {day_minutes}'

# The existing R to R content, links, images, and participation details remain.
for title in [
    'Overview', 'Research agenda', 'Readiness in healthcare and other domains', 'Symposium format and expected outcomes',
    'Program', 'Participation', 'Speakers', 'Organizers', 'Dates and status', 'References',
]:
    assert f'## {title}' in readme, f'Missing website section: {title}'
for phrase in [
    'Lab 1: Designing an agent',
    'Lab 2: Testing failures and recovery', 'supplier-delay and approval process',
    'Tuesday, March 23, 16:00–17:00', 'Up to 4 pages', 'Up to 2 pages',
    'Up to 1 page', 'AAAI’s event Code of Conduct applies',
]:
    assert phrase in readme, f'Existing site information missing: {phrase}'
assert '  - proposal\n' in (root / '_config.yml').read_text(encoding='utf-8')
assert not re.search(r'\]\(proposal/', readme), 'Proposal files must not be linked from the public site.'

for target in re.findall(r'\]\(([^)]+)\)', readme):
    if not target.startswith(('http:', 'https:', 'mailto:', '#')):
        assert (root / urlsplit(target).path).is_file(), f'Broken README link: {target}'
for target in re.findall(r'<img[^>]+src="([^"]+)"', readme):
    assert (root / target).is_file(), f'Broken portrait or image: {target}'

class CallParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.targets = set(), []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        if 'href' in attrs:
            self.targets.append(attrs['href'])

call = CallParser()
call.feed(cfp)
for target in call.targets:
    if target.startswith('#'):
        assert target[1:] in call.ids, f'Broken call-page anchor: {target}'
    elif not target.startswith(('https:', 'http:', 'mailto:')):
        assert (root / urlsplit(target).path).exists(), f'Broken call-page link: {target}'
assert 'id="outcomes"' in cfp
assert 'R2R' in cfp and 'R to R' not in cfp

# The separate archived package is unchanged and still contains its original
# organizer/speaker roster and five-page structure.
for name in existing_organizers + steering + ['Nigel Glenday', 'Raj Krishnan']:
    assert name in proposal and name in pdf_text, f'Archived proposal artifact lost existing name: {name}'

agenda = readme.split('## Research agenda\n', 1)[1].split('## Readiness in healthcare and other domains', 1)[0]
themes = re.findall(r'^### (.+)$', agenda, re.M)
assert len(themes) == 5 and all(f'<h3>{theme}</h3>' in cfp for theme in themes)
assert 'Methods papers need not include a healthcare application.' in readme
assert 'Methods papers need not include a healthcare application.' in cfp

print('PASS: merged site title, R2R branding, five shared research areas, and proposal scope.')
print('PASS: 16 organizing committee members, plus two steering organizers appear in the combined site roster.')
print('PASS: the Monday lightning-talk lineup remains provisional and spans the stated themes.')
print('PASS: Nigel and Raj are both scheduled on Tuesday; labs, artifacts, posters, and timetable remain valid.')
print('PASS: existing site sections, participation details, links, images, and call-page anchors are present.')
print('PASS: the separate five-page proposal artifact remains intact and internally available.')
