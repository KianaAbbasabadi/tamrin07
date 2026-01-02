## License Plate Builder

This simple Tkinter app renders an Iranian-style license plate template and lets you edit the plate parts directly in the GUI fields.

### Requirements

- Python 3
- Tkinter (bundled with most Python installations)
- Pillow (`pip install pillow`)

### Run locally

1. Ensure `plate.jpg` remains in the repository root (the GUI uses it as the background).
2. Install dependencies:

   ```bash
   pip install pillow
   ```

3. Start the app:

   ```bash
   python tamrin7.py
   ```

### What it does

- Renders a window sized to fit the included plate template image.
- Provides four editable fields for the plate segments (two numbers, a letter, and three numbers, plus the region code).
- Uses a regex validator to confirm the combined plate format when the script runs in a terminal.

### Notes

- The default font in `tamrin7.py` is set to `"B Traffic"`. If the font is not installed on your system, Tkinter will fall back to a default font.
- The validator expects the format `NNLNNN-iranNN` (e.g., `12ب345-iran11`) and performs a case-insensitive match on `iran`.
