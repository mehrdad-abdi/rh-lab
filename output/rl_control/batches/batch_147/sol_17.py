def find_Volume(base, height, depth):
    # Calculate the area of the triangular base
    triangle_area = (base * height) / 2
    # Calculate the volume of the triangular prism
    volume = triangle_area * depth
    return volume

# Test cases to verify the correctness of the function
assert find_Volume(10,8,6) == 240
assert find_Volume(3,2,2) == 6
assert find_Volume(1,2,1) == 1
