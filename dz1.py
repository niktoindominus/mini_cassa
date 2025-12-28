products = [
    {"name": "apple",
     "price": 100,
     "count": 4},
    {"name": "melon",
     "price": 500,
     "count": 3},
    {"name": "coffe",
     "price": 50,
     "count": 7},
]
def find_product(name):
    for i in products:
        if i["name"] == name:
            print("Товар найден. \nНазвание:", i["name"], "\nЦена:", i["price"])
            return
        else:
            print("Товар ненайден.")
            return

def show_products():
    for i in products:
        print(i["name"]," - " ,{i["price"]}, "тг", i["count"], "шт =",i["count"] * i["price"])
    return

while True:
    choise = int(input("Введите 1 если хотите найти определенный продукт, 2 если вы хотите увидеть весь список и 0 для выхода: "))

    if choise == 1:
        product = input("Введите название продукта: ").lower()
        find_product(product)
    elif choise == 2:
        show_products()
    elif choise == 0:
        print("Выход...")
        break
    else:
        print("Ошибка ввода.")