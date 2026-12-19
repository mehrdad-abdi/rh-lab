import math

def area_tetrahedron(side_length):
    """
    Calculate the surface area of a tetrahedron.

    Parameters:
    side_length (float): The length of a side of the tetrahedron.

    Returns:
    float: The surface area of the tetrahedron.
    """
    # Calculate the area of one triangular face
    face_area = math.sqrt(3) / 4 * side_length ** 2
    # Calculate the total surface area of the tetrahedron
    total_surface_area = 4 * face_area
    return total_surface_area

# Check function to verify the correctness of the solution
def check_area_tetrahedron():
    assert math.isclose(area_tetrahedron(3), 15.588457268119894, rel_tol=1e-9)
    assert math.isclose(area_tetrahedron(20), 692.8203230275509, rel_tol=1e-9)
    assert math.isclose(area_tetrahedron(10), 173.20508075688772, rel_tol=1e-9)
    print("All tests passed!")

check_area_tetrahedron()
