def find_Volume(length, width, height):
    base_area = length * width
    volume = base_area * height
    return volume

# Test cases
assert find_Volume(10,8,6) == 240
assert find_Volume(3,2,2) == 6
assert find_Volume(1,2,1) == 1
