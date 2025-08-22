import math
import random


try:
    num1 = float(input("Введіть перше число: "))
    num2 = float(input("Введіть друге число: "))
    result = num1 / num2
    print("Результат ділення:", result)
except ValueError:
    print("Помилка: введене значення не є числом.")
except ZeroDivisionError:
    print("Помилка: ділення на нуль.")
finally:
    print("Операцію завершено.")

print("-" * 40)


lst = [10, 20, 30, 40, 50]
try:
    idx = int(input("Введіть індекс елемента: "))
    print("Елемент за індексом:", lst[idx])
except ValueError:
    print("Помилка: індекс має бути числом.")
except IndexError:
    print("Помилка: індекс виходить за межі списку.")
finally:
    print("Операцію завершено.")

print("-" * 40)

try:
    sales_input = input("Введіть дані про продажі через пробіл: ")
    sales = [float(x) for x in sales_input.split()]
    total = sum(sales)
    print("Загальна сума продажів:", total)
except ValueError:
    print("Помилка: некоректне введення.")
finally:
    print("Обробку завершено.")

print("-" * 40)

try:
    num = float(input("Введіть число для обчислення квадратного кореня: "))
    if num < 0:
        raise Exception("Не можна обчислити квадратний корінь від'ємного числа")
    print("Квадратний корінь:", math.sqrt(num))
except ValueError:
    print("Помилка: введене значення не є числом.")
except Exception as e:
    print("Помилка:", e)
finally:
    print("Обчислення завершено.")

print("-" * 40)

try:
    product_input = input("Введіть дані про товар (назва, ціна, кількість): ")
    name, price, qty = [x.strip() for x in product_input.split(",")]
    price = float(price)
    qty = int(qty)
    print(f"Товар: {name}, Ціна: {price}, Кількість: {qty}")
except ValueError:
    print("Помилка: некоректна ціна або кількість.")
finally:
    print("Парсинг завершено.")

print("-" * 40)

def connect_to_server():
    if random.choice([True, False]):
        return "Підключення успішне!"
    else:
        raise ConnectionError("Помилка підключення")

try:
    msg = connect_to_server()
    print(msg)
except ConnectionError:
    print("Не вдалося підключитися до сервера.")
finally:
    print("Спробу завершено.")