import pygame  
pygame.init()  
screen = pygame.display.set_mode((640, 480))  
pygame.display.set_caption("My first game screen") 
done = False
while not done:  
    for event in pygame.event.get():  
        if event.type == pygame.QUIT:  
            done = True  
    screen.fill((0, 0, 0))  
    pygame.draw.rect(screen, (255, 0, 127), pygame.Rect(245, 200, 150, 90))   
    pygame.display.flip()  
pygame.quit()