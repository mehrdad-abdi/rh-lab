import math

def area_tetrahedron(side):
    # Calculate the area of one equilateral triangle with side length 'side'
    triangle_area = (math.sqrt(3) * (side ** 2)) / 4
    # Calculate the total area of the four equilateral triangles
    total_area = 4 * triangle_area
    return total_area
