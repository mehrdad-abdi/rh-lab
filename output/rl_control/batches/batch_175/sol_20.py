import math

def area_tetrahedron(side_length):
    """
    Calculate the surface area of a tetrahedron.
    
    Args:
    side_length (float): The length of a side of the tetrahedron.
    
    Returns:
    float: The surface area of the tetrahedron.
    """
    # Calculate the area of one face of the tetrahedron
    face_area = math.sqrt(3) * (side_length ** 2) / 4
    # The total surface area of a tetrahedron is four times the area of one face
    total_surface_area = 4 * face_area
    return total_surface_area

# Check function with provided data points
assert area_tetrahedron(3) == 15.588457268119894
assert area_tetrahedron(20) == 692.8203230275509
assert area_tetrahedron(10) == 173.20508075688772
