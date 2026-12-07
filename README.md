# Bulk File Renaming Tool 🔄

**Author:** pyShir | **WhatsApp:** 8801309495010

A powerful command-line tool that lets you rename files in bulk — add prefixes, suffixes, serial numbers, or rename by extension filter, all with a preview and automatic CSV backup before any changes are made.

---

## 📋 Table of Contents

- [Features](#-features)
- [Project Structure](#-project-structure)
- [Requirements](#-requirements)
- [Installation](#-installation)
- [Usage](#-usage)
- [Menu Options Explained](#-menu-options-explained)
- [How It Works](#-how-it-works)
- [Backup System](#-backup-system)
- [Folder Setup](#-folder-setup)
- [Example Workflow](#-example-workflow)
- [Contributing](#-contributing)
- [License](#-license)

---

## ✨ Features

- **5 Renaming Modes** — Bulk serial renaming, prefix, suffix, serial number with base name, and extension-filtered renaming.
- **Preview Before Apply** — See a full `old_file -> new_file` mapping before anything changes.
- **Automatic CSV Backup** — Every rename operation creates a timestamped CSV log in the `backup` folder.
- **Duplicate Name Handling** — Automatically appends `_duplicate_name` when a target filename already exists.
- **Extension Filter** — Target only specific file types (`.jpg`, `.png`, `.pdf`, etc.) before choosing a rename mode.
- **Skip & Fail Reporting** — Clear summary of renamed, skipped, and failed files.

---

## 📁 Project Structure

Bulk_File_Renaming_Tool/
│
├── main.py          # CLI entry point and menu system
├── renamer.py       # File loading, name generation, and renaming logic
├── preview.py       # Preview display and success/error messages
├── backup.py        # CSV backup creation
├── tools.py         # Shared helper utilities
└── README.md

---

## ⚙️ Requirements

- **Python 3.6+**
- Standard library only — `glob`, `csv`, `os`, `datetime`, `pathlib`, `tools`
- No third-party packages required ✅

---

## 🚀 Installation

1. **Clone or download** the project files into a folder named `Bulk_File_Renaming_Tool`.

2. **Ensure the expected folder structure exists:**

Main_folder/
└── Bulk_File_Renaming_Tool/
    ├── main.py
    ├── renamer.py
    ├── preview.py
    ├── backup.py
    ├── tools.py
    ├── backup/            ← auto-created backup CSVs live here
    └── <your target folders>/
        ├── images/
        └── documents/

> **Note:** The tool looks for target folders inside `Main_folder/Bulk_File_Renaming_Tool/`. Create your working folder (e.g., `images`) there and place the files you want to rename inside it.

3. **Create the backup folder** (if it does not exist):

mkdir -p Main_folder/Bulk_File_Renaming_Tool/backup

4. **Run the tool:**

python main.py

---

## 🖥️ Usage

When you run `main.py`, you are presented with a CLI menu:

1. Bulk File Renaming
2. Add Prefix and Rename
3. Add Suffix and Rename
4. Add Serial Number and Rename
5. Rename by Extension Filter

Choose an option, enter the required inputs, review the preview, and confirm with `y` to proceed.

---

## 📖 Menu Options Explained

### 1️⃣ Bulk File Renaming
Renames **all files** in the folder to a sequential naming scheme:

image_00001.jpg
image_00002.jpg
image_00003.jpg

- **Input required:** Folder name
- **Best for:** Numbering a folder of unsorted files.

---

### 2️⃣ Add Prefix and Rename
Adds a user-defined prefix to the beginning of every filename.

photo.jpg  →  holiday_photo.jpg

- **Input required:** Prefix, folder name

---

### 3️⃣ Add Suffix and Rename
Adds a user-defined suffix before the file extension.

report.pdf  →  report_final.pdf

- **Input required:** Suffix, folder name

---

### 4️⃣ Add Serial Number and Rename
Keeps the original filename and appends a sequential serial number.

document.docx  →  document_00001.docx

- **Input required:** Starting serial number, folder name
- **Best for:** Keeping original names while enforcing ordering.

---

### 5️⃣ Rename by Extension Filter
First choose a file extension to filter, then pick a rename mode from options 1–4.

Available extensions:
1. .jpg
2. .png
3. jpeg
4. .xjpg
5. .pdf

- **Input required:** Extension selection, folder name, and a sub-selection of rename mode.
- **Best for:** Renaming only images or only PDFs in a mixed folder.

---

## 🧠 How It Works

| Module | Responsibility |
|--------|----------------|
| `main.py` | Presents the CLI menu and routes user choices to the correct function. |
| `renamer.py` | Loads files via `glob`, generates the `{old: new}` mapping, and performs `os.rename`. |
| `preview.py` | Displays the formatted preview and final summary messages. |
| `backup.py` | Writes a timestamped CSV of every rename mapping before execution. |
| `tools.py` | Shared helpers: path builders, dictionary formatting, and list printing. |

**Rename flow:**

Select mode → Load files → Generate mapping → Preview → Confirm
    → Backup to CSV → Rename → Success summary

---

## 💾 Backup System

Before any file is renamed, a CSV backup is created automatically:

**Location:** `Main_folder/Bulk_File_Renaming_Tool/backup/`

**Filename format:** `DD_MM_YYYY_HH_MM_AM/PM.csv`

**Example:** `24_12_2024_14_30_PM.csv`

**Contents:**

Old File,New File
photo1.jpg,image_00001.jpg
photo2.jpg,image_00002.jpg

This gives you a complete audit trail to reverse or verify any operation.

---

## 📂 Folder Setup

The tool uses a fixed relative path convention:

Path('Main_folder') / 'Bulk_File_Renaming_Tool' / folder_name

So if you type `images` as your folder name, the tool will look in:

Main_folder/Bulk_File_Renaming_Tool/images/

Make sure your working folder lives inside `Main_folder/Bulk_File_Renaming_Tool/`.

---

## 🔁 Example Workflow

**Goal:** Rename all `.jpg` files in the `images` folder with a `trip_` prefix.

1. Place your `.jpg` files in `Main_folder/Bulk_File_Renaming_Tool/images/`
2. Run `python main.py`
3. Choose **`5`** (Rename by Extension Filter)
4. Select **`1`** (`.jpg`)
5. Enter folder name: `images`
6. Choose **`2`** (Add Prefix)
7. Enter prefix: `trip_`
8. Review preview:

beach.jpg      ->  trip_beach.jpg
mountain.jpg   ->  trip_mountain.jpg
sunset.jpg     ->  trip_sunset.jpg

9. Confirm with `y`
10. CSV backup created ✅ → Files renamed ✅ → Summary displayed ✅

---

## 🤝 Contributing

Contributions, bug reports, and feature suggestions are welcome!

- Fork the repository
- Create a feature branch (`git checkout -b feature/new-feature`)
- Commit your changes (`git commit -m 'Add new feature'`)
- Push to the branch (`git push origin feature/new-feature`)
- Open a Pull Request

For direct inquiries, reach out on WhatsApp: **8801309495010**

---

## 📄 License

This project is provided as-is for personal and educational use.  
Author: **pyShir** — WhatsApp: **8801309495010**

---

<p align="center">
  Made with ❤️ by <b>pyShir</b>
</p>
