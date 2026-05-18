#1
def func(num1: float, num2: float) -> float:
    """Умножает два числа и возвращает результат.
    Args:
        num1 (float): первое число.
        num2 (float): второе число.
    Returns:
        float: произведение num1 и num2."""
    return num1 * num2

#2
def user(name: str) -> str:
    """Возвращает строку прощания с указанным именем.
    Args:
        name (str): имя пользователя.
    Returns:
        str: строка вида 'bye, [name]'."""
    return f'bye, {name}'

#3
def get_num(num: int | float) -> str:
    """Преобразует число в строку.
    Args:
        num (int | float): число для преобразования.
    Returns:
        str: строковое представление числа."""
    return str(num)

#4
def check(lst: list[int | float]) -> float:
    """Суммирует все положительные числа в списке.
    Args:
        lst (list[int | float]): список чисел.
    Returns:
        float: сумма всех положительных чисел в списке. Если список пуст или положительных чисел нет, возвращает 0."""
    total = 0
    for el in lst:
        if el > 0:
            total += el
    return total
