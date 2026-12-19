def find_Volume(base_length, base_width, height):
    """
    Calculate the volume of a triangular prism.

    Parameters:
    base_length (float): The length of the base of the triangle.
    base_width (float): The width of the base of the triangle.
    height (float): The height of the prism.

    Returns:
    float: The volume of the triangular prism.
    """
    # Calculate the area of the base triangle
    base_area = 0.5 * base_length * base_width
    # Calculate the volume of the prism
    volume = base_area * height
    return volume

# Check function to verify the correctness of the solution
def check_solution():
    assert find_Volume(10,8,6) == 240, "Test case 1 failed"
    assert find_Volume(3,2,2) == 6, "Test case 2 failed"
    assert find_Volume(1,2,1) == 1, "Test case 3 failed"
    print("All test cases passed!")

check_solution()
