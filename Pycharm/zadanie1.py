n = int(input("Введите возраст (натуральное число > 100): "))
if n <= 100:
    print("Ошибка: Число должно быть больше 100.")
else:
    last_digit = n % 10
    last_two_digits = n % 100
    if 11 <= last_two_digits <= 19:
        word = "лет"
    elif last_digit == 1:
        word = "год"
    elif 2 <= last_digit <= 4:
        word = "года"
    else:
        word = "лет"
    print(f"Мне {n} {word}")