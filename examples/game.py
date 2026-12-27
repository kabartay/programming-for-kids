import pygame

pygame.init()
screen = pygame.display.set_mode((400, 300))
clock = pygame.time.Clock()
x = 200

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_RIGHT]:
        x += 3
    if keys[pygame.K_LEFT]:
        x -= 3

    screen.fill((0, 0, 0))
    pygame.draw.circle(screen, (255, 200, 0), (x, 150), 20)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
