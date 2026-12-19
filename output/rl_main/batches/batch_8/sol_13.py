def odd_Equivalent(binary_str, times):
    # Determine the length of the binary string
    length = len(binary_str)
    
    # If the length of the string is 1, return 1 since there is only one number
    if length == 1:
        return 1
    
    # If the number of times is less than the length, return the length
    if times < length:
        return length
    
    # If the number of times is even, return 0 because even number of rotations will give the same number
    if times % 2 == 0:
        return 0
    
    # Calculate the number of times the string needs to be rotated to get an odd number
    rotations = (times // length) + (1 if times % length != 0 else 0)
    
    # If the length of the string is odd, the number of odd numbers is half of the number of rotations
    if length % 2 != 0:
        return rotations // 2
    
    # If the length of the string is even, the number of odd numbers is one less than half of the number of rotations
    return (rotations - 1) // 2
