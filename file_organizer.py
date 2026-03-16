import os
import shutil
from datetime import datetime


class FileOrganizer:
    def __init__(self):
        self.extension_map = {
            ".jpg": "Images",
            ".jpeg": "Images",
            ".png": "Images",
            ".gif": "Images",
            ".pdf": "Documents",
            ".doc": "Documents",
            ".docx": "Documents",
            ".txt": "Documents",
            ".csv": "Documents",
            ".py": "Code",
            ".java": "Code",
            ".cpp": "Code",
            ".js": "Code",
            ".zip": "Archives",
            ".rar": "Archives",
            ".mp3": "Audio",
            ".wav": "Audio",
            ".mp4": "Videos",
            ".mov": "Videos"
        }

    def scan_directory(self, folder_path):
        if not os.path.isdir(folder_path):
            return False, "Invalid folder path.", []

        files = []
        for item in os.listdir(folder_path):
            full_path = os.path.join(folder_path, item)
            if os.path.isfile(full_path):
                files.append(self._get_file_info(full_path))

        return True, "Directory scanned successfully.", files

    def organize_files(self, folder_path):
        if not os.path.isdir(folder_path):
            return False, "Invalid folder path.", []

        move_log = []

        for item in os.listdir(folder_path):
            source_path = os.path.join(folder_path, item)

            if not os.path.isfile(source_path):
                continue

            _, extension = os.path.splitext(item)
            extension = extension.lower()

            target_folder_name = self.extension_map.get(extension, "Other")
            target_folder_path = os.path.join(folder_path, target_folder_name)

            if not os.path.exists(target_folder_path):
                os.makedirs(target_folder_path)

            destination_path = os.path.join(target_folder_path, item)

            if os.path.abspath(source_path) == os.path.abspath(destination_path):
                continue

            if os.path.exists(destination_path):
                destination_path = self._generate_unique_name(destination_path)

            shutil.move(source_path, destination_path)

            move_log.append({
                "source": source_path,
                "destination": destination_path,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })

        return True, "Files organized successfully.", move_log

    def undo_last_operation(self, move_log):
        if not move_log:
            return False, "No moves available to undo."

        undone_count = 0

        for move in reversed(move_log):
            source = move["source"]
            destination = move["destination"]

            if os.path.exists(destination):
                source_folder = os.path.dirname(source)
                if not os.path.exists(source_folder):
                    os.makedirs(source_folder)

                restored_path = source
                if os.path.exists(restored_path):
                    restored_path = self._generate_unique_name(restored_path)

                shutil.move(destination, restored_path)
                undone_count += 1

        return True, f"Undo complete. Restored {undone_count} file(s)."

    def _get_file_info(self, file_path):
        file_name = os.path.basename(file_path)
        file_size = os.path.getsize(file_path)
        modified_time = os.path.getmtime(file_path)

        _, extension = os.path.splitext(file_name)

        return {
            "name": file_name,
            "path": file_path,
            "extension": extension.lower(),
            "size_bytes": file_size,
            "last_modified": datetime.fromtimestamp(modified_time).strftime("%Y-%m-%d %H:%M:%S")
        }

    def _generate_unique_name(self, path):
        base, extension = os.path.splitext(path)
        counter = 1
        new_path = f"{base}_{counter}{extension}"

        while os.path.exists(new_path):
            counter += 1
            new_path = f"{base}_{counter}{extension}"

        return new_path
