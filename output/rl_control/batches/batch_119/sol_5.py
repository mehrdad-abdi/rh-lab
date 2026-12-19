def find_Volume(base, height, slant_height):
    """
    Calculate the volume of a triangular prism.

    Args:
    base (float): The length of the base of the triangular prism.
    height (float): The height of the triangular prism.
    slant_height (float): The slant height of the triangular prism.

    Returns:
    float: The volume of the triangular prism.
    """
    # Calculate the area of the triangular base
    base_area = 0.5 * base * height
    
    # Calculate the volume of the triangular prism
    volume = base_area * slant_height
    return volume

# Check function to verify the correctness of the solution
def check_volume():
    assert find_Volume(10,8,6) == 240
    assert find_Volume(3,2,2) == 6
    assert find_Volume(1,2,1) == 1
    print("All test cases passed!")

# Run the check function
check_volume()
