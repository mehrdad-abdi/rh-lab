import math

def area_tetrahedron(side_length):
    # Calculate the area of one equilateral triangle
    area_triangle = (math.sqrt(3) / 4) * (side_length ** 2)
    
    # The total surface area of a tetrahedron with side length s is 4 times the area of one triangle
    total_area = 4 * area_triangle
    
    return total_area
