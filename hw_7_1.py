import os


def check_dir(dir_path):
    if not os.path.isdir(dir_path):
        return False
    txt_files_list = [file_1 for file_1 in os.listdir(dir_path) if file_1.endswith('.txt') and os.path.isfile(os.path.join(dir_path, file_1))]
    if not txt_files_list:
        return
    return txt_files_list
    

def cheсk_path(path):
    if not os.path.exists(path):
        print("Файл не существует")
        return False
    if not os.path.isfile(path):
        print("Это не файл")
        return False
    if os.path.getsize(path) == 0:
        print("Файл пуст")
        return False
    return True


def text_merge(path_dir, file_count):
    txt_file_list = check_dir(path_dir)
    content_list = []
    
    for i, one_file in enumerate(txt_file_list):
        file_path = os.path.join(path_dir, one_file)
        with open(file_path) as file_use:
            content = file_use.readlines()
            j_list = []
            for i in content:
                i = i.strip()
                j_list.append(i)
            file_list = []
            file_list.extend([one_file])
            file_list.append(len(content))
            file_list.extend(j_list)
            content_list.append(file_list)

    sorted_list = sorted(content_list, key=lambda x: len(x), reverse=True)
    with open('new.txt', 'w', encoding='utf-8') as new_file:
        for j in sorted_list:
            for k in j:
                if not isinstance(k, int):
                    new_file.write(k + '\n')
                else:
                    new_file.write(str(k) + '\n')
                
    with open('new.txt') as file:
        answer = file.read()
    return answer
            

path_dir = '/folder/OOP/hw_7_1'

print(text_merge(path_dir, 3))