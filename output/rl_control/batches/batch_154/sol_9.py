def find_Volume(base, height, depth):
    # Calculate the area of the triangular base
    base_area = 0.5 * base * height
    # Calculate the volume of the prism
    volume = base_area * depth
    return volume

# Test cases
assert find_Volume(10,8,6) == 240
assert find_Volume(3,2,2) == 6
assert find_Volume(1,2,1) == 1
