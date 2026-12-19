import math

def find_Volume(a, b, c):
    # Calculate the area of the triangular base
    area = (a * b) / 2
    # Calculate the volume using the formula V = A * h
    volume = area * c
    return volume
