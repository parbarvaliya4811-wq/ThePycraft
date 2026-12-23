import asyncio
import pygame
from draw import WIDTH, HEIGHT, draw_world

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock() #creates a timer
font = pygame.font.SysFont("monospace", 14, bold=True)

blocks = {}
for x in range(-2, 3):
    for z in range(-2, 3):
        blocks[(x, 0, z)] = "grass"
blocks[(0, 1, 1)] = "brick"
blocks[(0, 2, 1)] = "brick"

async def main():
    cam_z = -4.5
    running = True
    while running:
        dt = min(clock.tick(60) / 1000.0, 0.05)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        cam_z += 1.5 * dt
        if cam_z > 2.5:
            cam_z = -4.5

        screen.fill((135, 206, 235))
        faces = draw_world(screen, blocks, 0.0, 1.8, cam_z, 0.0, -0.25, hit_block=(0, 2, 1))

        hud = font.render(f"FPS:{int(clock.get_fps())} FACES:{faces}", True, (15, 15, 15))
        screen.blit(hud, (10, 10))


        pygame.display.flip()
        pygame.image.save(screen, "/workspaces/ThePycraft/output.png")
        await asyncio.sleep(0)

asyncio.run(main()) #it will start async game loop
