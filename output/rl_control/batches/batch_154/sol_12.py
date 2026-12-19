import math

def find_Volume(base_length, base_width, height):
    """
    Calculate the volume of a triangular prism.
    
    Parameters:
    base_length (float): The length of the base of the triangular prism.
    base_width (float): The width of the base of the triangular prism.
    height (float): The height of the prism.
    
    Returns:
    float: The volume of the triangular prism.
    """
    area_of_triangle = 0.5 * base_length * base_width
    volume = area_of_triangle * height
    return volume

# Check function to verify the correctness of the solution
def check_volume():
    assert math.isclose(find_Volume(10, 8, 6), 240, rel_tol=1e-9), "Test case 1 failed"
    assert math.isclose(find_Volume(3, 2, 2), 6, rel_tol=1e-9), "Test case 2 failed"
    assert math.isclose(find_Volume(1, 2, 1), 1, rel_tol=1e-9), "Test case 3 failed"
    print("All test cases passed!")

check_volume()
