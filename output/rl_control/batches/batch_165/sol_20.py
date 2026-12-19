import math

def area_tetrahedron(side_length):
    """
    Calculate the area of a tetrahedron.
    
    Args:
    side_length (float): The length of a side of the tetrahedron.
    
    Returns:
    float: The area of the tetrahedron.
    """
    # Calculate the area of one of the four triangular faces
    face_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # Since there are four faces in a tetrahedron
    total_area = 4 * face_area
    return total_area

# Check function with provided data points
assert area_tetrahedron(3) == 15.588457268119894
assert area_tetrahedron(20) == 692.8203230275509
assert area_tetrahedron(10) == 173.20508075688772
