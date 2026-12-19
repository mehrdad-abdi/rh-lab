import math

def area_tetrahedron(side_length):
    """
    Calculate the area of a tetrahedron given its side length.
    
    :param side_length: Length of each edge of the tetrahedron
    :return: Area of the tetrahedron
    """
    edge_squared = side_length ** 2
    height = math.sqrt(3) / 4 * edge_squared
    base_area = math.sqrt(3) / 4 * edge_squared
    return base_area * 2 + height * edge_length

# Test cases
assert area_tetrahedron(3) == 15.588457268119894
assert area_tetrahedron(20) == 692.8203230275509
assert area_tetrahedron(10) == 173.20508075688772
