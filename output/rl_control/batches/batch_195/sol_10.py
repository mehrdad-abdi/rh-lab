def find_Volume(base, height, length):
    # Calculate the area of the triangular base
    area_base = 0.5 * base * height
    # Calculate the volume of the prism
    volume = area_base * length
    return volume

# Test cases
assert find_Volume(10,8,6) == 240
assert find_Volume(3,2,2) == 6
assert find_Volume(1,2,1) == 1
