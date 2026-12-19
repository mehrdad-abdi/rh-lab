import math

def area_tetrahedron(side_length):
    """
    Calculate the surface area of a tetrahedron.
    
    Parameters:
    side_length (float): The length of a side of the tetrahedron.
    
    Returns:
    float: The surface area of the tetrahedron.
    """
    area = math.sqrt(3) / 4 * side_length ** 2
    return area

# Check function with provided data points
assert math.isclose(area_tetrahedron(3), 15.588457268119894, rel_tol=1e-9)
assert math.isclose(area_tetrahedron(20), 692.8203230275509, rel_tol=1e-9)
assert math.isclose(area_tetrahedron(10), 173.20508075688772, rel_tol=1e-9)
