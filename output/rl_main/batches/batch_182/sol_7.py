import math

def area_tetrahedron(side):
    # Calculate the area of one equilateral triangle with side length 'side'
    triangle_area = (math.sqrt(3) / 4) * (side ** 2)
    # Calculate the total area of the tetrahedron by summing the areas of all four triangles
    total_area = 4 * triangle_area
    return total_area
