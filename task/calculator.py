from abc import ABC, abstractmethod


class CalculatorStrategy(ABC):

    @abstractmethod
    def execute(self, some_value_one: float, some_value_two: float):
        pass


class Addition(CalculatorStrategy):

    def execute(self, some_value_one: float, some_value_two: float):
        return some_value_one + some_value_two

    def __str__(self):
        return f"сложение чисел a + b"


class Subtraction(CalculatorStrategy):

    def execute(self, some_value_one: float, some_value_two: float):
        return some_value_one - some_value_two

    def __str__(self):
        return "вычитание чисел a - b"


class Multiplication(CalculatorStrategy):

    def execute(self, some_value_one: float, some_value_two: float):
        return some_value_one * some_value_two

    def __str__(self):
        return "умножение чисел a * b"


class Division(CalculatorStrategy):

    def execute(self, some_value_one: float, some_value_two: float):
        if some_value_two == 0:
            raise ValueError("Деление на ноль невозможно")

        return some_value_one / some_value_two

    def __str__(self):
        return "Деление чисел a / b"


class Calculator:

    def __init__(self, strategy: CalculatorStrategy = None):
        self._strategy = strategy

    def set_strategy(self, strategy: CalculatorStrategy):
        self._strategy = strategy

    def calculate(self, some_value_one: float, some_value_two: float):
        if self._strategy is None:
            raise ValueError("Данная операция не поддерживается")

        return self._strategy.execute(some_value_one, some_value_two)

    def get_current_strategy(self):
        return str(self._strategy) if self._strategy else "Стратегия не установлена"


calculator = Calculator()

addition = Addition()

subtraction = Subtraction()

multiplication = Multiplication()

division = Division()

while True:

    try:
        some_value_one = float(input("Для выполнения операции введите число a = "))

        some_value_two = float(input("Для выполнения операции введите число b = "))

        break

    except ValueError:

        print("Ошибка: введите число!")

while True:

    user_operation = (input(
        "Для выполнения операций 'сложение', 'вычитание', 'умножение', 'деление' чисел введите номер операции: \n сложения - '1'\n вычитание - '2'\n умножение - '3'\n деление - '4'\n Введите номер операции : "))

    if user_operation.isdigit() and 1 <= int(user_operation) <= 4:

        user_operation = int(user_operation)
        break

    else:
        print('Вы ввели некорректное значение. Попробуйте снова.')

if user_operation == 1:

    calculator.set_strategy(addition)

    result = calculator.calculate(some_value_one, some_value_two)

    print(f"{calculator.get_current_strategy()}: {some_value_one} + {some_value_two} = {result}")

elif user_operation == 2:

    calculator.set_strategy(subtraction)

    result = calculator.calculate(some_value_one, some_value_two)

    print(f"{calculator.get_current_strategy()}: {some_value_one} - {some_value_two} = {result}")

elif user_operation == 3:

    calculator.set_strategy(multiplication)

    result = calculator.calculate(some_value_one, some_value_two)

    print(f"{calculator.get_current_strategy()}: {some_value_one} * {some_value_two} = {result}")

elif user_operation == 4:

    calculator.set_strategy(division)

    try:

        result = calculator.calculate(some_value_one, some_value_two)

        print(f"{calculator.get_current_strategy()}: {some_value_one} / {some_value_two} = {result}")

    except ValueError as e:

        print(f"Ошибка при делении: {e}")

while True:
    user_change = input(
        "\nВведите '1' для выполнения всех операций со списком чисел:\n [(15, 3), (8, 2), (20, 4), (2, 3), (18, 3), (7.2, 9), (8, 6),(3, 0)] \nВведите 'q' для выхода из программы \nВаш выбор : ")

    if user_change == "1":

        print("\nДемонстрация смены стратегий:")

        some_numbers = [(15, 3), (8, 2), (20, 4), (2, 3), (18, 3), (7.2, 9), (8, 6), (3, 0)]

        strategies = [addition, subtraction, multiplication, division]

        for i, (some_value_one, some_value_two) in enumerate(some_numbers):

            strategy = strategies[i % len(strategies)]

            calculator.set_strategy(strategy)

            try:

                result = calculator.calculate(some_value_one, some_value_two)

                print(
                    f"Если a = {some_value_one}, b = {some_value_two}, то {calculator.get_current_strategy()} = {result}")

            except ValueError as e:

                print(f"{calculator.get_current_strategy()}= ОШИБКА. {e}, b = {some_value_two}")

        break

    elif user_change == "q":
        break

    else:
        print("Вы ввели некорректное значение")

print("\nПрограмма завершена!")
