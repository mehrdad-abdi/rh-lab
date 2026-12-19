import math

def area_tetrahedron(side):
    # Calculate the volume of the tetrahedron using Heron's formula
    s = (side ** 2 + side ** 2 + side ** 2) / 2
    volume = (math.sqrt(s * (s - side) * (s - side) * (s - side))) / 12
    
    # Calculate the area of one face of the tetrahedron
    face_area = math.sqrt(3) * side ** 2 / 4
    
    # Calculate the total surface area of the tetrahedron
    total_surface_area = 4 * face_area
    
    return total_surface_area
