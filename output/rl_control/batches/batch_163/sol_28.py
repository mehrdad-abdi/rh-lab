def find_Volume(base_length, base_width, height):
    # Calculate the area of the triangular base
    base_area = 0.5 * base_length * base_width
    
    # Calculate the volume of the triangular prism
    volume = base_area * height
    return volume

# Check function to verify the correctness of the solution
def check_solution():
    assert find_Volume(10, 8, 6) == 240
    assert find_Volume(3, 2, 2) == 6
    assert find_Volume(1, 2, 1) == 1
    print("All tests passed!")

# Run the check function
check_solution()
