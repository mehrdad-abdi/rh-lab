def bell_number(n):
    """
    Find the number of ways to partition a set of Bell numbers.

    Args:
    n (int): The number of sets to partition.

    Returns:
    int: The number of ways to partition the set.
    """
    bell = [0] * (n + 1)
    bell[0] = 1

    for i in range(1, n + 1):
        bell[i] = sum(bell[j - 1] for j in range(1, i + 1))

    return bell[n]
