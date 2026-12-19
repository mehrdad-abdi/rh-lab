import math

def area_tetrahedron(side_length):
    # Calculate the area of one equilateral triangle with side length 'side_length'
    triangle_area = (math.sqrt(3) * (side_length ** 2)) / 4
    # The total surface area of a tetrahedron with all equilateral triangles is 4 times one triangle's area
    total_surface_area = 4 * triangle_area
    return total_surface_area
