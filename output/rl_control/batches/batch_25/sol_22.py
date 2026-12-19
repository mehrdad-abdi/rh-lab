import math

def area_tetrahedron(a):
    # Calculate the area of each triangular face of the tetrahedron
    # Each face is an equilateral triangle with side length 'a'
    area_triangle = (math.sqrt(3) / 4) * a ** 2
    # Calculate the total area of the tetrahedron by summing the areas of its faces
    total_area = 4 * area_triangle
    return total_area
