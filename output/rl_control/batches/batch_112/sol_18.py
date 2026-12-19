import math

def area_tetrahedron(side_length):
    """
    Calculate the area of a tetrahedron.

    Args:
    side_length (float): The length of a side of the tetrahedron.

    Returns:
    float: The area of the tetrahedron.
    """
    # Calculate the area of one face of the tetrahedron (equilateral triangle)
    face_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # Tetrahedron has 4 faces, so multiply the area of one face by 4
    total_area = 4 * face_area
    return total_area

# Check function with provided data points
def check_solution():
    test_cases = [(3, 15.588457268119894), (20, 692.8203230275509), (10, 173.20508075688772)]
    for side_length, expected in test_cases:
        result = area_tetrahedron(side_length)
        assert math.isclose(result, expected, rel_tol=1e-9), f"Failed for side_length={side_length}"
    print("All test cases passed!")

check_solution()
