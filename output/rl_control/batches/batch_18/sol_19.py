import math

def area_tetrahedron(side_length):
    """
    Calculate the area of a tetrahedron given its side length.
    
    Args:
    side_length (float): The length of a side of the tetrahedron.
    
    Returns:
    float: The area of the tetrahedron.
    """
    # The area of a tetrahedron is given by the formula:
    # Area = sqrt(3) * side_length^2
    area = math.sqrt(3) * side_length ** 2
    return area
