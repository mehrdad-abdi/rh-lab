import math

def area_tetrahedron(side_length):
    # Calculate the area of one equilateral triangle on the base
    base_area = (math.sqrt(3) / 4) * (side_length ** 2)
    
    # Calculate the height of the tetrahedron from the center of the base to the apex
    height = (math.sqrt(3) / 3) * side_length
    
    # Calculate the area of the four triangular faces
    face_area = 4 * (base_area * height)
    
    # Total surface area of the tetrahedron
    total_area = face_area
    
    return total_area
