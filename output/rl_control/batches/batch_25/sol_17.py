import math

def area_tetrahedron(side_length):
    # The area of a tetrahedron can be calculated using the formula:
    # (sqrt(3) * side_length^2) / 4
    area = (math.sqrt(3) * side_length**2) / 4
    return area
