# R2R 2027 website

GitHub Pages publishes the root of main at https://kauroy1994.github.io/AAAI-R2R-2027/.
The user Pages repository kauroy1994.github.io handles the previous symposium address. When replacing the call PDF, update the copy there as well so earlier direct downloads stay current.

## Updating the event

- Edit the homepage in README.md. Preserve its section markers. The homepage starts at the overview marker. The call at cfp.html includes the same research topics, format table, attendance details and organizer list.
- When AAAI supplies the R2R submission URL, set easychair_url in _config.yml to the quoted HTTPS URL. Check the conference and track before publishing. An empty setting shows the pending message.
- For a deadline change, update the README, call, shared layout and tests. Check AAAI’s listing against the R2R deadline.
- Keep the title in _config.yml and _layouts/default.html consistent. The CSS and banner live under assets.
- Check names, roles and program times with the leads before announcing changes. Use Santa Clara local time for the program.

## Validation and privacy

Run `python -m pip install -r requirements.txt`, `python scripts/build_proposal.py` and `python scripts/validate.py` to reproduce the package checks. Preview both pages with Jekyll, then check the Pages deployment, section links, tables, downloads, registration and mobile layouts.

The original proposal in proposal/ is historical. Its scope, team and schedule predate the merger. Keep the full submission, participant records, protected portal information and organizer correspondence off the website and out of Git. The proposal, resources and private directories are excluded from Pages.
