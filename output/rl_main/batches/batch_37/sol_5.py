def is_octagonal(n):
    # Calculate the sum of the series 3n(n - 1)
    sum_series = 3 * n * (n - 1)
    # Check if the number is equal to the sum of the series
    return sum_series == n
