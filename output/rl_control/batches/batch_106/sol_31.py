import math

def area_tetrahedron(side_length):
    """
    Calculate the area of a tetrahedron given its side length.
    
    Args:
    side_length (float): The side length of the tetrahedron.
    
    Returns:
    float: The area of the tetrahedron.
    """
    # Calculate the area of one of the four equilateral triangular faces
    face_area = math.sqrt(3) / 4 * side_length ** 2
    # The total surface area of the tetrahedron is four times the area of one face
    total_surface_area = 4 * face_area
    return total_surface_area

# Check function to verify the correctness of the solution
def check_area():
    assert math.isclose(area_tetrahedron(3), 15.588457268119894, rel_tol=1e-9), "Test case 1 failed"
    assert math.isclose(area_tetrahedron(20), 692.8203230275509, rel_tol=1e-9), "Test case 2 failed"
    assert math.isclose(area_tetrahedron(10), 173.20508075688772, rel_tol=1e-9), "Test case 3 failed"
    print("All test cases passed!")

# Run the check function
check_area()
