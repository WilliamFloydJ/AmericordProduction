"""
Main Application Window
"""

import tkinter as tk
from tkinter import ttk, messagebox
from src.ui.sap_import_dialog import SAPImportDialog
from src.ui.data_table import DataTable
from src.ui.calendar_widget import CalendarWidget
from src.utils.mock_database import MockDatabase
from PIL import Image, ImageTk
import os


class MainWindow:
    """Main application window class"""

    def __init__(self, root):
        """
        Initialize the main window
        
        Args:
            root: The tkinter root window
        """
        self.root = root
        self.root.title("Americord Production")
        self.root.geometry("1200x700")
        
        self.data_table = None
        self.calendar = None
        self.setup_ui()

    def setup_ui(self):
        """Setup the user interface"""
        # Set modern theme with Americord branding
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors for Americord brand (dark professional with orange accents)
        style.configure("TFrame", background="#ffffff")
        style.configure("TLabel", background="#ffffff", foreground="#333333")
        style.configure("TButton", background="#FF6600", foreground="white")
        style.map("TButton", background=[("active", "#E55A00")])

        # Configure grid weights for responsive design
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        self.root.config(bg="#ffffff")

        # Create main frame
        main_frame = tk.Frame(self.root, bg="#ffffff")
        main_frame.grid(row=0, column=0, sticky="nsew")
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)

        # Create header frame with icon and title
        header_frame = tk.Frame(main_frame, bg="#0f1419", pady=15)
        header_frame.grid(row=0, column=0, columnspan=2, sticky="ew")
        
        # Try to load and display header icon (use header_icon.png/ico)
        header_icon_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "assets", "header_icon.png")
        
        # Fallback to header_icon.ico if .png doesn't exist
        if not os.path.exists(header_icon_path):
            header_icon_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "assets", "header_icon.ico")
        
        # Final fallback to icon.ico
        if not os.path.exists(header_icon_path):
            header_icon_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "assets", "icon.ico")
        
        try:
            if os.path.exists(header_icon_path):
                # Load icon and resize for header while maintaining aspect ratio
                icon_img = Image.open(header_icon_path)
                
                # Set target height and calculate width to maintain aspect ratio
                target_height = 40
                aspect_ratio = icon_img.width / icon_img.height
                target_width = int(target_height * aspect_ratio)
                
                icon_img = icon_img.resize((target_width, target_height), Image.Resampling.LANCZOS)
                self.header_icon = ImageTk.PhotoImage(icon_img)
                
                icon_label = tk.Label(header_frame, image=self.header_icon, bg="#0f1419")
                icon_label.pack(side="left", padx=(20, 10))
        except:
            pass  # If icon can't be loaded, just skip it
        
        # Title label
        title_label = tk.Label(header_frame, text="Americord Production", 
                              font=("Arial", 24, "bold"), bg="#0f1419", fg="white")
        title_label.pack(side="left")

        # Left sidebar with calendar (sophisticated light background)
        left_frame = tk.Frame(main_frame, bg="#f5f7fa", relief="ridge", borderwidth=0)
        left_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)
        left_frame.columnconfigure(0, weight=1)
        left_frame.rowconfigure(1, weight=1)

        # Calendar widget
        self.calendar = CalendarWidget(left_frame, callback=self.on_dates_selected)

        # Right panel with data table
        right_frame = tk.Frame(main_frame, bg="#ffffff")
        right_frame.grid(row=1, column=1, sticky="nsew", padx=10, pady=10)
        right_frame.columnconfigure(0, weight=1)
        right_frame.rowconfigure(0, weight=1)

        # Data table
        week_data = MockDatabase.get_this_week_data()
        self.data_table = DataTable(right_frame, week_data)

        # Button frame with modern styling
        button_frame = tk.Frame(main_frame, bg="#ffffff")
        button_frame.grid(row=2, column=0, columnspan=2, sticky="ew", padx=10, pady=10)

        # Buttons with sophisticated styling
        btn_style = {
            "font": ("Arial", 11, "bold"),
            "bg": "#0B8FA3",
            "fg": "white",
            "relief": "flat",
            "cursor": "hand2",
            "padx": 16,
            "pady": 10
        }

        btn_this_week = tk.Button(button_frame, text="This Week", command=self.load_this_week, **btn_style)
        btn_this_week.pack(side=tk.LEFT, padx=5)

        btn_all_data = tk.Button(button_frame, text="All Data", command=self.load_all_data, **btn_style)
        btn_all_data.pack(side=tk.LEFT, padx=5)

        btn_sap = tk.Button(button_frame, text="SAP Import", command=self.on_sap_import, **btn_style)
        btn_sap.pack(side=tk.LEFT, padx=5)

        btn_exit = tk.Button(button_frame, text="Exit", command=self.root.quit, 
                            font=("Arial", 11, "bold"), bg="#C41E3A", fg="white", 
                            relief="flat", cursor="hand2", padx=16, pady=10)
        btn_exit.pack(side=tk.RIGHT, padx=5)


    def on_dates_selected(self, start_date, end_date):
        """
        Handle calendar date range selection
        
        Args:
            start_date: Start date of range
            end_date: End date of range
        """
        # Filter data for selected date range
        all_data = MockDatabase.get_sample_data()
        filtered_data = [
            record for record in all_data 
            if start_date.strftime("%Y-%m-%d") <= record["DueDate"] <= end_date.strftime("%Y-%m-%d")
        ]
        
        if self.data_table:
            self.data_table.refresh(filtered_data)

    def load_this_week(self):
        """Load this week's data"""
        data = MockDatabase.get_this_week_data()
        if self.data_table:
            self.data_table.refresh(data)

    def load_all_data(self):
        """Load all data"""
        data = MockDatabase.get_sample_data()
        if self.data_table:
            self.data_table.refresh(data)

    def on_sap_import(self):
        """Handle SAP import button click"""
        dialog = SAPImportDialog(self.root)
        dialog.show()