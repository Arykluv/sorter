import os
import shutil

# File categories
FILE_TYPES = {
    'Images': ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.svg'],
    'Videos': ['.mp4', '.mkv', '.mov', '.avi'],
    'Documents': ['.pdf', '.docx', '.doc', '.txt', '.pptx', '.xlsx'],
    'Music': ['.mp3', '.wav', '.aac'],
    'Archives': ['.zip', '.rar', '.7z'],
    'Code': ['.py', '.js', '.html', '.css', '.c', '.cpp', '.java']
}

def organize_current_folder():
    folder_path = os.getcwd() 
    
    print(f"Organizing files in: {folder_path}")

    for item in os.listdir(folder_path):
        item_path = os.path.join(folder_path, item)

        # ❌ Skip folders
        if os.path.isdir(item_path):
            continue

        # Get extension
        _, ext = os.path.splitext(item)
        ext = ext.lower()

        moved = False

        
        for category, extensions in FILE_TYPES.items():
            if ext in extensions:
                category_folder = os.path.join(folder_path, category)
                os.makedirs(category_folder, exist_ok=True)

                shutil.move(item_path, os.path.join(category_folder, item))
                moved = True
                break

        
        if not moved:
            other_folder = os.path.join(folder_path, "Others")
            os.makedirs(other_folder, exist_ok=True)
            shutil.move(item_path, os.path.join(other_folder, item))

    print("✔ Done! Folder organized successfully.")

if __name__ == "__main__":
    organize_current_folder()
