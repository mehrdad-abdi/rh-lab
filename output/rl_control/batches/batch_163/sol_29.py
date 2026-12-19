def find_Volume(base_length, base_width, height):
    """
    Calculate the volume of a triangular prism.

    :param base_length: Length of the base of the triangle
    :param base_width: Width of the base of the triangle
    :param height: Height of the prism
    :return: Volume of the triangular prism
    """
    area_of_base = 0.5 * base_length * base_width
    volume = area_of_base * height
    return volume

# Check function to verify the correctness of the solution
def check_solution():
    assert find_Volume(10, 8, 6) == 240, "Test case 1 failed"
    assert find_Volume(3, 2, 2) == 6, "Test case 2 failed"
    assert find_Volume(1, 2, 1) == 1, "Test case 3 failed"
    print("All test cases passed!")

check_solution()
