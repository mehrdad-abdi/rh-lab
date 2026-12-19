def find_Volume(base_length, base_width, height):
    # Calculate the area of the triangular base
    area_of_base = (base_length * base_width) / 2
    
    # Calculate the volume of the triangular prism
    volume = area_of_base * height
    
    return volume

# Test cases
assert find_Volume(10,8,6) == 240
assert find_Volume(3,2,2) == 6
assert find_Volume(1,2,1) == 1
