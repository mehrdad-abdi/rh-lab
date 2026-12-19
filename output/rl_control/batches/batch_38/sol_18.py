def is_Diff(number):
    """
    Check if the given number is divisible by 11.

    Args:
    number (int): The number to check.

    Returns:
    bool: True if the number is divisible by 11, False otherwise.
    """
    sum1 = 0
    sum2 = 0
    for i in range(1, len(str(number)) + 1):
        if i % 2 == 1:
            sum1 += int(str(number)[i-1])
        else:
            sum2 += int(str(number)[i-1])
    return (sum1 - sum2) % 11 == 0
