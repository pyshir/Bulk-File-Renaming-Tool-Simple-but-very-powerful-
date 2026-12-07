import tools, csv
from datetime import datetime


def backup(old_new_dict): # old_new_dict = {key:value}
    name_dict = tools.path_to_name_dict(old_new_dict)
    date = datetime.today()
    date = datetime.strftime(date, '%d_%m_%Y_%H_%M_%p')
    file_name = date + '.csv'
    path = tools.backup_path_maker()/file_name
    fieldnames = ['Old File', 'New File']
    with open(path, 'w') as f:
        writer = csv.writer(f)
        writer.writerow(fieldnames)
        for i, j in name_dict.items():
            writer.writerow([i,j])