# 📁 Bulk File Renamer

**Author:** pyShir  
**WhatsApp:** +8801309495010

A Python-based command-line application that allows users to rename multiple files at once. It provides several renaming options, including bulk renaming, adding prefixes, adding suffixes, inserting serial numbers, and renaming files based on their extensions.

The application also includes a preview system and backup functionality to make file renaming safer and easier.

## ✨ Features

- **Bulk File Renaming:** Rename multiple files at once.
- **Add Prefix:** Add a custom prefix to filenames.
- **Add Suffix:** Add a custom suffix to filenames.
- **Serial Numbering:** Rename files with sequential numbers starting from a user-defined number.
- **Extension Filtering:** Select files based on their extensions before renaming.
- **Preview Before Renaming:** View old and new filenames before applying changes.
- **Backup Support:** Create a backup of renaming information before modifying files.
- **Success Report:** Display renaming results and identify failed operations.

## 🛠️ Technologies Used

- Python 3
- Python Standard Library
- Modular Programming

## 📂 Project Structure

```text
Bulk-File-Renamer/
│
├── main.py
├── backup.py
├── preview.py
├── renamer.py
│
└── README.md
```

## 🚀 Getting Started

### Prerequisites

Make sure Python 3 is installed.

```bash
python --version
```

### Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/Bulk-File-Renamer.git
```

2. Navigate to the project directory:

```bash
cd Bulk-File-Renamer
```

3. Run the application:

```bash
python main.py
```

## 📖 How to Use

After running the application, an interactive menu will appear.

### Main Menu

```text
1. Bulk File Renaming
2. Add Prefix and Rename
3. Add Suffix and Rename
4. Add Serial Number and Rename
5. Rename by Extension Filter
```

### 1. Bulk File Renaming

Rename all files inside a selected folder using the application's default serial-number-based renaming logic.

### 2. Add Prefix and Rename

Add a custom prefix to the beginning of every filename.

**Example:**

```text
Before:
photo.jpg
document.pdf
video.mp4

Prefix: New_

After:
New_photo.jpg
New_document.pdf
New_video.mp4
```

### 3. Add Suffix and Rename

Add a custom suffix to the end of every filename while preserving its extension.

**Example:**

```text
Before:
photo.jpg
document.pdf

Suffix: _backup

After:
photo_backup.jpg
document_backup.pdf
```

### 4. Add Serial Number and Rename

Rename files using sequential numbers, starting from a number provided by the user.

**Example:**

```text
Starting Serial Number: 1

Before:
photo.jpg
document.pdf
video.mp4

After:
1.jpg
2.pdf
3.mp4
```

### 5. Rename by Extension Filter

Filter files according to their extensions and choose a renaming operation.

Available operations:

- Bulk File Renaming
- Add Prefix and Rename
- Add Suffix and Rename
- Add Serial Number and Rename

## 🔒 Safety Features

Before renaming files, the application:

1. Generates a preview of proposed filename changes.
2. Asks the user for confirmation.
3. Creates a backup of renaming information.
4. Executes the renaming operation.
5. Displays a report of successful and failed operations.

**Note:** Always keep a separate copy of important files before performing bulk renaming operations.

## 🧩 Module Description

| Module | Responsibility |
|---|---|
| `main.py` | Controls application workflow and user interaction |
| `renamer.py` | Loads files, generates new filenames, and performs renaming |
| `preview.py` | Displays file previews and operation results |
| `backup.py` | Handles backup creation |

## 🎯 Project Goals

The main goal of this project is to simplify repetitive file-renaming tasks through an interactive command-line interface.

It demonstrates practical Python programming concepts such as:

- Functions and modules
- File handling
- Conditional statements
- Loops
- User input handling
- Dictionaries
- Modular code organization

## 🔮 Future Improvements

- Graphical User Interface (GUI)
- Undo and restore functionality
- Custom filename patterns
- Better duplicate filename handling
- Advanced file filtering
- Improved error handling and input validation
- Recursive folder scanning

## 👨‍💻 Author

**pyShir**

WhatsApp: [+8801309495010](https://wa.me/8801309495010)

---

⭐ If you find this project useful, consider giving it a star!
