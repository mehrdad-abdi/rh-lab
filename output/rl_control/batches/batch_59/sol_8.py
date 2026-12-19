def bell_number(n):
    """
    Calculate the number of ways to partition a set of Bell numbers.
    
    Args:
    n (int): The index of the Bell number to calculate.
    
    Returns:
    int: The Bell number at index n.
    """
    # Base case for Bell numbers
    if n == 0:
        return 1
    # Initialize the array to store Bell numbers
    bell = [0] * (n + 1)
    bell[0] = 1  # There is one way to partition a set of 0 elements
    # Calculate Bell numbers using the recursive relation
    for i in range(1, n + 1):
        for j in range(i):
            bell[i] += bell[j] * bell[i - j - 1]
    return bell[n]
