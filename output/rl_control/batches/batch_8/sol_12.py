def odd_Equivalent(s, num):
    """
    Find the number of numbers with an odd value when rotating a binary string the given number of times.
    
    Args:
    s (str): The binary string to rotate.
    num (int): The number of rotations to perform.
    
    Returns:
    int: The number of numbers with an odd value after the rotations.
    """
    # Convert the binary string to a list for easier manipulation
    binary_list = list(s)
    odd_count = 0
    
    # Iterate over the number of rotations
    for _ in range(num):
        # Rotate the list to the left by one position
        binary_list.insert(0, binary_list.pop())
        
        # Check if the number formed after rotation has an odd value
        if int(''.join(binary_list), 2) % 2 == 1:
            odd_count += 1
    
    return odd_count
