import math

def area_tetrahedron(side):
    # Calculate the area of a triangle using Heron's formula
    s = (side + side + side) / 2
    area_triangle = math.sqrt(s * (s - side) * (s - side) * (s - side))
    
    # Calculate the volume of the tetrahedron
    volume_tetrahedron = math.sqrt(2) / 12 * side ** 3
    
    # Calculate the area of the tetrahedron
    area_tetrahedron = 4 * area_triangle
    
    return area_tetrahedron
