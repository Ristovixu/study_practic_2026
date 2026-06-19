"""Тема 1.3: деление 100 на введенное число с обработкой ошибок."""


try:
    number = float(input())
    print("Результат:", 100 / number)
except ValueError:
    print("Ошибка: не число!")
except ZeroDivisionError:
    print("Ошибка: делить на ноль нельзя!")
