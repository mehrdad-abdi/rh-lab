def find_Volume(base, height, prism_height):
    """
    Calculate the volume of a triangular prism.

    Args:
    base (float): The length of the base of the triangular prism.
    height (float): The height of the triangular prism.
    prism_height (float): The height of the prism.

    Returns:
    float: The volume of the triangular prism.
    """
    area_of_triangle = 0.5 * base * height
    volume = area_of_triangle * prism_height
    return volume

# Check function to verify the correctness of the solution
def check_solution():
    assert find_Volume(10, 8, 6) == 240
    assert find_Volume(3, 2, 2) == 6
    assert find_Volume(1, 2, 1) == 1
    print("All test cases passed.")

check_solution()
