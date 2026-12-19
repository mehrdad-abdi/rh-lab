import math

def area_tetrahedron(side_length):
    """
    Calculate the surface area of a tetrahedron.
    
    Parameters:
    side_length (float): The length of a side of the tetrahedron.
    
    Returns:
    float: The surface area of the tetrahedron.
    """
    # Calculate the area of one equilateral triangle
    triangle_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # Total surface area of a tetrahedron is 4 times the area of one triangle
    total_surface_area = 4 * triangle_area
    return total_surface_area

# Test cases to verify the correctness of the function
assert area_tetrahedron(3) == 15.588457268119894
assert area_tetrahedron(20) == 692.8203230275509
assert area_tetrahedron(10) == 173.20508075688772
