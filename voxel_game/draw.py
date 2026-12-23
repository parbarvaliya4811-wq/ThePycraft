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







COLORS = {
    "grass":  (86, 176, 70), 
    "dirt":   (134, 96, 67),
    "stone":  (128, 128, 134),
    "wood":   (145, 102, 58),
    "brick":  (175, 76, 68),
    "leaves": (45, 130, 48),
}

def world_to_cam(x, y, z, cam_x, cam_y, cam_z, yaw, pitch):  #converts 3d point in the world & camera's position & look angles into camera view coordinates 
    x = x - cam_x    ##
    y = y - cam_y      #shifts the world opposite to where player is standing
    z = z - cam_z    ##
    x, y, z = rotate_y(x, y, z, yaw)
    x, y, z = rotate_x(x, y, z, pitch)
    return(x, y, z)





def draw_world(screen, blocks, cam_x, cam_y, cam_z, yaw, pitch, hit_block=None):
    faces_to_draw = []

    for(bx, by, bz), block_name in blocks.items():
        if(bx - cam_x) ** 2 + (bz - cam_z) ** 2 > 144:
            continue

        base_r, base_g, base_b = COLORS.get(block_name, (200, 50, 200))

        for(nx, ny, nz), corner_ids, shade in FACES:
            if (bx + nx, by + ny, bz + nz) in blocks:
                continue

            fx = bx + nx * 0.5
            fy = by + ny * 0.5
            fz = bz + nz * 0.5
            if (fx - cam_x) * nx + (fy - cam_y) * ny + (fz - cam_z) * nz >= 0:
                continue

            points_2d = []
            z_total = 0.0
            behind = False
            for cid in corner_ids:
                cx, cy, cz = CORNERS[cid]
                vx, vy, vz = world_to_cam(
                    bx + cx, by + cy, bz + cz,
                    cam_x, cam_y, cam_z, yaw, pitch 
                )
                if vz < 0.2:
                    continue
                    
                z_total += vz
                points_2d.append(to_2d(vx, vy, vz))
                continue


            if block_name == "grass" and ny < 1:
                r, g, b = COLORS["dirt"]
            else:
                r, g, b = base_r, base_g, base_b

            lit_color = (int(r * shade), int(g * shade), int(b * shade))
            avg_z = z_total / 4.0
            is_hit = ((bx, by, bz) == hit_block)
            faces_to_draw.append((avg_z, points_2d, lit_color, is_hit))

    faces_to_draw.sort(key=lambda item: item[0], reverse = True)

    for avg_z, pts, color, is_hit in faces_to_draw:
        if len(pts) < 3:
            continue
        pygame.draw.polygon(screen, color, pts)
        if is_hit:
            pygame.draw.polygon(screen, (255, 255, 255), pts, 2)

    return len(faces_to_draw)




