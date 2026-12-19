def odd_Equivalent(s, k):
    """
    Given a binary string s and an integer k, return the number of numbers that have an odd value when rotated k times.

    Parameters:
    - s (str): The binary string.
    - k (int): The number of rotations to perform.

    Returns:
    - int: The count of numbers with an odd value after rotation.
    """
    # Initialize the count of odd numbers
    count = 0
    # Loop through each possible rotation
    for _ in range(k):
        # Rotate the string by moving the first character to the end
        s = s[1:] + s[0]
        # Check if the resulting string has an odd number of '1's
        if s.count('1') % 2 != 0:
            count += 1
    return count
