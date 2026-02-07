"""
Calendar Component
Displays a calendar for date selection and highlighting
"""

import tkinter as tk
from datetime import datetime, timedelta
import calendar


class CalendarWidget:
    """Calendar widget for date selection and display"""

    def __init__(self, parent, callback=None):
        """
        Initialize calendar widget
        
        Args:
            parent: Parent frame
            callback: Optional callback function when dates are selected
        """
        self.parent = parent
        self.callback = callback
        self.selected_date = datetime.now()
        self.start_date = datetime.now()
        self.end_date = datetime.now()
        self.current_month = datetime.now()
        self.dragging = False
        self.drag_start_date = None
        self.date_buttons = {}
        self.month_cached = None
        self.drag_date_buttons = {}  # Maps date objects to buttons for drag detection
        self.setup_ui()

    def setup_ui(self):
        """Setup the calendar UI"""
        # Create main frame with modern styling matching Americord branding
        calendar_frame = tk.Frame(self.parent, bg="#f9f9f9", relief="solid", borderwidth=1)
        calendar_frame.pack(fill="both", expand=True, padx=5, pady=5)

        # Title
        title = tk.Label(calendar_frame, text="Calendar", font=("Arial", 14, "bold"), 
                        bg="#f5f7fa", fg="#0f1419")
        title.pack(fill="x", padx=10, pady=(10, 5))

        # Navigation frame
        nav_frame = tk.Frame(calendar_frame, bg="#f5f7fa")
        nav_frame.pack(fill="x", pady=5, padx=10)

        prev_btn = tk.Button(nav_frame, text="◀", width=3, command=self.prev_month,
                            bg="#0B8FA3", fg="white", font=("Arial", 11, "bold"),
                            relief="flat", cursor="hand2")
        prev_btn.pack(side="left")
        
        self.month_label = tk.Label(nav_frame, text="", font=("Arial", 12, "bold"),
                                   bg="#f5f7fa", fg="#0f1419")
        self.month_label.pack(side="left", expand=True, fill="x", padx=10)
        
        next_btn = tk.Button(nav_frame, text="▶", width=3, command=self.next_month,
                            bg="#0B8FA3", fg="white", font=("Arial", 11, "bold"),
                            relief="flat", cursor="hand2")
        next_btn.pack(side="right")

        # Calendar grid frame
        self.grid_frame = tk.Frame(calendar_frame, bg="#f5f7fa")
        self.grid_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Draw calendar
        self.draw_calendar()

    def draw_calendar(self):
        """Draw the calendar for current month"""
        # Check if month changed
        month_year = (self.current_month.year, self.current_month.month)
        
        if self.month_cached != month_year:
            # Month changed, rebuild everything
            self.month_cached = month_year
            for widget in self.grid_frame.winfo_children():
                widget.destroy()
            self.date_buttons = {}
            self._create_calendar_widgets()
        else:
            # Month same, just update colors
            self._update_button_colors()

    def _create_calendar_widgets(self):
        """Create all calendar widgets for the month"""
        # Update month label
        self.month_label.config(text=self.current_month.strftime("%B %Y"))

        # Days of week header (Sunday first)
        days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
        for i, day in enumerate(days):
            label = tk.Label(self.grid_frame, text=day, font=("Arial", 10, "bold"),
                           bg="#0B8FA3", fg="white", pady=8)
            label.grid(row=0, column=i, sticky="nsew", padx=1, pady=1)

        # Get calendar for current month
        year = self.current_month.year
        month = self.current_month.month
        
        # Get first day of month and number of days
        # monthrange returns (first_weekday, num_days) where Monday=0, Sunday=6
        first_day = calendar.monthrange(year, month)[0]
        num_days = calendar.monthrange(year, month)[1]
        
        # Adjust first_day so Sunday=0 instead of Monday=0
        first_day = (first_day + 1) % 7

        # Add previous month's days
        if month == 1:
            prev_month_days = calendar.monthrange(year - 1, 12)[1]
        else:
            prev_month_days = calendar.monthrange(year, month - 1)[1]

        for i in range(first_day):
            prev_day = prev_month_days - first_day + i + 1
            label = tk.Label(self.grid_frame, text=str(prev_day), fg="#cccccc",
                           bg="#ffffff", font=("Arial", 9))
            label.grid(row=1 + i // 7, column=i % 7, sticky="nsew", padx=1, pady=1)

        # Add current month's days
        for day in range(1, num_days + 1):
            row = (first_day + day - 1) // 7 + 1
            col = (first_day + day - 1) % 7

            date = datetime(year, month, day)
            
            btn = tk.Button(
                self.grid_frame,
                text=str(day),
                relief="flat",
                cursor="hand2",
                command=lambda d=day: self.select_date(d)
            )
            
            # Store button reference
            self.date_buttons[date.date()] = btn
            self.drag_date_buttons[btn] = date
            
            # Bind mouse events for dragging
            btn.bind("<Button-1>", self.on_date_press)
            btn.bind("<B1-Motion>", self.on_date_drag)
            btn.bind("<ButtonRelease-1>", self.on_date_release)
            
            btn.grid(row=row, column=col, sticky="nsew", padx=1, pady=1)

        # Add next month's days
        total_cells = (first_day + num_days)
        remaining = 42 - total_cells
        for i in range(remaining):
            label = tk.Label(self.grid_frame, text=str(i + 1), fg="#cccccc",
                           bg="#ffffff", font=("Arial", 9))
            row = (first_day + num_days + i) // 7 + 1
            col = (first_day + num_days + i) % 7
            label.grid(row=row, column=col, sticky="nsew", padx=1, pady=1)

        # Configure grid weights
        for i in range(7):
            self.grid_frame.grid_columnconfigure(i, weight=1)
        for i in range(7):
            self.grid_frame.grid_rowconfigure(i, weight=1)
        
        # Update button colors
        self._update_button_colors()

    def _update_button_colors(self):
        """Update button colors based on date range"""
        today = datetime.now()
        
        for date_obj, btn in self.date_buttons.items():
            is_today = date_obj == today.date()
            is_in_range = (self.start_date and self.end_date and 
                          self.start_date.date() <= date_obj <= self.end_date.date())
            is_start = self.start_date and date_obj == self.start_date.date()
            is_end = self.end_date and date_obj == self.end_date.date()
            
            # Determine button colors (sophisticated palette: teal for selected, gold for range)
            if is_start or is_end:
                bg_color = "#0B8FA3"
                fg_color = "white"
                font_weight = "bold"
            elif is_in_range:
                bg_color = "#74CED4"
                fg_color = "white"
                font_weight = "normal"
            elif is_today:
                bg_color = "#004553"
                fg_color = "#ffffff"
                font_weight = "bold"
            else:
                bg_color = "#ffffff"
                fg_color = "#0f1419"
                font_weight = "normal"
            
            btn.config(bg=bg_color, fg=fg_color, font=("Arial", 10, font_weight))

    def select_date(self, day):
        """
        Handle date selection
        
        Args:
            day: Day number
        """
        self.selected_date = datetime(
            self.current_month.year,
            self.current_month.month,
            day
        )
        self.start_date = self.selected_date
        self.end_date = self.selected_date
        self._update_button_colors()
        
        if self.callback:
            self.callback(self.selected_date, self.selected_date)

    def on_date_press(self, event):
        """Handle mouse press on date"""
        self.dragging = True
        self.drag_start_date = self.drag_date_buttons.get(event.widget)
        if self.drag_start_date:
            self.start_date = self.drag_start_date
            self.end_date = self.drag_start_date
            self._update_button_colors()

    def on_date_drag(self, event):
        """Handle mouse drag over dates"""
        if not self.dragging or self.drag_start_date is None:
            return
        
        # Get the widget under the mouse
        widget = event.widget.winfo_containing(event.x_root, event.y_root)
        if widget and widget in self.drag_date_buttons:
            drag_date = self.drag_date_buttons[widget]
            
            # Calculate range from original press point to current drag point
            if drag_date < self.drag_start_date:
                self.start_date = drag_date
                self.end_date = self.drag_start_date
            else:
                self.start_date = self.drag_start_date
                self.end_date = drag_date
            
            # Just update colors, don't rebuild
            self._update_button_colors()
            
            # Update data table in real-time while dragging
            if self.callback:
                start = self.start_date if isinstance(self.start_date, datetime) else datetime.combine(self.start_date, datetime.min.time())
                end = self.end_date if isinstance(self.end_date, datetime) else datetime.combine(self.end_date, datetime.min.time())
                self.callback(start, end)

    def on_date_release(self, event):
        """Handle mouse release on date"""
        self.dragging = False
        
        # Find the widget under the mouse cursor (where the drag ended)
        widget = event.widget.winfo_containing(event.x_root, event.y_root)
        drag_date = self.drag_date_buttons.get(widget) if widget else None
        
        # If mouse is outside buttons, use the event widget as fallback
        if not drag_date:
            drag_date = self.drag_date_buttons.get(event.widget)
        
        if drag_date and self.drag_start_date:
            # Ensure start_date is before end_date
            if drag_date < self.drag_start_date:
                self.start_date = drag_date
                self.end_date = self.drag_start_date
            else:
                self.start_date = self.drag_start_date
                self.end_date = drag_date
            
            # Update colors
            self._update_button_colors()
            self.drag_start_date = None
            
            if self.callback:
                # Convert to datetime if needed
                start = self.start_date if isinstance(self.start_date, datetime) else datetime.combine(self.start_date, datetime.min.time())
                end = self.end_date if isinstance(self.end_date, datetime) else datetime.combine(self.end_date, datetime.min.time())
                self.callback(start, end)

    def prev_month(self):
        """Go to previous month"""
        first_day = self.current_month.replace(day=1)
        self.current_month = first_day - timedelta(days=1)
        self.draw_calendar()

    def next_month(self):
        """Go to next month"""
        last_day = self.current_month.replace(day=28) + timedelta(days=4)
        self.current_month = last_day - timedelta(days=last_day.day - 1)
        self.draw_calendar()

    def get_selected_date(self):
        """Get currently selected date"""
        return self.selected_date
    
    def get_selected_dates(self):
        """Get date range"""
        return self.start_date, self.end_date
