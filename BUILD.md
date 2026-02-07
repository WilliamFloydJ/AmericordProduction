# Build Instructions

## Creating a Single-File Executable

### Quick Build

1. Install PyInstaller:

   ```bash
   pip install pyinstaller
   ```

2. Run the build script:

   ```bash
   python build_exe.py
   ```

3. Find your executable:
   - Location: `dist/AmicordProduction.exe`
   - This is a standalone file that can run without Python installed

### Manual Build (Alternative)

If you prefer to build manually:

```bash
pyinstaller --onefile --windowed --name=AmicordProduction --icon=assets/app_icon.ico --add-data="assets;assets" main.py
```

### Distribution

The executable in `dist/AmicordProduction.exe` is completely standalone:

- No Python installation required on target machine
- All dependencies bundled inside
- Assets (icons) embedded in the executable
- Can be distributed as a single file

### Important Notes

1. **Assets Folder**: If you have icons in `assets/`, they are embedded in the executable
2. **File Size**: The executable will be 30-50 MB due to bundled Python runtime
3. **Antivirus**: Some antivirus software may flag PyInstaller executables - this is normal
4. **First Run**: The first launch may be slower as it extracts files to a temp directory

### Troubleshooting

- **Missing modules**: Add `--hidden-import=module_name` to the build command
- **Icon not showing**: Make sure `assets/app_icon.ico` exists before building
- **Runtime errors**: Test with `--onefile` removed first to see detailed error messages

### For Development

Keep using `python main.py` for testing. Only build the executable for distribution.
