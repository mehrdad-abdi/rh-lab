def is_octagonal(n):
    # Formula to calculate the nth octagonal number
    octagonal_number = 3 * n * n - 2
    # Check if the calculated number is a perfect square
    square_root = int(octagonal_number ** 0.5)
    return square_root * square_root == octagonal_number
