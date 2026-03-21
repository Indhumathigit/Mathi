import tkinter as tk
from ui.tkinter_interface import BlindAssistantUI

def main():
    root = tk.Tk()
    app = BlindAssistantUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()