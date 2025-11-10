class FileHandler:
    def __init__(self, filename):
        self.filename = filename

    def write(self, text):
        with open(self.filename, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        print(f"Текст записан в файл '{self.filename}'")

    def append(self, text):
        with open(self.filename, "a", encoding="utf-8") as f:
            f.write(text + "\n")
        print(f"Текст добавлен в файл '{self.filename}'")

    def read(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                content = f.read()
            return content
        except FileNotFoundError:
            return "Файл не найден"


file = FileHandler("example.txt")

while True:
    print("Возможные действия:\n1. Перезаписать файл\n2. Добавить строку в файл\n3. Прочитать содержимое файла\n4. Выход\n")
    choice = input("Выберите действие: ")
    match choice:
        case "1":
            text = input("Введите текст для заполнения файла: ")
            file.write(text)
        case "2":
            text = input("Введите строку для добавления в файл: ")
            file.append(text)
        case "3":
            print("Содержимое файла: \n")
            print(file.read())
        case "4":
            break
        case _:
            print("Ошибка: введите номер действия из предложенных")

