def odd_Equivalent(bin_str, times):
    result = 0
    for i in range(times):
        num = int(bin_str, 2)  # Convert binary string to integer
        num = num % 2  # Take modulus with 2 to get the least significant bit
        bin_str = str(num) + bin_str[:-1]  # Rotate the binary string
        if int(bin_str, 2) % 2 != 0:  # Check if the new number is odd
            result += 1
    return result
