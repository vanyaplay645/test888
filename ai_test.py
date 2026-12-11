def calculate_average(numbers):
    """
    Вычисляет среднее арифметическое списка чисел.
    
    Args:
        numbers: список (или итерируемый объект) чисел
    
    Returns:
        float: среднее арифметическое, или 0 если список пуст
    
    Raises:
        TypeError: если передан не итерируемый объект
    """
    if not numbers:
        return 0
    
    try:
        total = sum(numbers)
        count = len(numbers)
        return total / count
    except TypeError:
        raise TypeError("Все элементы должны быть числами")