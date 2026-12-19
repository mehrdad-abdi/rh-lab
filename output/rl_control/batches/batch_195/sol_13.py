def find_Volume(base_length, base_width, height):
    volume = 0.5 * base_length * base_width * height
    return volume

# Test cases
assert find_Volume(10,8,6) == 240
assert find_Volume(3,2,2) == 6
assert find_Volume(1,2,1) == 1
