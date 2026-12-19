def odd_Equivalent(s, n):
    length = len(s)
    # Convert the string to a list of integers for easy manipulation
    s_list = [int(char) for char in s]
    # Initialize the count of odd rotations
    odd_count = 0
    
    # Perform n rotations
    for _ in range(n):
        # Rotate the list to the right by one position
        s_list = s_list[-1:] + s_list[:-1]
        # Count the number of odd elements in the rotated list
        odd_count += sum(1 for bit in s_list if bit % 2 != 0)
    
    return odd_count
