import glob, csv, os, tools
from datetime import datetime
from pathlib import Path

def load_files(finder, folder_name): # finder = '.jpg'/'.png'/'*'(all), folder_name: 'images'
    try:
        path = Path('Main_folder').absolute()/'Bulk_File_Renaming_Tool'/folder_name
        full_list = glob.glob(str(path/finder))
        obj_list = glob.iglob(str(path/finder))
        total_file = glob.glob(str(path/'*'))
        return full_list, obj_list, total_file
    except FileNotFoundError:
        print('Invalid folder name')

def old_new_dict_maker(obj_list, total_file, prefix = None, suffix = None, serial = None): # obj_list = generator obj for {old:new}, , total_file = all file in list []
    old_new_dict = {}
    counter = 1
    for i in obj_list:
        p = Path(i)
        name = p.stem
        extension = p.suffix
        parent = p.parent

        if prefix == None and suffix == None and serial == None:
            prefix = 'image_'
            suffix = counter
            new_i = str(parent) + '/' + prefix + str(suffix).zfill(5) + str(extension)            
            if new_i in total_file:
                new_i = str(parent) + '/' + prefix + str(suffix).zfill(5) + '_duplicate_name' + str(extension)
                counter += 1
                suffix = None
                prefix = None
            else:
                counter += 1
                suffix = None
                prefix = None

        elif prefix is not None and suffix == None and serial == None:
            prefix = prefix
            suffix = name
            new_i = str(parent) + '/' + prefix + suffix + str(extension)
            if new_i in total_file:
                new_i = str(parent) + '/' + prefix + suffix + '_duplicate_name' + str(extension)
                suffix = None
            else:
                suffix = None

        elif prefix == None and suffix is not None and serial == None:
            prefix = name
            suffix = suffix
            new_i = str(parent) + '/' + prefix + suffix + str(extension)
            if new_i in total_file:
                new_i = str(parent) + '/' + prefix + suffix + '_duplicate_name' + str(extension)
                prefix = None
            else:
                prefix = None

        elif serial is not None and suffix == None and prefix == None:
            prefix = name + '_'
            suffix = serial
            new_i = str(parent)+'/'+prefix+str(suffix).zfill(5)+str(extension)
            if new_i in total_file:
                new_i = str(parent)+'/'+prefix+str(suffix).zfill(5)+ '_duplicate_name' +str(extension)
                suffix = None
                prefix = None
                serial += 1
            else:
                suffix = None
                prefix = None
                serial += 1

        old_new_dict[i] = new_i

    return old_new_dict

def re_name(old_new_dict, folder_name):
    path = tools.project_path()/folder_name
    failed = []
    for i, j in old_new_dict.items():
        src = path/i
        dst = path/j
        try:
            os.rename(src, dst)
        except:
            failed.append(i)
            continue
    print('Successfully Renamed')
    return failed

