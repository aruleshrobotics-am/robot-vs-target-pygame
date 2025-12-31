#make sure pygame installed using pip

import pygame  
pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Robot Finds Target")

robot_x = 50
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    keys = pygame.key.get_pressed()
    if keys[pygame.K_RIGHT]:
        robot_x += 2
    elif keys[pygame.K_LEFT]:
        robot_x -= 2
    
    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (0, 255, 0), (robot_x, 500, 50, 50))
    pygame.draw.circle(screen, (255, 0, 0), (700, 550), 30)
    
    pygame.display.flip()

pygame.quit()
