"""Week 0: Setup check.
import sys
from datetime import date
Complete main(print("Name: Yao Bini")
    print(f"Python version: {sys.version}")
    print(f"Today's date: {date.today().isoformat()}")) so it prints your name, your Python version, and today's date.

SETUP CHECKLIST (do all of these this week):
  1. Install Python 3.12+ and confirm it:  python --version
  2. Install VS Code plus the Python, Pylance, Python Debugger, Jupyter
     and Ruff extensions.
  3. Create and activate a virtual environment:  python -m venv .venv
  4. Create a requirements.txt file and install NumPy:  pip install numpy
  5. Finish this file (hello.py) and run it:  python hello.py
  6. Create setup_check.ipynb: a notebook that imports numpy and
     displays a small array.
  7. Debugging drill: write a tiny buggy function, set a breakpoint,
     and step through it with the VS Code debugger until you find the bug.
"""

import sys
from datetime import date


def main():
    """Print your name, the Python version, and today's date."""
    print("Name: Yao Bini")
    print(f"Python version: {sys.version}")
    print(f"Today's date: {date.today().isoformat()}")


if __name__ == "__main__":
    main()