def find_Volume(length, width, height):
    # The formula for the volume of a triangular prism is:
    # Volume = (1/2) * base_area * height
    base_area = 0.5 * length * width
    volume = base_area * height
    return volume

# Test cases
assert find_Volume(10,8,6) == 240
assert find_Volume(3,2,2) == 6
assert find_Volume(1,2,1) == 1
