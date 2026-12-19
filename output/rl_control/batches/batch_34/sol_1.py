import math

def area_tetrahedron(side):
    """
    Calculate the area of a tetrahedron given its side length.
    """
    area = (math.sqrt(3) * side**2) / 4
    return area
