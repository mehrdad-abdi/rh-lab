import math

def area_tetrahedron(side_length):
    # Calculate the area of one equilateral triangle with side length 'side_length'
    equilateral_triangle_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # The total surface area of a tetrahedron with four equilateral triangles is 4 times the area of one triangle
    total_surface_area = 4 * equilateral_triangle_area
    return total_surface_area
