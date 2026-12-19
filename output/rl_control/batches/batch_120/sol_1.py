import math

def area_tetrahedron(side_length):
    """
    Calculate the area of a tetrahedron.
    
    :param side_length: The length of a side of the tetrahedron.
    :return: The area of the tetrahedron.
    """
    # Calculate the volume of the tetrahedron
    volume = (math.sqrt(2) / 12) * (side_length ** 3)
    
    # Calculate the height of the tetrahedron
    height = volume * 4 / (math.sqrt(6) * side_length)
    
    # Calculate the area of one triangular base
    base_area = (1/4) * math.sqrt(3) * (side_length ** 2)
    
    # Calculate the total surface area of the tetrahedron
    total_surface_area = 4 * base_area
    
    return total_surface_area

# Test cases
assert area_tetrahedron(3) == 15.588457268119894
assert area_tetrahedron(20) == 692.8203230275509
assert area_tetrahedron(10) == 173.20508075688772
