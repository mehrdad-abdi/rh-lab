def next_Perfect_Square(num):
    """
    Find the next perfect square greater than the given number.

    Args:
    num (int): The number to find the next perfect square for.

    Returns:
    int: The next perfect square greater than num.
    """
    # Calculate the square root of the given number
    root = int(num ** 0.5)
    # If the square of the root is equal to the given number, increment the root by 1
    if root * root == num:
        root += 1
    # Return the square of the new root
    return root * root

# Test the function with provided examples
assert next_Perfect_Square(35) == 36
assert next_Perfect_Square(6) == 9
assert next_Perfect_Square(9) == 16
