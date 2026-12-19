def odd_Equivalent(binary_str, rotations):
    # Generate all possible rotations
    rotations = binary_str * (rotations // len(binary_str)) + binary_str[:rotations % len(binary_str)]
    # Count the number of rotations that result in an odd number of '1's
    odd_count = sum(1 for bit in rotations if bit == '1')
    return odd_count
