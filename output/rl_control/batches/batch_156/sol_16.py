def odd_Equivalent(s, k):
    # Convert the binary string to an integer
    num = int(s, 2)
    
    # Initialize the count of numbers with odd value
    odd_count = 0
    
    # Rotate the binary string k times
    for _ in range(k):
        num = ((num << 1) | (num >> (len(s) - 1))) & ((1 << len(s)) - 1)
    
    # Count the numbers with odd value
    for i in range(len(s)):
        if (num >> i) & 1:
            odd_count += 1
    
    return odd_count

# Test cases
assert odd_Equivalent("011001",6) == 3
assert odd_Equivalent("11011",5) == 4
assert odd_Equivalent("1010",4) == 2
