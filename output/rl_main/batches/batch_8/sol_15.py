def odd_Equivalent(bin_str, times):
    # Create a set of all rotations
    rotations = {bin_str[i:] + bin_str[:i] for i in range(len(bin_str))}
    
    # Count the number of rotations with an odd number of 1s
    odd_count = sum(bin_str.count('1') % 2 == 1 for bin_str in rotations)
    
    return odd_count
