#!/usr/bin/env python3
"""Validate the merged public site and the separate archived proposal package."""
from pathlib import Path
from urllib.parse import urlsplit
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

config = (root / '_config.yml').read_text(encoding='utf-8')
index = (root / 'index.md').read_text(encoding='utf-8')
title = 'Neuro Symbolic and Verifiable AI for Safe Intelligent Systems'
assert title in config and title in readme
assert layout.replace('<br>', ' ').count(title) == 2
for data in [readme, config, layout, cfp, *(x.read_text(encoding='utf-8') for x in (root/'assets').glob('*.svg'))]:
    assert 'R2R' in data and 'R to R' not in data
    for obsolete in ['proposed symposium', 'forms.gle', 'express interest', 'proposal/',
                     'call-for-proposal', 'lab 1', 'lab 2', 'participation statements',
                     'poster abstracts', 'organizer portal', 'complimentary registration']:
        assert obsolete not in data.lower(), obsolete
for directory in ['private', 'proposal', 'resources']:
    assert f'  - {directory}\n' in config
for template in [index, cfp]:
    assert 'include_relative README.md' in template and 'layout: default' in template
    for marker in re.findall(r"split: '(<!-- .*? -->)'", template):
        assert readme.count(marker) == 1, marker
assert "split: '<!-- speakers -->' | last" in cfp
assert readme.index('<!-- speakers -->') < readme.index('<!-- attendance -->')
assert readme.index('<!-- organizers -->') > readme.index('<!-- attendance -->')
assert "split: '<!-- topics -->'" in cfp and "split: '<!-- formats -->'" in cfp
assert readme.split('<!-- topics -->')[1].split('<!-- formats -->')[0].count('- **') == 5

leads = ['Kaushik Roy', 'Apurva Narayan']
ua = ['Shahram Rahimi', 'Subash Neupane', 'Noorbakhsh Amiri Golilarz',
      'Himanshu Tripathi', 'Ashraf Abdul-Muumin']
partners = ['Runjhun Saran Narayan', 'Hong Qin', 'Umair Rehman', 'Ilia Sucholutsky',
            'Dhanashree Lele', 'Biplav Srivastava', 'Abhinav Mathur', 'Pragya Sharma', 'Björn Krüger']
steering = ['Alessandro Oltramari', 'Amit Sheth']
industry = ['Nigel Glenday', 'Raj Krishnan']
chairs, committee, advisors = re.split(r'### (?:Organizing committee|Steering organizers)',
                                       readme.split('### Lead co-organizers')[1])
for section, names in [(chairs, leads), (committee, ua+partners), (advisors, steering)]:
    for name in names:
        assert section.count(name) == 1, name
assert chairs.count('mailto:') == 2
for name in [leads[0]] + ua + steering + industry:
    assert name in proposal and name in pdf_text, name
speakers = readme.split('id="speakers"')[1].split('<!-- attendance -->')[0]
assert 'under consideration' in speakers
academic = ['Suchi Saria', 'Artur d’Avila Garcez', 'Clark Barrett']
for name in academic + industry:
    assert name in speakers, name

# The homepage and call use the same people, portraits and profile links.
portraits = []
for section, roster in [(speakers, academic + industry), (chairs, leads),
                        (committee, ua + partners), (advisors, steering)]:
    cards = re.findall(r'<article>(.*?)</article>', section, re.S)
    assert len(cards) == len(roster), 'Missing person or duplicate profile'
    for person in roster:
        card, = [c for c in cards if person in c]
        path, = re.findall(r'<img src="(assets/organizers/[^"]+)"', card)
        assert (root / path).is_file(), f'Missing portrait for {person}'
        portraits.append(path)
assert len(portraits) == len(set(portraits)), 'Duplicate portrait in roster'

schedule = readme.split('id="program"')[1].split('id="speakers"')[0]
mon, tue, wed = re.split(r'<h3 id="(?:monday|tuesday|wednesday)">', schedule)[1:]
assert mon.count('Academic talk') == 3 and 'Oral presentations' in mon and 'Poster session' in mon
assert 'full and short papers' in mon and '17:30–18:30 | AAAI reception' in mon
for name in industry:
    assert name not in mon and name in tue and name in speakers
