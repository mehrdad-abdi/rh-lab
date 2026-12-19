import math

def area_tetrahedron(side_length):
    """
    Calculate the surface area of a tetrahedron.
    
    Parameters:
    - side_length: The length of a side of the tetrahedron.
    
    Returns:
    - The surface area of the tetrahedron.
    """
    # Calculate the area of one face of the tetrahedron (an equilateral triangle)
    face_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # Tetrahedron has 4 equilateral triangle faces
    total_surface_area = 4 * face_area
    return total_surface_area

# Test cases to verify the correctness of the function
assert area_tetrahedron(3) == 15.588457268119894
assert area_tetrahedron(20) == 692.8203230275509
assert area_tetrahedron(10) == 173.20508075688772
