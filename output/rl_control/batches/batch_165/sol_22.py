import math

def area_tetrahedron(side_length):
    """
    Calculate the area of a tetrahedron given its side length.

    Args:
    side_length (float): The length of a side of the tetrahedron.

    Returns:
    float: The area of the tetrahedron.
    """
    # Calculate the edge length of the equilateral triangle that can be formed from the tetrahedron
    edge_length = side_length * math.sqrt(3) / 2
    
    # Calculate the area of the equilateral triangle
    area_triangle = (math.sqrt(3) / 4) * edge_length ** 2
    
    # The area of the tetrahedron is four times the area of the equilateral triangle
    area_tetrahedron = 4 * area_triangle
    
    return area_tetrahedron

# Test cases to verify the correctness of the function
assert area_tetrahedron(3) == 15.588457268119894
assert area_tetrahedron(20) == 692.8203230275509
assert area_tetrahedron(10) == 173.20508075688772
