import math

def area_tetrahedron(side_length):
    # Calculate the area of one equilateral triangle
    equilateral_triangle_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # The total area of a tetrahedron is four times the area of one equilateral triangle
    total_area = 4 * equilateral_triangle_area
    return total_area
