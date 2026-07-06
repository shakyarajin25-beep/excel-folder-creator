# Folder Creator from Excel

A simple Python GUI tool that reads folder names from the first column of an Excel file and creates numbered folders in a selected destination directory.

## Features

- Select an Excel file (`.xlsx` or `.xls`)
- Choose a destination folder
- Preview the first 10 folder names before creation
- Create uniquely numbered folders based on the first column values

## Requirements

- Python 3.x
- `pandas`
- `openpyxl`

## Setup

1. Create and activate a virtual environment (recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

## Usage

```powershell
python code.py
```

Then use the GUI to select your Excel file and destination folder.

## Notes

- The app uses the first worksheet and reads values from the first column.
- Invalid characters are removed from folder names.
- Existing folders are skipped and counted separately.
