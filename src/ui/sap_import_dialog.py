"""
SAP Database Import Dialog
Provides UI for connecting to and importing data from SAP databases
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from src.utils.sap_connector import SAPConnector


class SAPImportDialog:
    """Dialog for SAP database connection and data import"""

    def __init__(self, parent):
        """
        Initialize SAP Import Dialog
        
        Args:
            parent: Parent window
        """
        self.parent = parent
        self.connector = SAPConnector()
        self.imported_data = []
        self.dialog = None
        self.result = None

    def show(self):
        """Display the SAP import dialog"""
        self.dialog = tk.Toplevel(self.parent)
        self.dialog.title("SAP Database Import")
        self.dialog.geometry("500x600")
        self.dialog.resizable(False, False)

        # Make dialog modal
        self.dialog.transient(self.parent)
        self.dialog.grab_set()

        self._setup_ui()

    def _setup_ui(self):
        """Setup the dialog UI"""
        # Main notebook (tabs)
        notebook = ttk.Notebook(self.dialog)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        # Connection tab
        conn_frame = ttk.Frame(notebook, padding="10")
        notebook.add(conn_frame, text="Connection")
        self._setup_connection_tab(conn_frame)

        # Query tab
        query_frame = ttk.Frame(notebook, padding="10")
        notebook.add(query_frame, text="Query")
        self._setup_query_tab(query_frame)

        # Import tab
        import_frame = ttk.Frame(notebook, padding="10")
        notebook.add(import_frame, text="Import")
        self._setup_import_tab(import_frame)

        # Buttons frame
        button_frame = ttk.Frame(self.dialog)
        button_frame.pack(fill="x", padx=10, pady=10)

        close_button = ttk.Button(button_frame, text="Close", command=self._close_dialog)
        close_button.pack(side="right", padx=5)

    def _close_dialog(self):
        """Close the dialog window"""
        if self.dialog:
            self.dialog.destroy()

    def _setup_connection_tab(self, parent):
        """Setup connection configuration tab"""
        # Connection method selection
        ttk.Label(parent, text="Connection Method:").grid(row=0, column=0, sticky="w", pady=5)
        
        self.conn_method = tk.StringVar(value="direct")
        ttk.Radiobutton(parent, text="Direct Connection", variable=self.conn_method, 
                       value="direct", command=self._update_connection_fields).grid(row=1, column=0, sticky="w")
        ttk.Radiobutton(parent, text="ODBC DSN", variable=self.conn_method, 
                       value="odbc", command=self._update_connection_fields).grid(row=2, column=0, sticky="w")

        # Connection fields frame
        self.conn_fields_frame = ttk.LabelFrame(parent, text="Connection Settings", padding="10")
        self.conn_fields_frame.grid(row=3, column=0, sticky="nsew", pady=10)
        self.conn_fields_frame.columnconfigure(1, weight=1)

        self._update_connection_fields()

        # Test connection button
        ttk.Button(parent, text="Test Connection", command=self._test_connection).grid(row=4, column=0, sticky="w", pady=10)
        
        # Status label
        self.conn_status_label = ttk.Label(parent, text="Status: Not Connected", foreground="red")
        self.conn_status_label.grid(row=5, column=0, sticky="w")

    def _update_connection_fields(self):
        """Update connection fields based on selected method"""
        for widget in self.conn_fields_frame.winfo_children():
            widget.destroy()

        if self.conn_method.get() == "odbc":
            self._create_odbc_fields()
        else:
            self._create_direct_fields()

    def _create_odbc_fields(self):
        """Create ODBC connection fields"""
        ttk.Label(self.conn_fields_frame, text="DSN:").grid(row=0, column=0, sticky="w", pady=5)
        self.dsn_entry = ttk.Entry(self.conn_fields_frame)
        self.dsn_entry.grid(row=0, column=1, sticky="ew", pady=5)

        ttk.Label(self.conn_fields_frame, text="Username:").grid(row=1, column=0, sticky="w", pady=5)
        self.odbc_user_entry = ttk.Entry(self.conn_fields_frame)
        self.odbc_user_entry.grid(row=1, column=1, sticky="ew", pady=5)

        ttk.Label(self.conn_fields_frame, text="Password:").grid(row=2, column=0, sticky="w", pady=5)
        self.odbc_pass_entry = ttk.Entry(self.conn_fields_frame, show="*")
        self.odbc_pass_entry.grid(row=2, column=1, sticky="ew", pady=5)

    def _create_direct_fields(self):
        """Create direct connection fields"""
        ttk.Label(self.conn_fields_frame, text="Server:").grid(row=0, column=0, sticky="w", pady=5)
        self.server_entry = ttk.Entry(self.conn_fields_frame)
        self.server_entry.grid(row=0, column=1, sticky="ew", pady=5)

        ttk.Label(self.conn_fields_frame, text="Port:").grid(row=1, column=0, sticky="w", pady=5)
        self.port_entry = ttk.Entry(self.conn_fields_frame)
        self.port_entry.insert(0, "1433")
        self.port_entry.grid(row=1, column=1, sticky="ew", pady=5)

        ttk.Label(self.conn_fields_frame, text="Database:").grid(row=2, column=0, sticky="w", pady=5)
        self.db_entry = ttk.Entry(self.conn_fields_frame)
        self.db_entry.grid(row=2, column=1, sticky="ew", pady=5)

        ttk.Label(self.conn_fields_frame, text="Username:").grid(row=3, column=0, sticky="w", pady=5)
        self.direct_user_entry = ttk.Entry(self.conn_fields_frame)
        self.direct_user_entry.grid(row=3, column=1, sticky="ew", pady=5)

        ttk.Label(self.conn_fields_frame, text="Password:").grid(row=4, column=0, sticky="w", pady=5)
        self.direct_pass_entry = ttk.Entry(self.conn_fields_frame, show="*")
        self.direct_pass_entry.grid(row=4, column=1, sticky="ew", pady=5)

    def _test_connection(self):
        """Test the database connection"""
        try:
            if self.conn_method.get() == "odbc":
                success = self.connector.connect_odbc(
                    self.dsn_entry.get(),
                    self.odbc_user_entry.get(),
                    self.odbc_pass_entry.get()
                )
            else:
                success = self.connector.connect_direct(
                    self.server_entry.get(),
                    int(self.port_entry.get()),
                    self.db_entry.get(),
                    self.direct_user_entry.get(),
                    self.direct_pass_entry.get()
                )

            if success:
                self.conn_status_label.config(text="Status: Connected", foreground="green")
                messagebox.showinfo("Success", "Connection successful!")
            else:
                self.conn_status_label.config(text="Status: Connection Failed", foreground="red")
                messagebox.showerror("Error", "Failed to connect to database")
        except Exception as e:
            self.conn_status_label.config(text="Status: Error", foreground="red")
            messagebox.showerror("Error", f"Connection error: {str(e)}")

    def _setup_query_tab(self, parent):
        """Setup custom query tab"""
        ttk.Label(parent, text="SQL Query:").pack(anchor="w", pady=5)
        
        self.query_text = tk.Text(parent, height=15, width=50, wrap=tk.WORD)
        self.query_text.pack(fill="both", expand=True, pady=5)
        
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=self.query_text.yview)
        scrollbar.pack(side="right", fill="y")
        self.query_text.config(yscrollcommand=scrollbar.set)

        ttk.Button(parent, text="Execute Query", command=self._execute_query).pack(anchor="w", pady=5)
        
        self.query_result_label = ttk.Label(parent, text="Ready")
        self.query_result_label.pack(anchor="w")

    def _execute_query(self):
        """Execute custom SQL query"""
        if not self.connector.is_connected:
            messagebox.showwarning("Not Connected", "Please establish a database connection first")
            return

        try:
            query = self.query_text.get(1.0, tk.END).strip()
            if not query:
                messagebox.showwarning("Empty Query", "Please enter a SQL query")
                return

            self.imported_data = self.connector.execute_query(query)
            self.query_result_label.config(text=f"Query executed successfully. Rows: {len(self.imported_data)}")
            messagebox.showinfo("Success", f"Query executed! Retrieved {len(self.imported_data)} rows")
        except Exception as e:
            messagebox.showerror("Query Error", str(e))

    def _setup_import_tab(self, parent):
        """Setup data import tab"""
        ttk.Label(parent, text="Available Tables:").pack(anchor="w", pady=5)
        
        # Tables listbox
        frame = ttk.Frame(parent)
        frame.pack(fill="both", expand=True, pady=5)
        
        scrollbar = ttk.Scrollbar(frame)
        scrollbar.pack(side="right", fill="y")
        
        self.tables_listbox = tk.Listbox(frame, yscrollcommand=scrollbar.set)
        self.tables_listbox.pack(fill="both", expand=True)
        scrollbar.config(command=self.tables_listbox.yview)

        # Refresh and import buttons
        ttk.Button(parent, text="Refresh Tables", command=self._refresh_tables).pack(anchor="w", pady=5)
        ttk.Button(parent, text="Import Selected Table", command=self._import_table).pack(anchor="w", pady=5)

        self.import_result_label = ttk.Label(parent, text="")
        self.import_result_label.pack(anchor="w")

    def _refresh_tables(self):
        """Refresh list of available tables"""
        if not self.connector.is_connected:
            messagebox.showwarning("Not Connected", "Please establish a database connection first")
            return

        try:
            tables = self.connector.get_tables()
            self.tables_listbox.delete(0, tk.END)
            for table in tables:
                self.tables_listbox.insert(tk.END, table)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def _import_table(self):
        """Import selected table"""
        if not self.connector.is_connected:
            messagebox.showwarning("Not Connected", "Please establish a database connection first")
            return

        selection = self.tables_listbox.curselection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select a table to import")
            return

        try:
            table_name = self.tables_listbox.get(selection[0])
            self.imported_data = self.connector.import_table(table_name)
            self.import_result_label.config(text=f"Imported {len(self.imported_data)} rows from {table_name}")
            messagebox.showinfo("Success", f"Imported {len(self.imported_data)} rows from {table_name}")
        except Exception as e:
            messagebox.showerror("Import Error", str(e))
