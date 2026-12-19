def is_octagonal(n):
    """
    Calculate the nth octagonal number.
    
    An octagonal number is given by the formula: n * (3n - 2)
    
    :param n: The position in the sequence of octagonal numbers.
    :return: The nth octagonal number.
    """
    return n * (3 * n - 2)

# Check function with provided data points
def check():
    assert is_octagonal(5) == 65
    assert is_octagonal(10) == 280
    assert is_octagonal(15) == 645
    print("All tests passed!")

check()
