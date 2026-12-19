def is_Diff(n):
    """
    Check if the given number n is divisible by 11.
    
    Args:
    n (int): The number to check.
    
    Returns:
    bool: True if n is divisible by 11, False otherwise.
    """
    str_n = str(n)
    odd_sum = sum(int(str_n[i]) for i in range(0, len(str_n), 2))
    even_sum = sum(int(str_n[i]) for i in range(1, len(str_n), 2))
    return abs(odd_sum - even_sum) % 11 == 0
