import math

def area_tetrahedron(side):
    # Calculate the area of an equilateral triangle with side length 'side'
    triangle_area = (math.sqrt(3) / 4) * (side ** 2)
    # Calculate the total surface area of a tetrahedron with four equilateral triangles
    total_surface_area = 4 * triangle_area
    return total_surface_area
