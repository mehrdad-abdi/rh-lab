import math

def area_tetrahedron(side):
    # The area of a equilateral triangle with side length 'side' is (sqrt(3)/4) * side^2
    triangle_area = (math.sqrt(3)/4) * (side ** 2)
    # A tetrahedron has 4 equilateral triangles, so the total surface area is 4 times the area of one triangle
    total_area = 4 * triangle_area
    return total_area
