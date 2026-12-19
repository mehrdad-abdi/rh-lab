def is_octagonal(n):
    # Calculate the nth octagonal number using the formula: 3n^2 - 2n
    nth_octagonal = 3 * n**2 - 2 * n
    # Check if the calculated number is equal to the input number n
    return nth_octagonal == n
