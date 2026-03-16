from file_organizer import FileOrganizer
from storage import load_undo_log, save_undo_log, clear_undo_log


def display_menu():
    print("\n=== AutoArchive Smart File Organizer ===")
    print("1. Scan Directory")
    print("2. Organize Files")
    print("3. Undo Last Organization")
    print("4. Exit")


def print_file_info(file_info):
    print(f"\nName          : {file_info['name']}")
    print(f"Extension     : {file_info['extension'] or 'None'}")
    print(f"Size (bytes)  : {file_info['size_bytes']}")
    print(f"Last Modified : {file_info['last_modified']}")
    print(f"Path          : {file_info['path']}")


def main():
    organizer = FileOrganizer()

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            folder_path = input("Enter folder path to scan: ").strip()
            success, message, files = organizer.scan_directory(folder_path)
            print(message)

            if success:
                if not files:
                    print("No files found in the selected directory.")
                else:
                    print("\n=== Files Found ===")
                    for file_info in files:
                        print_file_info(file_info)

        elif choice == "2":
            folder_path = input("Enter folder path to organize: ").strip()
            success, message, move_log = organizer.organize_files(folder_path)
            print(message)

            if success:
                if move_log:
                    if save_undo_log(move_log):
                        print(f"Saved undo log for {len(move_log)} moved file(s).")
                    else:
                        print("Warning: Files were moved, but undo log could not be saved.")
                else:
                    print("No files needed organizing.")

        elif choice == "3":
            move_log = load_undo_log()
            success, message = organizer.undo_last_operation(move_log)
            print(message)

            if success:
                clear_undo_log()

        elif choice == "4":
            print("Terminating")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 4.")


if __name__ == "__main__":
    main()
