import os, pprint


def chek_path(path):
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
    

def read_file(file_path):
    chek_path(file_path)
    cook_book = {}
    with open(file_path) as file_recipes:
        while True:
            dish = file_recipes.readline().strip()
            if not dish:
                break
            number_ing = int(file_recipes.readline().strip())
            ing_list = []
            for i in range(number_ing):
                ing = file_recipes.readline().strip().split('|')
                ingredient_dict = {
                    'ingredient_name': ing[0],
                    'quantity': ing[1],
                    'measure': ing[2]
                }
                ing_list.append(ingredient_dict)
            cook_book[dish] = ing_list
            file_recipes.readline()
    return cook_book
   

def get_shop_list_by_dishes(dishes, person_count):
    cook_book = read_file(file_path)
    shop_list = {}
    for dish in dishes:
        if dish not in cook_book:
            continue
        for ingredients in cook_book[dish]:
            ing = ingredients['ingredient_name']
            if ing in shop_list:
                shop_list[ing]['quantity'] += int(ingredients['quantity']) * person_count
            else:
                shop_list[ing] = {'measure': ingredients['measure'], 'quantity': int(ingredients['quantity']) * person_count}
    return print(shop_list)
        
   
file_path = '/folder/OOP/recipes.txt'   

get_shop_list_by_dishes(['Омлет', 'Фахитос'], 3)

            
            
        
        

