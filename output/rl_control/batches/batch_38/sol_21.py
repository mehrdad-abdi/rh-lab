def is_Diff(n):
    # Convert the number to string to easily iterate over each digit
    str_num = str(n)
    
    # Calculate the sum of digits at even positions (0-indexed)
    sum_even = sum(int(digit) for index, digit in enumerate(str_num) if index % 2 == 0)
    
    # Calculate the sum of digits at odd positions
    sum_odd = sum(int(digit) for index, digit in enumerate(str_num) if index % 2 != 0)
    
    # Check if the difference between the sums is divisible by 11
    return (sum_even - sum_odd) % 11 == 0
