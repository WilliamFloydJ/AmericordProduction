"""
Build script to create a single-file executable
Run this with: python build_exe.py
"""

import PyInstaller.__main__
import os

# Get the directory of this script
script_dir = os.path.dirname(os.path.abspath(__file__))

# Assets to include
assets_dir = os.path.join(script_dir, 'assets')

# Build the executable
PyInstaller.__main__.run([
    'main.py',
    '--onefile',                    # Create a single executable file
    '--windowed',                   # No console window (GUI only)
    '--name=AmicordProduction',     # Name of the executable
    '--icon=assets/app_icon.ico' if os.path.exists(os.path.join(script_dir, 'assets', 'app_icon.ico')) else '',
    f'--add-data=assets{os.pathsep}assets',  # Include assets folder
    '--clean',                      # Clean PyInstaller cache
    '--noconfirm',                  # Replace output without asking
])

print("\n" + "="*60)
print("Build complete!")
print("Executable location: dist/AmicordProduction.exe")
print("="*60)
