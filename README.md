# Markitdown-GUI

A simple desktop-friendly web interface for [Microsoft MarkItDown](https://github.com/microsoft/markitdown). Convert documents to Markdown through your browser — no command line required.

## Features

- Drag-and-drop or browse to upload a file
- One-click conversion and automatic `.md` download
- Runs locally on `http://127.0.0.1:8000` (your files never leave your machine)
- Server stops automatically when you close the browser tab

## Supported file types

| Format | Extension |
|--------|-----------|
| PDF    | `.pdf`    |
| Word   | `.docx`   |
| PowerPoint | `.pptx` |
| Excel  | `.xlsx`   |
| HTML   | `.html`   |
| CSV    | `.csv`    |

---

## Option 1: Download and run (no install)

Best if you just want to use the app without Python or source code.

1. Download **`markidown-gui.exe`** (single file — no other folders needed).
2. Double-click **`markitdown-gui.exe`**.
3. Your browser opens automatically at `http://127.0.0.1:8000`.
4. Drop a file or click to browse, then click **Convert**.
5. The converted Markdown file downloads to your usual downloads folder.
6. Close the browser tab when finished — the app shuts down in the background.

> **Note:** The first launch may take a few extra seconds while the app unpacks in the background. This is normal for a single-file executable.

### Troubleshooting (executable)

| Problem | What to try |
|---------|-------------|
| Nothing happens on launch | Check Task Manager for a stuck `markitdown-gui.exe`, end it, and try again |
| Browser does not open | Manually visit `http://127.0.0.1:8000` |
| App keeps running after closing browser | Force-quit `markitdown-gui.exe` from Task Manager |
| Antivirus blocks the app | Allow `markitdown-gui.exe` — it is a self-contained Python bundle |

---

## Option 2: Run from source

Best if you want to modify the code or avoid the packaged executable.

### Prerequisites

- **Python 3.10+** (3.14 tested)
- **Windows** (primary target; source may run on other OS with minor path adjustments)

### Setup

```powershell
# Clone or download the repository, then:
cd markitdown-GUI

# Create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

### Run

```powershell
python run.py
```

The browser opens at `http://127.0.0.1:8000`. Use the UI the same way as the executable. Closing the browser tab stops the server.

---

## Building the executable yourself

If you have the source and want to create your own `run.exe`:

```powershell
cd markitdown-GUI
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

pyinstaller run.spec --noconfirm
```

Output location:

```
dist/run.exe
```

Distribute that single file to users.

---

## Project structure

```
markitdown-GUI/
├── app/
│   ├── main.py           # FastAPI app, templates, static files
│   ├── converter.py      # MarkItDown wrapper
│   ├── routes/
│   │   └── convert.py    # Upload & convert endpoint
│   ├── static/           # CSS and JavaScript
│   └── templates/
│       └── index.html      # Web UI
├── run.py                # Entry point (starts server + opens browser)
├── run.spec              # PyInstaller build configuration
├── requirements.txt
└── README.md
```

---

## How it works

1. `markitdown-gui.exe` (or `python run.py`) starts a local FastAPI server via Uvicorn on port **8000**.
2. A background thread waits for the server, then opens your default browser.
3. You upload a file; the server converts it with MarkItDown and returns a Markdown download.
4. When the browser tab closes, the page notifies the server, which shuts down cleanly.

---

## Dependencies

| Package | Purpose |
|---------|---------|
| [FastAPI](https://fastapi.tiangolo.com/) | Web framework |
| [Uvicorn](https://www.uvicorn.org/) | ASGI server |
| [python-multipart](https://github.com/Kludex/python-multipart) | File uploads |
| [markitdown](https://github.com/microsoft/markitdown) | Document conversion |

The `[all]` extra for MarkItDown pulls in converters for PDF, Office formats, and more.

---

## License

This project wraps [Microsoft MarkItDown](https://github.com/microsoft/markitdown). Refer to the MarkItDown repository for its license terms.
