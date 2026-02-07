# Americord Production Dashboard

A professional desktop application for managing and visualizing production data with calendar-based filtering and SAP database integration.

## Features

- **Interactive Calendar Widget**: Drag-to-select date ranges with visual highlighting
- **Production Data Table**: Spreadsheet-style view with dynamic filtering
- **SAP Database Integration**: Import data from SAP databases via ODBC or direct connection
- **Mock Database**: Built-in sample data for testing and development
- **Modern UI Design**: Professional styling with Americord branding colors
- **Responsive Layout**: Adapts to different window sizes
- **Custom Icons**: Support for application and header icons

## Project Structure

```
.
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── assets/                # Icons and images
│   ├── app_icon.ico       # Taskbar/window icon
│   └── header_icon.png    # Header logo
└── src/
    ├── __init__.py
    ├── ui/                # UI components
    │   ├── __init__.py
    │   ├── main_window.py        # Main application window
    │   ├── calendar_widget.py    # Interactive calendar component
    │   ├── data_table.py         # Data table component
    │   └── sap_import_dialog.py  # SAP database import dialog
    └── utils/             # Utility functions
        ├── __init__.py
        ├── helpers.py            # Helper functions
        ├── mock_database.py      # Sample data generator
        └── sap_connector.py      # SAP database connector
```

## Installation

1. Clone or download this project
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

```bash
python main.py
```

## Features Overview

### Calendar Widget

- **Date Range Selection**: Click and drag to select multiple dates
- **Visual Feedback**: Selected dates highlighted in teal and gold
- **Current Date Indicator**: Today's date highlighted in cyan
- **Month Navigation**: Navigate between months with arrow buttons
- **Sunday-Saturday Week**: Calendar starts on Sunday

### Data Table

- **Spreadsheet View**: Display production data in tabular format
- **Dynamic Filtering**: Automatically filters based on selected date range
- **Column Headers**: Sortable and resizable columns
- **Selection Highlighting**: Gold highlight for selected rows

### Quick Actions

- **This Week**: Filter data to current week
- **All Data**: Show all available records
- **SAP Import**: Import data from SAP database
- **Exit**: Close the application

### SAP Integration

- **ODBC Connection**: Connect via ODBC DSN
- **Direct Connection**: Connect with server/database credentials
- **Query Execution**: Run custom SQL queries
- **Table Import**: Browse and import entire tables

## Customization

### Icons

Place your custom icons in the `assets/` folder:

- `app_icon.ico` - Application icon (taskbar/window)
- `header_icon.png` or `header_icon.ico` - Header logo (40px height, width auto-scaled)

### Colors

The application uses a professional color scheme:

- **Dark Navy**: `#0f1419` (headers)
- **Teal**: `#0B8FA3` (buttons, accents)
- **Cyan**: `#00D4FF` (highlights)
- **Gold**: `#D4A574` (selections)
- **Light Gray**: `#f5f7fa` (backgrounds)

### Fonts

- **Primary Font**: Arial (matching Americord.com)
- **Sizes**: 24pt (title), 11-14pt (UI elements), 10pt (data)

## Dependencies

- **tkinter**: Native Python GUI framework (included with Python)
- **Pillow >= 11.0.0**: Image handling and icon display
- **pyodbc >= 5.0.0**: SAP database connectivity

## Database Configuration

### Mock Database

The application includes a built-in mock database with sample production data:

- 10 sample records with dates, batch numbers, product codes
- Automatic "This Week" data filtering

### SAP Connection

To connect to a real SAP database:

1. Click "SAP Import" button
2. Choose ODBC or Direct connection
3. Enter credentials:
   - **ODBC**: DSN name
   - **Direct**: Server, database, username, password
4. Test connection before importing
5. Execute queries or import tables

## Development

### Adding New Features

- **UI Components**: Create new classes in `src/ui/`
- **Data Processing**: Add functions to `src/utils/`
- **Styling**: Modify color constants in component files

### Mock Data

Edit `src/utils/mock_database.py` to customize sample data structure and content.

## License

This project is developed for Americord production management.

## Support

For issues or questions, contact the development team.
