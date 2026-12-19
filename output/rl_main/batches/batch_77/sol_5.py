import math

def area_tetrahedron(side_length):
    # Calculate the area of an equilateral triangle with side length 'a'
    def area_triangle(a):
        return (math.sqrt(3) / 4) * a ** 2

    # Tetrahedron has 4 equilateral triangles
    total_area = 4 * area_triangle(side_length)
    return total_area
