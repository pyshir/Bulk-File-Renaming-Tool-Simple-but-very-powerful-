import tools


def preview_printer(full_list, folder_name, old_new_dict, renamed_by): # full_list = [list of old files], folder_name: 'images', old_new_dict = {key:value}
    print(f"""
    ====================================
        BULK FILE RENAMING TOOL
    ====================================

Folder: {folder_name}

Total Files Found: {len(full_list)}
Matching Files: {len(old_new_dict)}

Renamed by: {renamed_by}

Generating Preview...

{tools.print_dict(old_new_dict)}

""")

def view_extension():
    items = ['.jpg', '.png', 'jpeg', '.xjpg', '.pdf']
    tools.print_list(items)
    return items

def success_msg(full_list, total_file, failed):
    print(f"""

Creating CSV Backup...

Backup Created Successfully!

Renaming Files...

Successfully Renamed: {len(full_list)}
Skipped Files: {len(total_file)-len(full_list)}
Failed Files: {len(failed)}

====================================
    RENAMING COMPLETED!
====================================
""")





    