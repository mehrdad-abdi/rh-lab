def odd_Equivalent(s, n):
    """
    Find the number of numbers with an odd value when rotating a binary string the given number of times.
    """
    def rotate_string(s):
        """
        Rotate the binary string to the right by one position.
        """
        return s[-1] + s[:-1]

    odd_count = 0
    for _ in range(n):
        s = rotate_string(s)  # Rotate the string
        if int(s, 2) % 2 != 0:  # Check if the rotated string has an odd binary value
            odd_count += 1
    return odd_count
