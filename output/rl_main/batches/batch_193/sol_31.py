import math

def area_tetrahedron(side):
    # Calculate the length of the edges of the tetrahedron
    a, b, c, d = side, side, side, side
    
    # Calculate the area of each equilateral triangle face
    face_area = math.sqrt(3) / 4 * a**2
    
    # Sum the areas of all four faces
    total_area = 4 * face_area
    
    return total_area
