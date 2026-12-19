import math

def area_tetrahedron(side_length):
    """
    Calculate the area of a tetrahedron given the length of its side.
    
    Parameters:
    side_length (float): The length of a side of the tetrahedron.
    
    Returns:
    float: The area of the tetrahedron.
    """
    # The area of a tetrahedron can be calculated using the formula:
    # area = (sqrt(3) * s^2) / 4
    # where s is the length of a side of the tetrahedron.
    area = (math.sqrt(3) * (side_length ** 2)) / 4
    return area
