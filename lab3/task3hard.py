class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} : {self.price} руб."


class Cart:
    def __init__(self):
        self.items = []

    def add_product(self, product, quantity=1):
        if quantity > 0:
            self.items.append((product, quantity))
            print(f"Добавлено: {product.name} x{quantity}")
        else: print("Количество должно быть больше нуля")

    def remove_product(self, product_name):
        for i, (product, quantity) in enumerate(self.items):
            if product.name == product_name:
                del self.items[i]
                print(f"Удалён товар: {product_name}")
                return
        print(f"Товар {product_name} не найден в корзине")

    def show_cart(self):
        if not self.items:
            print("Корзина пуста")
        else:
            print("Содержимое корзины:")
            for product, quantity in self.items:
                print(f"{product.name} x{quantity} : {product.price * quantity} руб.")

    def total_price(self):
        total = sum(product.price * quantity for product, quantity in self.items)
        return total


apple = Product("Яблоко", 50)
bread = Product("Хлеб", 30)
milk = Product("Молоко", 70)

cart = Cart()

cart.add_product(apple, 3)
cart.add_product(bread, 2)
cart.add_product(milk, 1)

cart.show_cart()

print(f"Итого: {cart.total_price()} руб.")

cart.remove_product("Хлеб")
cart.show_cart()
print(f"Итого: {cart.total_price()} руб.")
