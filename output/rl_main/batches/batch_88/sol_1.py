def is_octagonal(n):
    # Calculate the nth octagonal number using the formula
    oct_num = 3*n*n - 2*n
    # Check if the calculated number matches the input number
    return oct_num == n
