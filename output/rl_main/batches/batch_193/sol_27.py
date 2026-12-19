import math

def area_tetrahedron(side_length):
    # Calculate the area of one equilateral triangle side of the tetrahedron
    side_area = (math.sqrt(3) * (side_length ** 2)) / 4
    # There are 4 equilateral triangles in a tetrahedron
    total_area = 4 * side_area
    return total_area