assert '09:00–09:40 | Invited talk and discussion · Nigel Glenday' in tue
assert '09:40–10:20 | Invited talk and discussion · Raj Krishnan' in tue
assert '17:30–18:30 | AAAI plenary' in tue
assert all(t in wed for t in ['Invited papers', 'Oral presentations', 'Posters', 'demonstrations'])

def minutes(value):
    return int(value[:2])*60 + int(value[-2:])

for i, day in enumerate([mon, tue, wed]):
    rows = re.findall(r'^\| (\d\d:\d\d)–(\d\d:\d\d) \| (.+) \|$', day, re.M)
    breaks = {('10:30','11:00'): 'Coffee break'}
    if i < 2:
        breaks.update({('12:30','14:00'): 'Lunch', ('15:30','16:00'): 'Coffee break'})
    end, duration = '09:00', 0
    for start, stop, label in rows:
        assert stop > start and start >= end, label
        if label.startswith('AAAI '):
            assert end == '17:00' and start == '17:30'
            continue
        assert start == end, (start, end)
        end = stop
        if (start, stop) in breaks:
            assert label == breaks.pop((start, stop))
            continue
        if i == 1 and start >= '11:00':
            assert 'tool demonstrations' in label
        if i == 2:
            assert 'Invited papers' in label
        duration += minutes(stop) - minutes(start)
    assert not breaks and duration == [330, 330, 180][i], (breaks, duration)
    assert end == ['17:00','17:00','12:30'][i]

for text in [readme, cfp, layout]:
    assert 'January 21, 2027' in text
for text in [layout, cfp]:
    assert 'February 12' in text and 'February 26' in text
for line in ['Full paper | 6–8 pages', 'Short paper | 4 pages', 'Tool demonstration | 2 pages',
             'appendix of up to **2 pages**', 'unlimited references', 'AAAI 2027 Author Kit',
             'in person', 'February 27', 'Include an abstract']:
    assert line in readme, line
assert 'site.easychair_url' in cfp and 'EasyChair' in cfp
url = re.search(r'^easychair_url:(.*)$', config, re.M)[1].strip(' "\'')
assert url == 'https://easychair.org/conferences/?conf=sss27' and f'[EasyChair]({url})' in readme
assert 'site.easychair_url' in layout
call = PdfReader(root / 'assets/R2R-Call-for-Participation-AAAI.pdf')
call_text = ' '.join(' '.join(page.extract_text() for page in call.pages).split())
call_links = {ref.get_object().get('/A', {}).get('/URI') for page in call.pages
              for ref in page.get('/Annots', [])}
assert url in call_links
for source in [readme, cfp, layout, config, *call_links]:
    assert 'submission_new?a=' not in (source or '')
for phrase in ['Submissions are open', 'Cite your own work', 'acceptance rate', 'no separate template']:
    assert phrase in readme.split('<!-- formats -->')[1].split('<!-- endformats -->')[0]
for source in [readme, cfp, layout, call_text]:
    assert 'January 29' not in source
for source in [readme.split('<!-- formats -->')[1].split('<!-- endformats -->')[0], call_text]:
    for phrase in ['January 21, 2027', 'single-anonymous', 'affiliations', 'arXiv', 'AAAI copyright notice']:
        assert phrase in source, phrase
ids = set(re.findall(r'id="([^"]+)"', layout + readme + cfp))
for target in re.findall(r'(?:href|src)="([^"]+)"|\]\(([^)]+)\)', readme+cfp+layout):
    link = ''.join(target)
    if link.startswith(('https:', 'mailto:', '{{')):
        continue
    part = urlsplit(link)
    assert (root / part.path).exists(), link
    assert not part.fragment or part.fragment in ids, link
print('PASS: accepted R2R site, both co-organizers, merged committee and invited speakers.')
print('PASS: research, industry and invited program covers 330, 330 and 180 minutes.')
print('PASS: shared call, deadlines, submission formats, links and private file exclusions.')
print('PASS: archived five-page proposal and original roster preserved.')
