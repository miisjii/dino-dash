import pygame
import os
#screen = pygame.display.set_mode((640, 480))
#clock = pygame.time.Clock()
class Buttons:
    def __init__(self, x, y, image):
        self.image = image
        self.rect = self.image.get_rect(topleft=(x,y))
        self.clicked = False
    def draw (self, surface):
        action = False
        pos = pygame.mouse.get_pos()
        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] == 1 and not self.clicked:
                self.clicked = True
                action = True
        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False
        surface.blit(self.image, self.rect)
        return action

#button_img = pygame.image.load(os.path.join("images", "levelsButton.png")).convert_alpha()
#button = Buttons(200, 180, button_img)
#running = True
#while running:
#    screen.fill((30, 30, 30))
#    for event in pygame.event.get():
#        if event.type == pygame.QUIT:
#            running = False
#    if button.draw(screen):
#        print("Button pressed yay")
#    pygame.display.update()
#    clock.tick(60)
#pygame.quit()
