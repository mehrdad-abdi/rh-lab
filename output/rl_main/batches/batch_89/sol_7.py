import math

def area_tetrahedron(side_length):
    # Calculate the area of an equilateral triangle with side length 'side_length'
    triangle_area = (math.sqrt(3) / 4) * (side_length ** 2)
    # Calculate the total surface area of the tetrahedron (4 equilateral triangles)
    total_area = 4 * triangle_area
    return total_area
