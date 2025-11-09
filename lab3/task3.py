class BankAccount:
    def __init__(self, balance=0):
        self.__balance = balance

    def replenishment(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Счёт пополнен на {amount} руб. Баланс: {self.__balance} руб.")
        else:
            print("Ошибка: сумма пополнения должна быть положительной.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Снято {amount} руб. Остаток: {self.__balance} руб.")
        else:
            print("Ошибка: недостаточно средств или неверная сумма.")

    def get_balance(self):
        return self.__balance

account = BankAccount()
while True:
    print("Возможные действия:\n1. Пополнить счёт\n2. Снять деньги со счёта\n3. Узнать текущий баланс\n4. Выход\n")
    choice = input("Выберите действие: ")
    match choice:
        case "1":
            amount = round(float(input("Введите сумму для пополнения: ")), 2)
            account.replenishment(amount)
        case "2":
            amount = round(float(input("Введите сумму для снятия: ")), 2)
            account.withdraw(amount)
        case "3":
            print(f"Текущий баланс: {account.get_balance()}")
        case "4":
            break
        case _:
            print("Ошибка: введите номер действия из предложенных")

