import math

def area_tetrahedron(side_length):
    # Calculate the area of an equilateral triangle with side length 'side_length'
    equilateral_triangle_area = (math.sqrt(3) / 4) * (side_length ** 2)
    
    # Tetrahedron has 4 equilateral triangles
    total_area = 4 * equilateral_triangle_area
    
    return total_area
