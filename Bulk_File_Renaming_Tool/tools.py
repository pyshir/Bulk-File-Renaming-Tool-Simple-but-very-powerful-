from pathlib import Path

# Converts dictionary values from full paths to just filenames
def path_to_name_dict(dict):
    name_dict = {}
    for i, j in dict.items():
        i = Path(i).name
        j = Path(j).name
        name_dict[i] = j
    return name_dict

# Formats the rename dictionary into readable "old -> new" string lines
def print_dict(old_new_dict):
    name_dict = path_to_name_dict(old_new_dict)
    lines = [f'{i}  ->  {j}\n' for i, j in name_dict.items()]
    return ''.join(lines)

# Returns the base project path: Main_folder/Bulk_File_Renaming_Tool
def project_path():
    return Path('Main_folder')/'Bulk_File_Renaming_Tool'

# Returns the path to the backup subdirectory
def backup_path_maker():
    return project_path()/'backup'

# Prints a numbered list of items (used for extension selection)
def print_list(items): # item = []
    counter = 1
    for i in items:
        print(f'{counter}. {i}')
        counter += 1