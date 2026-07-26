import json
from datetime import datetime

try:
    with open("shopping_data.txt", "r") as file1:
        lst = json.load(file1)
except (FileNotFoundError, json.JSONDecodeError):
        lst = {}
choice = 0
while choice != 4:
    print("1. Add to list")
    print("2. Viwe list")
    print("3. Clear list")
    print("4. Exit")
    choice = int(input())
    if choice == 1:
        print("Add item")
        itm = input()
        print("Price")
        price = input()
        print("Shop")
        shop = input()

        date_stamp1 = datetime.now().strftime("%Y/%m/%d")

        if itm not in lst:
            lst[itm] = {}

        lst[itm][shop] = {
            "price": price,
            "date": date_stamp1
        }
        print("item saved")

        with open("shopping_data.txt", "w") as file1:
            json.dump(lst, file1, indent=4)
    elif choice == 2:
        print("\n===SHOPPING LIST===")
        if not lst:
            print("Shopping list is empty.")
        else:
            for item_lst, store_d in lst.items():
                print(f"\nItem: {item_lst.capitalize()}")
                for store_n, details in store_d.items():
                    print(f"    {store_n.upper()} | Price: ${details['price']} | Date: {details['date']}") 
        print("==================")
       #  print(lst)
    elif choice == 3:
        lst.clear()
        with open("shopping_data,txt", "w") as file1:
            json.dump(lst, file1, indent=4)
        print("list cleared")
