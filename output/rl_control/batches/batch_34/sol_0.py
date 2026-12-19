import math

def area_tetrahedron(side_length):
    # Calculate the area of a triangle using Heron's formula
    area_triangle = math.sqrt(3) / 4 * side_length ** 2
    
    # Calculate the area of the tetrahedron
    area_tetrahedron = 4 * area_triangle
    
    return area_tetrahedron
