def divide(a, b):
    """
    Делит одно число на другое

    :param a: Делимое
    :type a: int or float
    :param b: Делитель
    :type b: int or float
    :return: Результат деления a на b
    :rtype: float
    :raises TypeError: Если a или b не являются числами
    :raises ZeroDivisionError: Если b равно нулю
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Аргументы должны быть числами")
    if b == 0:
        raise ZeroDivisionError("Делить на ноль нельзя")
    return a / b

def square_root(x):
    """
    Вычисляет квадратный корень числа

    :param x: Неотрицательное число
    :type x: int or float
    :return: Квадратный корень из x
    :rtype: float
    :raises TypeError: Если x не является числом
    :raises ValueError: Если x отрицательное
    """
    if not isinstance(x, (int, float)):
        raise TypeError("Аргумент должен быть числом")
    if x < 0:
        raise ValueError("Нельзя извлечь корень из отрицательного числа")
    return x ** 0.5


def average(numbers):
    """
    Вычисляет среднее арифметическое списка чисел

    :param numbers: Список чисел
    :type numbers: list
    :return: Среднее арифметическое элементов списка
    :rtype: float
    :raises ValueError: Если список пуст
    """
    if len(numbers) == 0:
        raise ValueError("Список не должен быть пустым")
    return sum(numbers) / len(numbers)
