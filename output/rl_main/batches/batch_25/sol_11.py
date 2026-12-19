def is_octagonal(n):
    # Check if n is a perfect square
    if n**0.5 == int(n**0.5):
        # Calculate the octagonal number
        return int(n**2 + 3*n) // 2
    else:
        return None
