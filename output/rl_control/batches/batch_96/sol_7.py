def find_Volume(base_length, base_width, height):
    # Calculate the area of the triangular base
    area_base = 0.5 * base_length * base_width
    
    # Calculate the volume of the prism
    volume = area_base * height
    
    return volume

# Test cases to verify the correctness of the function
assert find_Volume(10,8,6) == 240
assert find_Volume(3,2,2) == 6
assert find_Volume(1,2,1) == 1
