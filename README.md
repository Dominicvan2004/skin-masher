
# Skin Masher

A desktop app for browsing and customizing **osu!** skins. Skin Masher scans skin folders, previews their image elements, and lets you add an element to another skin.

## Features

- Scan skin folders and save discovered elements in a local SQLite database
- Preview image elements in the app
- Copy an element into a selected skin
- Select folders through the built-in file browser

## Built With

Python, PyQt5, SQLModel, and SQLite.

## Run Locally

Requires Python 3. Install dependencies from the project root, then launch the app from `src`:

```bash
pip install -r requirements.txt
cd src
python main.py
```

In the app, choose the directory containing your skin folders, update the skin data, and load the elements to browse them.
