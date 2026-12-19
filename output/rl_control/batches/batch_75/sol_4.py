def count_divisors(num):
    """
    Check if the count of divisors of a given number is even.

    :param num: int - The number to check.
    :return: bool - True if the count of divisors is even, False otherwise.
    """
    if num < 2:
        return False
    count = 0
    for i in range(1, int(num**0.5) + 1):
        if num % i == 0:
            count += 1
            if i != num // i:
                count += 1
    return count % 2 == 0
