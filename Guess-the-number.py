import random

def guess_number():
    min_value = int(input("Введите минимальное число диапазона: "))
    max_value = int(input("Введите максимальное число диапазона: "))

    if min_value >= max_value:
        print("Минимальное число должно быть меньше максимального!")
        return

    number = random.randint(min_value, max_value)
    attempts = 0

    print(f"Я загадал число от {min_value} до {max_value}.")
    while True:
        try:
            user_guess = int(input("Попробуйте угадать: "))
            attempts += 1

            if user_guess > number:
                print("Меньше!")
            elif user_guess < number:
                print("Больше!")
            else:
                print(f"Правильно! Вы угадали число {number} за {attempts} попыток.")
                break

        except ValueError:
            print("Это не число. Попробуйте снова.")

if __name__ == "__main__":
    guess_number()
