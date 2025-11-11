from abc import ABC, abstractmethod


class Animal(ABC):

    @abstractmethod
    def speak(self):
        pass


class Dog(Animal):

    def speak(self):
        return "Гав!"


class Cat(Animal):

    def speak(self):
        return "Мяу!"


class AnimalFactory:

    def create_animal(self, animal_type):

        animal_type = animal_type.lower().strip()

        if animal_type == "dog":
            return Dog()

        elif animal_type == "cat":
            return Cat()

        else:
            raise ValueError(f"Неизвестное животное: {animal_type}. Поддерживается только собака - 'dog' и кот - 'cat'")


some_animal = AnimalFactory()

dog = some_animal.create_animal("Dog")

print(f"Собака говорит: {dog.speak()}")

cat = some_animal.create_animal("cAt")

print(f"Кот говорит: {cat.speak()}")

try:
    unknown_animal = some_animal.create_animal("bird")

except ValueError as e:

    print(f"Ошибка: {e}")
