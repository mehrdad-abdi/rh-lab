def odd_Equivalent(binary, times):
    # Generate all possible rotations
    rotations = [binary[i:] + binary[:i] for i in range(len(binary))]
    # Count numbers with odd values after rotations
    odd_count = sum(int(num, 2) % 2 for num in rotations)
    return odd_count
