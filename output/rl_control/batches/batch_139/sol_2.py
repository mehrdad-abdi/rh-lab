import math

def area_tetrahedron(side_length):
    """
    Calculate the area of a tetrahedron given the length of its side.
    
    Args:
    side_length (float): The length of a side of the tetrahedron.
    
    Returns:
    float: The area of the tetrahedron.
    """
    # Calculate the area of one triangular face
    face_area = math.sqrt(3) * (side_length ** 2) / 4
    # Calculate the total surface area of the tetrahedron
    total_area = 4 * face_area
    return total_area

# Check function with provided data points
def check_solution():
    assert math.isclose(area_tetrahedron(3), 15.588457268119894), "Test case 1 failed"
    assert math.isclose(area_tetrahedron(20), 692.8203230275509), "Test case 2 failed"
    assert math.isclose(area_tetrahedron(10), 173.20508075688772), "Test case 3 failed"
    print("All test cases passed!")

check_solution()
