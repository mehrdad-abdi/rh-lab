import math

def area_tetrahedron(side_length):
    """
    Calculate the area of a tetrahedron given its side length.
    
    Args:
    side_length (float): The length of a side of the tetrahedron.
    
    Returns:
    float: The area of the tetrahedron.
    """
    # Calculate the area of one equilateral triangle face
    face_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # Since a tetrahedron has 4 equilateral triangle faces, multiply by 4
    total_area = 4 * face_area
    return total_area

# Check function to verify the correctness of the solution
def check_solution():
    assert math.isclose(area_tetrahedron(3), 15.588457268119894, rel_tol=1e-9)
    assert math.isclose(area_tetrahedron(20), 692.8203230275509, rel_tol=1e-9)
    assert math.isclose(area_tetrahedron(10), 173.20508075688772, rel_tol=1e-9)
    print("All test cases passed.")

check_solution()
