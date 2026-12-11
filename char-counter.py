def char_count(count_me: str) -> int:
    """
    Возвращает количество символов в строке.
    
    Args:
        count_me: строка для подсчёта символов
    
    Returns:
        int: количество символов
    
    Raises:
        TypeError: если передан не строковый аргумент
    """
    if not isinstance(count_me, str):
        raise TypeError(f"Ожидается str, получено {type(count_me).__name__}")
    
    return len(count_me)
