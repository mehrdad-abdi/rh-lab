def odd_Equivalent(binary_str, rotations):
    """
    Rotate a binary string to the left by 'rotations' positions and count how many
    of the rotated strings have an odd value.
    
    Parameters:
    binary_str (str): The input binary string.
    rotations (int): The number of left rotations to perform.
    
    Returns:
    int: The count of rotated strings with an odd value.
    """
    # Function to convert binary string to integer
    def binary_to_int(bin_str):
        return int(bin_str, 2)
    
    # Function to rotate binary string to the left
    def rotate_left(bin_str, rotations):
        return bin_str[rotations:] + bin_str[:rotations]
    
    # Count of rotated strings with odd values
    odd_count = 0
    
    # Perform the rotations and check for odd values
    for _ in range(rotations):
        rotated_str = rotate_left(binary_str, 1)
        if binary_to_int(rotated_str) % 2 == 1:
            odd_count += 1
    
    return odd_count
