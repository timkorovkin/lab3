class Table:
    def __init__(self):
        self.rows = []

    def insert(self, record):
        self.rows.append(record)
        print(f"Запись добавлена: {record}")

    def select(self, condition=None):
        if condition is None:
            result = self.rows
        else: result = [row for row in self.rows if condition(row)]
        if result:
            print("Результаты выборки:")
            for row in result:
                print(row)
        else:
            print("Нет подходящих записей.")


table = Table()

table.insert({"id": 1, "name": "Иван", "age": 25})
table.insert({"id": 2, "name": "Мария", "age": 30})
table.insert({"id": 3, "name": "Пётр", "age": 25})

print("Все записи:")
table.select()

print("\nЗаписи с age=25:")
table.select(lambda row: row["age"] == 25)
