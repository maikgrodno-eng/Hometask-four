def fibonacci_generator():
    a, b = 0, 1

    while True:
        yield a
        a, b = b, a + b


while True:

    try:
        user_num = input("Введите количество чисел Фибоначчи для вывода или 'q' для выхода из программы: ")

        if user_num.lower() == "q":
            print("Выход из программы.")
            break

        num_count = int(user_num)

        if num_count <= 0:
            print("Пожалуйста, введите положительное число.")
            continue

        fib_gen = fibonacci_generator()

        print(f"Первые {num_count} чисел последовательности Фибоначчи:")

        for i in range(num_count):
            print(f"{next(fib_gen)}", end=" " if i < num_count - 1 else "\n")

    except ValueError:
        print("Ошибка: пожалуйста, введите целое число или 'q' для выхода.")
