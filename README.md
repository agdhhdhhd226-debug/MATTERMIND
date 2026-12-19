# MATTERMIND — Discover What Matter Can Become

A Flask website prototype with a live material-search interface connected to the Materials Project database.

## What it does
- Search selected known material names (e.g. Graphene, Silicon, Titanium dioxide) or enter a chemical formula (e.g. SiO2, LiFePO4).
- Retrieves available Materials Project summary records.
- Displays formula, database ID, band gap, density, energy above hull, stability flag, crystal system, space group, and unit-cell volume when available.

## Important limits
This is a materials database search and scientific-data viewer, not an AI system that invents or experimentally discovers new substances. It can only return records that exist in Materials Project. The database may contain computed values and some properties may be missing. A database stability field is not a safety certification.

## Activate live search
1. Create an account at https://materialsproject.org/ and generate an API key in your profile.
2. Add that key to the host's environment variables under the exact name `MP_API_KEY`. Never paste the key into public source code or send it in chat.
3. Deploy this Flask project using the included `render.yaml`, or configure a Python web service with:
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn app:app`

## Google Drive
Google Drive can store this ZIP, but it does not execute a Flask/Python backend as a live public website. Use a Python web host such as Render or PythonAnywhere to publish the site and get a URL. The free Render web service may sleep after inactivity.

## Run locally
`pip install -r requirements.txt`
`python app.py`
Then open `http://127.0.0.1:5000`.
