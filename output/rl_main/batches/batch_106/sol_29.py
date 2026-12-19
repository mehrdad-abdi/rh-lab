import math

def area_tetrahedron(side_length):
    # Calculate the area of one equilateral triangle
    triangle_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # The total area of a tetrahedron with four equilateral triangles is four times the area of one triangle
    total_area = 4 * triangle_area
    return total_area
