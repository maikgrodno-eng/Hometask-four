def cyclic_123_generator(sequence):
    index = 0

    while True:
        yield sequence[index]
        index = (index + 1) % len(sequence)


sequence_save = [4, 3, 2, 1, 0]

some_sequence = cyclic_123_generator(sequence_save)

while True:

    try:
        user_num = input("Введите количество чисел последовательности для вывода или q' для выхода из программы: ")

        if user_num.lower() == "q":
            print("Выход из программы.")
            break

        user_num = int(user_num)

        if user_num <= 0:

            print("Пожалуйста, введите положительное число.")

        elif user_num > 0:

            print(f"Первые {user_num} чисел циклической последовательности {sequence_save} :")

            for num in range(user_num):
                print(f"{next(some_sequence)}", end=" " if num < user_num - 1 else "\n")

    except ValueError:

        print("Ошибка: пожалуйста, введите целое число.")
