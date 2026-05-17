import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

from gui.window import VakParserApp

if __name__ == "__main__":
    app = VakParserApp()
    app.mainloop()
