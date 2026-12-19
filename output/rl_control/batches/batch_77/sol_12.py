def is_Diff(n):
    # Convert the number to a string to easily iterate over each digit
    str_n = str(n)
    # Calculate the sum of digits at even indices and odd indices
    sum_even = sum(int(str_n[i]) for i in range(0, len(str_n), 2))
    sum_odd = sum(int(str_n[i]) for i in range(1, len(str_n), 2))
    # Check if the difference between the sums of even and odd indices is divisible by 11
    return (sum_even - sum_odd) % 11 == 0
