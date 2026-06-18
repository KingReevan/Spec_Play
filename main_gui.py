"""GUI entry point for Math Game."""

import tkinter as tk
from gui.app import MathGameApp


if __name__ == "__main__":
    root = tk.Tk()
    app = MathGameApp(root)
    root.mainloop()
