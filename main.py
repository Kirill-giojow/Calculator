# Сложение двух чисел
def add(a, b):
    return a + b

# Вычитание двух чисел
def subtract(a, b):
    return a - b

# Умножение двух чисел
def multiply(a, b):
    return a * b

# Деление двух чисел
def divide(a, b):
    if b == 0:
        raise ValueError("Деление на ноль невозможно!")
    return a / b

# Вычисление среднего арифметического
def average(numbers):
    if not numbers:
        raise ValueError("Список чисел пуст!")
    return sum(numbers) / len(numbers)

# Ввод двух чисел
def input_numbers():
    a = float(input("Введите первое число для вычисления: "))
    b = float(input("Введите второе число: "))
    return a, b

# Вывод главного меню
def show_menu():
    print("\nКонсольный калькулятор на Python")
    print("1. Сложение")
    print("2. Вычитание")
    print("3. Умножение")
    print("4. Деление")
    print("5. Среднее арифметическое")
    print("6. Справка")
    print("0. Выход")

# Основная функция программы
def main():
    while True:
        show_menu()

        choice = input("Выберите пункт меню: ")

        if choice == "0":
            print("Работа программы завершена.")
            break

        try:
            if choice in ("1", "2", "3", "4"):
                a, b = input_numbers()

                if choice == "1":
                    result = add(a, b)
                elif choice == "2":
                    result = subtract(a, b)
                elif choice == "3":
                    result = multiply(a, b)
                else:
                    result = divide(a, b)

                print("Результат:", result)

            elif choice == "5":
                text = input("Введите числа через пробел: ")
                numbers = [float(x) for x in text.split()]
                result = average(numbers)
                print("Среднее арифметическое:", result)

            elif choice == "6":
                print("Выберите нужную операцию от 1 до 5.")
                print("Для выхода из программы введите 0.")
            else:
                print("Ошибка: введите число от 0 до 6.")

        except ValueError as error:
            print("Ошибка:", error)

if __name__ == "__main__":
    main()