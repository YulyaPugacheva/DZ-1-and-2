import os

with open("recipes.txt", encoding="utf-8") as file:
    cook_book = {}
    for line in file:
        dish = line.strip()
        num_ingredients = int(file.readline().strip())
        ingredients = []
        for _ in range(num_ingredients):
            ingredient_info = file.readline().strip().split(" | ")
            quantity = int(ingredient_info[1]) 
            ingredients.append({
                "ingredient_name": ingredient_info[0],
                "quantity": quantity,
                "measure": ingredient_info[2]
            })
        cook_book[dish] = ingredients
        file.readline()  

def get_shop_list_by_dishes(dishes, person_count, cook_book):
    shop_list = {}
    for dish in dishes:
        if dish not in cook_book:
            continue 
        for ingredient in cook_book[dish]:
            ing_name = ingredient['ingredient_name']
            measure = ingredient['measure']
            quantity = ingredient['quantity'] * person_count 

            if ing_name in shop_list:
                shop_list[ing_name]['quantity'] += quantity
            else:
                shop_list[ing_name] = {'measure': measure, 'quantity': quantity}
    return shop_list

result = get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 2, cook_book)
print(result)