import math

def area_tetrahedron(side_length):
    # Calculate the area of a equilateral triangle
    def equilateral_triangle_area(side):
        return math.sqrt(3) / 4 * side ** 2
    
    # Calculate the area of the tetrahedron
    height = math.sqrt(6) / 4 * side_length ** 2
    area = 4 * equilateral_triangle_area(side_length)
    return area
