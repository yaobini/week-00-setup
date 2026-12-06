# Week 0: VS Code Setup (Self-Paced)

Welcome! This week is all about getting your computer ready, so class time later goes to Python — not installation problems. Work through it at your own pace before the first live session.

## Your tasks

### 1. Install and check your tools
- Install **Python 3.12 or newer** (from python.org; on Windows, tick "Add python.exe to PATH").
- Install **VS Code** and these extensions: Python (Microsoft), Pylance, Python Debugger, Jupyter, Ruff.
- Open a terminal in VS Code and check: `python --version` (on Windows you can also try `py --version`).

### 2. Set up your course folder
In this repo copy, create:
- A virtual environment: `python -m venv .venv`, then activate it
  - Windows: `.venv\Scripts\activate`
  - macOS/Linux: `source .venv/bin/activate`
- A `requirements.txt` file (you will add libraries to it as the course goes on). For now, install NumPy into your venv: `pip install numpy`

### 3. Complete `hello.py`
Open `hello.py` and finish the `main()` function so it prints:
- Your name
- Your Python version (use `sys.version`)
- Today's date

Run it with: `python hello.py`

### 4. Create the setup-check notebook
Create a notebook called `setup_check.ipynb` (in VS Code: New File → Jupyter Notebook) that:
- Imports NumPy
- Creates and displays a small array (for example, the numbers 1 to 5)

Make sure the notebook uses the Python interpreter from your `.venv`.

### 5. Debugging drill
Write a tiny function with a deliberate bug (about 10 lines — for example, a function that should add up a list of numbers but starts its total at 1 instead of 0). Set a breakpoint, run it with the debugger (Run and Debug panel), and step through it line by line until you can see exactly where the wrong value appears. Then fix it.

## Run the self-check tests

From this folder, in your VS Code terminal:

```
python -m pytest
```

The tests only check `hello.py` (that it runs and prints your Python version and a date). The notebook and debugging drill are checked by eye — yours!

## Week 0 deliverable

A course folder with `.venv`, `requirements.txt`, a working `hello.py`, and `setup_check.ipynb` — all running.

## Submitting

When everything works, **push your work to your own copy of this repository** (the one you created with "Use this template"), then paste your repo link as your submission in Google Classroom.
