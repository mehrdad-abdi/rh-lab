import math

def area_tetrahedron(side_length):
    """
    Calculate the area of a tetrahedron using the given side length.
    The formula used is the area of a equilateral triangle (which is the base of the tetrahedron) multiplied by the square root of 3.
    
    :param side_length: The length of each side of the equilateral triangle base.
    :return: The area of the tetrahedron.
    """
    # Area of an equilateral triangle
    base_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # The area of the tetrahedron is three times the area of the base
    return 3 * base_area
