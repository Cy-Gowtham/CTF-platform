# RiftCTF | Local practice edition
Open the folder containing manage.py in VS Code. In Windows PowerShell with Python 3.12 installed, run these commands once.

    python -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt

Start the app with the command below. Use the same command on future visits.

    .\.venv\Scripts\python.exe start.py

Open http://127.0.0.1:8000/ if your browser does not open. Leave the terminal running. Ctrl+C stops the server. Scores and accounts persist in db.sqlite3. The starter challenge loads when the challenge table is empty.

## Player test
Sign up, download the challenge and try a flag. The server checks capitalization and ignores outer spaces. A wrong guess adds an attempt. Reveal hints in order for 10, 20 and 30 points. Solving once locks in the remaining score. Refresh the scoreboard for new results.

## Organizer controls
After first startup, open a second terminal in the same folder.

    .\.venv\Scripts\python.exe manage.py createsuperuser

Visit http://127.0.0.1:8000/admin/ with that account. Under Challenges, edit Operation Black Cipher to replace its archive with your own ZIP and confirm the matching flag. This edition uses a fresh export of the walkthrough challenge with a rewritten brief. Add more challenges with title, category, difficulty, brief, points, ZIP, answer and a hint list such as [[10,"Read the timestamps"]]. Use [] for none. Save to publish immediately on the local site. Use a new challenge for a new round to preserve old scores. Under Progress, review attempts, hints used and solves.

## Scope
This project ZIP is for the organizer only. Its server data includes the expected answer. Share only the participant download. Uploaded challenge archives are public to visitors of the app. Only upload files meant for players. Keep the project, local key and database private. This uses Django's local development server and SQLite. It has no public hosting or production hardening. The --insecure runserver option is used only to serve bundled admin styles locally with debug off.

## Tests
Run .\.venv\Scripts\python.exe manage.py test to check starter scoring, duplicate handling, guest access and the original ZIP inventory.
