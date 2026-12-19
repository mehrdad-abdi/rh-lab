import math

def area_tetrahedron(side_length):
    # Calculate the area of an equilateral triangle with side length 'a'
    def equilateral_triangle_area(a):
        return (math.sqrt(3) / 4) * a ** 2
    
    # Calculate the area of one equilateral triangle side of the tetrahedron
    side_area = equilateral_triangle_area(side_length)
    
    # Total area of the four equilateral triangles forming the tetrahedron
    total_area = 4 * side_area
    
    return total_area
