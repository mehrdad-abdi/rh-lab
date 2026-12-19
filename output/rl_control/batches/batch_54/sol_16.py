def is_Diff(n):
    # Convert the number to a string to iterate over each digit
    num_str = str(n)
    # Calculate the sum of the digits at even positions
    even_sum = 0
    # Calculate the sum of the digits at odd positions
    odd_sum = 0
    for i in range(len(num_str)):
        if i % 2 == 0:
            even_sum += int(num_str[i])
        else:
            odd_sum += int(num_str[i])
    # Check if the difference between the sums of digits at even and odd positions is divisible by 11
    return (even_sum - odd_sum) % 11 == 0
