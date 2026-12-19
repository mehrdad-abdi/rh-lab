def odd_Equivalent(binary_string, rotations):
    # Convert the binary string to an integer
    binary_int = int(binary_string, 2)
    
    # Calculate the number of rotations that result in an odd value
    odd_count = binary_int % 2
    
    # Since the string length is the number of rotations needed for the number to repeat itself
    # The number of even rotations (i.e., rotations that result in an even value)
    even_count = binary_int // 2
    
    # The total number of numbers with an odd value is the sum of odd and even rotations
    total_odd_numbers = odd_count + even_count
    
    return total_odd_numbers

# Check function with provided data points
assert odd_Equivalent("011001", 6) == 3
assert odd_Equivalent("11011", 5) == 4
assert odd_Equivalent("1010", 4) == 2
