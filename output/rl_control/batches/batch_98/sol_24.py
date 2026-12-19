import math

def area_tetrahedron(side_length):
    """
    Calculate the area of a tetrahedron.

    Parameters:
    side_length (float): The length of a side of the tetrahedron.

    Returns:
    float: The area of the tetrahedron.
    """
    # Calculate the area of one of the four equilateral triangles that make up the tetrahedron
    face_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # Calculate the total area of the four faces
    total_area = 4 * face_area
    return total_area

# Check function to verify the correctness of the solution
def check_function():
    assert math.isclose(area_tetrahedron(3), 15.588457268119894, rel_tol=1e-9), "Test case 1 failed"
    assert math.isclose(area_tetrahedron(20), 692.8203230275509, rel_tol=1e-9), "Test case 2 failed"
    assert math.isclose(area_tetrahedron(10), 173.20508075688772, rel_tol=1e-9), "Test case 3 failed"
    print("All test cases passed!")

# Run the check function to verify the solution
check_function()
