"""
Data Table Component
Displays data in a spreadsheet-like format using Treeview
"""

import tkinter as tk
from tkinter import ttk
from typing import List, Dict, Any


class DataTable:
    """Spreadsheet-like data table component"""

    def __init__(self, parent, data=None):
        """
        Initialize the data table
        
        Args:
            parent: Parent frame
            data: List of dictionaries to display
        """
        self.parent = parent
        self.data = data or []
        self.tree = None
        self.setup_ui()

    def setup_ui(self):
        """Setup the table UI"""
        # Create frame for table with modern styling matching calendar
        table_frame = tk.Frame(self.parent, bg="#f5f7fa", relief="solid", borderwidth=0)
        table_frame.grid(row=0, column=0, sticky="nsew")
        self.parent.grid_rowconfigure(0, weight=1)
        self.parent.grid_columnconfigure(0, weight=1)

        # Title
        title = tk.Label(table_frame, text="Production Data", font=("Arial", 13, "bold"),
                        bg="#0B8FA3", fg="white", pady=12)
        title.grid(row=0, column=0, columnspan=2, sticky="ew")

        # Create treeview with sophisticated style matching calendar
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Treeview", font=("Arial", 10), rowheight=26, background="#ffffff", fieldbackground="#ffffff", foreground="#0f1419")
        style.configure("Treeview.Heading", font=("Arial", 10, "bold"), background="#0B8FA3", foreground="white")
        style.map("Treeview", background=[("selected", "#74B9D4")], foreground=[("selected", "white")])
        style.map("Treeview.Heading", background=[("active", "#087A8C")])
        
        if self.data:
            columns = list(self.data[0].keys())
        else:
            columns = []

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=15,
            style="Treeview"
        )

        # Define column headings and widths
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=90, anchor="w")

        # Add vertical scrollbar with matching style
        vsb = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=vsb.set)

        # Add horizontal scrollbar
        hsb = ttk.Scrollbar(table_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(xscrollcommand=hsb.set)

        # Grid layout for treeview and scrollbars
        self.tree.grid(row=1, column=0, sticky="nsew")
        vsb.grid(row=1, column=1, sticky="ns")
        hsb.grid(row=2, column=0, sticky="ew")

        table_frame.grid_rowconfigure(1, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)

        # Populate table with data
        self.populate(self.data)

    def populate(self, data: List[Dict[str, Any]]):
        """
        Populate table with data
        
        Args:
            data: List of dictionaries to display
        """
        if not self.tree:
            return

        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Update columns if data structure changed
        if data and self.tree.cget("columns") != ():
            columns = list(data[0].keys())
            self.tree.configure(columns=columns)
            
            for col in columns:
                self.tree.heading(col, text=col)
                self.tree.column(col, width=80, anchor="w")

        # Add data rows
        for item in data:
            values = [item.get(col, "") for col in self.tree.cget("columns")]
            self.tree.insert("", tk.END, values=values)

    def get_selected_row(self) -> Dict[str, Any]:
        """
        Get the selected row data
        
        Returns:
            Dictionary with selected row data, or empty dict if none selected
        """
        if not self.tree:
            return {}
            
        selection = self.tree.selection()
        if not selection:
            return {}

        item_id = selection[0]
        columns = self.tree.cget("columns")
        values = self.tree.item(item_id, "values")
        
        return dict(zip(columns, values))

    def refresh(self, data: List[Dict[str, Any]]):
        """
        Refresh table with new data
        
        Args:
            data: New data to display
        """
        self.data = data
        self.populate(data)
