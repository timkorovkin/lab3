class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} издаёт звук"


class Dog(Animal):
    def speak(self):
        return f"{self.name} говорит Гав!"



animal = Animal("Животное")
print(animal.speak())

dog = Dog("Шарик")
print(dog.speak())
