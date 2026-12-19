import math

def area_tetrahedron(side_length):
    # Calculate the area of one equilateral triangle with side length 'side_length'
    triangle_area = (math.sqrt(3) / 4) * (side_length ** 2)
    
    # Since a tetrahedron has 4 equilateral triangles, the total area is 4 times the area of one triangle
    total_area = 4 * triangle_area
    
    return total_area
