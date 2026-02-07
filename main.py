"""
Main entry point for the Python Desktop GUI Application
"""

import tkinter as tk
from tkinter import ttk
from src.ui.main_window import MainWindow
import os
import sys


def set_taskbar_icon(root):
    """Set the taskbar icon on Windows"""
    # Use app_icon.ico for taskbar/window icon
    icon_path = os.path.join(os.path.dirname(__file__), "assets", "app_icon.ico")
    
    # Fallback to icon.ico if app_icon.ico doesn't exist
    if not os.path.exists(icon_path):
        icon_path = os.path.join(os.path.dirname(__file__), "assets", "icon.ico")
    
    if not os.path.exists(icon_path):
        return
    
    try:
        # Set icon for window
        root.iconbitmap(default=icon_path)
        
        # On Windows, set the app ID for taskbar icon
        if sys.platform == "win32":
            import ctypes
            try:
                ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("Americord.Production")
            except:
                pass
    except:
        pass


def main():
    """Initialize and run the application"""
    root = tk.Tk()
    set_taskbar_icon(root)
    
    app = MainWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
