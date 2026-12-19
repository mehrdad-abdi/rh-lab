import math

def area_tetrahedron(side_length):
    """
    Calculate the surface area of a tetrahedron.
    
    Args:
    side_length (float): The length of a side of the tetrahedron.
    
    Returns:
    float: The surface area of the tetrahedron.
    """
    # Calculate the area of one equilateral triangle side
    triangle_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # Calculate the total surface area of the tetrahedron
    total_area = 4 * triangle_area
    return total_area

# Check function to verify the correctness of the solution
def check():
    assert math.isclose(area_tetrahedron(3), 15.588457268119894, rel_tol=1e-9), "Test case 1 failed"
    assert math.isclose(area_tetrahedron(20), 692.8203230275509, rel_tol=1e-9), "Test case 2 failed"
    assert math.isclose(area_tetrahedron(10), 173.20508075688772, rel_tol=1e-9), "Test case 3 failed"
    print("All test cases passed!")

check()
