import math

def area_tetrahedron(side_length):
    # Calculate the area of one equilateral triangle with side length
    triangle_area = (math.sqrt(3) * (side_length ** 2)) / 4
    # Calculate the total area of the four equilateral triangles
    total_area = 4 * triangle_area
    return total_area
