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
