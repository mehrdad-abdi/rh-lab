import math

def area_tetrahedron(side):
    # Calculate the area of a triangle using Heron's formula
    s = (side / 2) * (side / 2 + side / 2 + side / 2)
    area_triangle = math.sqrt(s * (s - side / 2) * (s - side / 2) * (s - side / 2))
    
    # Calculate the volume of the tetrahedron
    volume_tetrahedron = (side ** 3) / (6 * math.sqrt(2))
    
    # Calculate the area of the tetrahedron
    area_tetrahedron = 4 * area_triangle * volume_tetrahedron
    
    return area_tetrahedron
