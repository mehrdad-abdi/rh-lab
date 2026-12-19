import math

def area_tetrahedron(side):
    # Calculate the area of one equilateral triangle with side length 'side'
    triangle_area = (math.sqrt(3) / 4) * side ** 2
    # Calculate the total surface area of the tetrahedron (4 equilateral triangles)
    total_area = 4 * triangle_area
    return total_area
