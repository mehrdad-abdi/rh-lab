import math

def area_tetrahedron(side_length):
    """
    Calculate the area of a tetrahedron with given side length.
    
    Args:
    side_length (float): The length of the side of the tetrahedron.
    
    Returns:
    float: The area of the tetrahedron.
    """
    base_area = math.sqrt(3) * (side_length ** 2)
    height = math.sqrt(6) * (side_length ** 3) / (4 * math.sqrt(2))
    return base_area * height

# Test cases
assert area_tetrahedron(3) == 15.588457268119894
assert area_tetrahedron(20) == 692.8203230275509
assert area_tetrahedron(10) == 173.20508075688772
