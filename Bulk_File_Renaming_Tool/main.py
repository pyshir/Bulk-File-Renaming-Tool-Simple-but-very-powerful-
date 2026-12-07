import backup, preview, renamer

if __name__ == '__main__':

    while True:
        print("""
1. Bulk File Renaming
2. Add Prefix and Rename
3. Add Suffix and Rename
4. Add Serial Number and Rename
5. Rename by Extension Filter
""")
        choice = input('choose One: ')

        if choice == '1':
            finder = '*'
            folder_name = input('Enter Folder name: ')
            full_list, obj_list, total_file = renamer.load_files(finder, folder_name)
            if full_list:
                old_new_dict = renamer.old_new_dict_maker(obj_list, total_file)
                preview.preview_printer(full_list, folder_name, old_new_dict, renamed_by = 'Serial No.')
                confirm = input('Do you want to continue? (y/n): ').lower()            
                if confirm[0] == 'y':
                    backup.backup(old_new_dict)
                    failed = renamer.re_name(old_new_dict, folder_name)
                    preview.success_msg(full_list, total_file, failed)
                else:
                    break
            else:
                print(f'No file found')

        elif choice == '2':
            prefix = input('Enter prefix: ')
            folder_name = input('Enter Folder name: ')
            finder = '*'
            full_list, obj_list, total_file = renamer.load_files(finder, folder_name)
            old_new_dict = renamer.old_new_dict_maker(obj_list, total_file, prefix, None)
            preview.preview_printer(full_list, folder_name, old_new_dict, 'Prefix')
            confirm = input('Do you want to continue? (y/n): ').lower()            
            if confirm[0] == 'y':
                backup.backup(old_new_dict)
                failed = renamer.re_name(old_new_dict, folder_name)
                preview.success_msg(full_list, total_file, failed)
            else:
                break

        elif choice == '3':
            suffix = input('Enter suffix: ')
            folder_name = input('Enter Folder name: ')
            finder = '*'
            full_list, obj_list, total_file = renamer.load_files(finder, folder_name)
            old_new_dict = renamer.old_new_dict_maker(obj_list, total_file, suffix = suffix)
            preview.preview_printer(full_list, folder_name, old_new_dict, 'Suffix')
            confirm = input('Do you want to continue? (y/n): ').lower()            
            if confirm[0] == 'y':
                backup.backup(old_new_dict)
                failed = renamer.re_name(old_new_dict, folder_name)
                preview.success_msg(full_list, total_file, failed)
            else:
                break

        elif choice == '4':
            serial = int(input('Enter Starting serial no: '))
            folder_name = input('Enter Folder name: ')
            finder = '*'
            full_list, obj_list, total_file = renamer.load_files(finder, folder_name)
            old_new_dict = renamer.old_new_dict_maker(obj_list, total_file, serial = serial)
            preview.preview_printer(full_list, folder_name, old_new_dict, 'Serial No')
            confirm = input('Do you want to continue? (y/n): ').lower()            
            if confirm[0] == 'y':
                backup.backup(old_new_dict)
                failed = renamer.re_name(old_new_dict, folder_name)
                preview.success_msg(full_list, total_file, failed)
            else:
                break

        elif choice == '5':
            listing = preview.view_extension()
            extension = input('Choose one: ')
            extension = '*' + listing[int(extension) - 1]
            folder_name = input('Enter Folder name: ')
            full_list, obj_list, total_file = renamer.load_files(extension, folder_name)
            print("""
1. Bulk File Renaming
2. Add Prefix and Rename
3. Add Suffix and Rename
4. Add Serial Number and Rename
            """)
            selection = input('Choose one: ')

            if selection == '1':
                if full_list:
                    old_new_dict = renamer.old_new_dict_maker(obj_list, total_file)
                    preview.preview_printer(full_list, folder_name, old_new_dict, renamed_by = 'Serial No.')
                    confirm = input('Do you want to continue? (y/n): ').lower()            
                    if confirm[0] == 'y':
                        backup.backup(old_new_dict)
                        failed = renamer.re_name(old_new_dict, folder_name)
                        preview.success_msg(full_list, total_file, failed)
                    else:
                        break
                else:
                    print(f'No file found')                

            elif selection == '2':
                prefix = input('Enter prefix: ')
                full_list, obj_list, total_file = renamer.load_files(extension, folder_name)
                old_new_dict = renamer.old_new_dict_maker(obj_list, total_file, prefix, None)
                preview.preview_printer(full_list, folder_name, old_new_dict, 'Prefix')
                confirm = input('Do you want to continue? (y/n): ').lower()            
                if confirm[0] == 'y':
                    backup.backup(old_new_dict)
                    failed = renamer.re_name(old_new_dict, folder_name)
                    preview.success_msg(full_list, total_file, failed)
                else:
                    break

            elif selection == '3':
                suffix = input('Enter suffix: ')
                full_list, obj_list, total_file = renamer.load_files(extension, folder_name)
                old_new_dict = renamer.old_new_dict_maker(obj_list, total_file, suffix = suffix)
                preview.preview_printer(full_list, folder_name, old_new_dict, 'Suffix')
                confirm = input('Do you want to continue? (y/n): ').lower()            
                if confirm[0] == 'y':
                    backup.backup(old_new_dict)
                    failed = renamer.re_name(old_new_dict, folder_name)
                    preview.success_msg(full_list, total_file, failed)
                else:
                    break

            elif selection == '4':
                serial = int(input('Enter Starting serial no: '))
                full_list, obj_list, total_file = renamer.load_files(extension, folder_name)
                old_new_dict = renamer.old_new_dict_maker(obj_list, total_file, serial = serial)
                preview.preview_printer(full_list, folder_name, old_new_dict, 'Serial No')
                confirm = input('Do you want to continue? (y/n): ').lower()            
                if confirm[0] == 'y':
                    backup.backup(old_new_dict)
                    failed = renamer.re_name(old_new_dict, folder_name)
                    preview.success_msg(full_list, total_file, failed)
                else:
                    break

            else:
                print('Invalid Item no')
            

        else:
            print('Invalid Item no')
            




