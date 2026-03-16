# AutoArchive — Smart File Organizer

AutoArchive is a lightweight command-line file organization utility built in Python.  
It scans directories, categorizes files based on extension, and moves them into organized folders while preserving a basic undo history for safe recovery.

The project demonstrates core computer science concepts such as directory traversal, hash-map based file classification, file system manipulation, and modular software design.

---

## Features

- Scan a directory and display file metadata
- Categorize files by extension
- Automatically move files into organized folders
- Create target folders when needed
- Track moved files in an undo log
- Undo the most recent organization operation
- Simple command-line interface

---

## Technologies Used

- Python
- OS file system APIs
- File I/O
- JSON data storage
- Hash maps (dictionary-based extension mapping)
- Modular program structure

---

## Project Structure

```text
AutoArchive/
├── main.py
├── file_organizer.py
├── storage.py
├── undo_log.json
└── README.md
```

---

## How It Works

Files in a selected directory are scanned and categorized by extension using a dictionary-based mapping.

Example classification logic:

```python
{
    ".jpg": "Images",
    ".pdf": "Documents",
    ".py": "Code",
    ".zip": "Archives"
}
```

When organization runs, files are moved into matching folders such as:

```text
Images/
Documents/
Code/
Archives/
Other/
```

Each move is recorded in `undo_log.json`, allowing the most recent organization operation to be reversed.

---

## Running the Project

1. Make sure Python is installed on your system.
2. Download or clone the repository.
3. Navigate to the project folder.
4. Run:

```bash
python main.py
```

If your system uses Python 3 explicitly:

```bash
python3 main.py
```

---

## Example Interface

```text
=== AutoArchive Smart File Organizer ===
1. Scan Directory
2. Organize Files
3. Undo Last Organization
4. Exit
```

---

## Example Use Cases

- Organizing cluttered download folders
- Practicing directory traversal and file operations
- Demonstrating hash-map based classification
- Learning safe file move and undo workflows in Python

---

## Future Improvements

- Categorize files by size range
- Categorize files by last-modified date
- Add preview mode before moving files
- Support custom user-defined organization rules
- GUI version using Tkinter
- Unit testing with pytest

---

## Author

Anirudh Jha  
Computer Science — San Diego State University
