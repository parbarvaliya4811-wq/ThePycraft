import math
import pygame

WIDTH = 640    #Set screen size it pixels, to run on chrome smoothly
HEIGHT = 360

CORNERS = [
    (-0.5, -0.5, -0.5),
    ( 0.5, -0.5, -0.5),
    ( 0.5,  0.5, -0.5),
    (-0.5,  0.5, -0.5),
    (-0.5, -0.5,  0.5),
    ( 0.5, -0.5,  0.5),
    ( 0.5,  0.5,  0.5),
    (-0.5,  0.5,  0.5),
]

def to_2d(x, y, z):          #this converts 3d points into a flat 2d screen pixel
    sx = 320 + (x * 400) / z      
    sy = 180 - (y * 400) / z
    return (int(sx), int(sy))


FACES = [
    (( 0,  0, -1), (0, 3, 2, 1), 0.85),
    (( 0,  0,  1), (5, 6, 7, 4), 0.75),
    (( 0,  1,  0), (3, 7, 6, 2), 1.00),
    (( 0, -1,  0), (4, 0, 1, 5), 0.50),
    (( 1,  0,  0), (1, 2, 6, 5), 0.90),
    ((-1,  0,  0), (4, 7, 3, 0), 0.70),
]

def rotate_y(x, y, z, angle):
    c = math.cos(angle)
    s = math.sin(angle)
    new_x = x * c - z * s 
    new_z = x * s + z * c 
    return (new_x, y, new_z)

def rotate_x(x, y, z, angle):
    c = math.cos(angle)
    s = math.sin(angle)
    new_y = y * c - z * s 
    new_z = y * s + z * c 
    return (x, new_y, new_z)