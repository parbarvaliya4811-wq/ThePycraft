import asyncio
import pygame
from draw import WIDTH, HEIGHT, CORNERS, FACES, to_2d, rotate_x, rotate_y

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock() #creates a timer

async def main():
    angle = 0.0
    running = True
    while running:
        dt = clock.tick(60) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        angle += 1.2 * dt
        screen.fill((135, 206, 235))

        for normal, corner_ids, shade in FACES:
            points_2d = []
            for cid in corner_ids:
                x, y, z = CORNERS[cid]
                x, y, z = rotate_y(x, y, z, angle)
                x, y, z = rotate_x(x, y, z, angle * 0.6)
                z += 4.0
                points_2d.append(to_2d(x, y, z))

            r = int(86 * shade)
            g = int(176 * shade)
            b = int(70 * shade)
            pygame.draw.polygon(screen, (r, g, b), points_2d)

        pygame.display.flip()
        await asyncio.sleep(0)

asyncio.run(main()) #it will start async game loop
