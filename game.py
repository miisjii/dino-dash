import pygame  
import sys
from scripts.entities import PhysicsEntity
import os
from scripts.enemies import sleepy_dino
import random

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((640, 480))
        pygame.display.set_caption('Dino Dash')
        self.clock = pygame.time.Clock()


        self.title_screen_image = pygame.image.load(os.path.join("images", "title-removebg-preview.png")).convert_alpha()
        self.font = pygame.font.SysFont('Comic Sans MS', 30)

        self.backstory_image = pygame.image.load(os.path.join("images", "backstory-removebg-preview.png")).convert_alpha()
        self.background_image = pygame.image.load(os.path.join("images", "background.png")).convert_alpha()

        self.bg_scroll = 0
        self.bg_speed = 0.2

        dino_image = pygame.image.load("images/characters/idle_dino-removebg-preview.png").convert_alpha()
        self.floor_image = pygame.image.load(os.path.join("images", "floor.png")).convert_alpha()
        
        self.assets = {
            'player_idle' : pygame.image.load(os.path.join("images", "characters", "idle_dino-removebg-preview.png")).convert_alpha(),
            'player_up': pygame.image.load(os.path.join("images", "characters", "jumping_dino-removebg-preview.png")).convert_alpha(),
            'player_down': pygame.image.load(os.path.join("images", "characters", "idle_dino_squat-removebg-preview.png")).convert_alpha(),
            'player_left': [pygame.image.load(os.path.join("images", "characters", "walk_dino1-removebg-preview.png")).convert_alpha(),
                            pygame.image.load(os.path.join("images","characters", "walk_dino2-removebg-preview.png")).convert_alpha()],
            'player_right':[pygame.image.load(os.path.join("images", "characters", "walk_dino1-removebg-preview.png")).convert_alpha(),
                            pygame.image.load(os.path.join("images", "characters", "walk_dino2-removebg-preview.png")).convert_alpha()],
            'player_walk_down':[pygame.image.load(os.path.join("images", "characters", "walk_dino_squat1-removebg-preview.png")).convert_alpha(),
                                pygame.image.load(os.path.join("images", "characters", "walk_dino_squat2-removebg-preview.png")).convert_alpha()]         
        }   

        self.sleepy_dino_images = [
            pygame.image.load(os.path.join("images", "enemies", "sleepydino_spike1_transparent.png")).convert_alpha(),
            pygame.image.load(os.path.join("images", "enemies", "sleepydino_spike2_transparent.png")).convert_alpha(),
            
        ]

        #self.sleepy_dino = [
        #    sleepy_dino((300, 360), self.sleepy_dino_images),
        #    sleepy_dino((300, 360), self.sleepy_dino_images),
        #]

        self.sleepy_dino = []
        for i in range(1 ):
            self.sleepy_dino.append(sleepy_dino((random.randint(100,540), 360), self.sleepy_dino_images))

        self.player = PhysicsEntity(self, 'player', (150, 110), (20, 20))

        self.movement_keys = {
            'up': False,
            'down': False,
            'left': False,
            'right': False,
            'shift': False
        }

    def title_screen(self):
        
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    return  # Exit title screen on any key press
            self.screen.fill((255, 255, 255))
            self.screen.blit(self.title_screen_image, (150, 50))


            # Display "Press any key to start"
            text_surface = self.font.render("Press any key to start", True, (101, 176, 108))
            text_rect = text_surface.get_rect(center=(self.screen.get_width() // 2, self.screen.get_height() - 100))
            self.screen.blit(text_surface, text_rect)

            pygame.display.update()
            self.clock.tick(60)

    def backstory_screen(self):

        scaled_image = pygame.transform.scale(self.backstory_image, (400, 350))

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    return
            self.screen.fill((255, 255, 255))
            self.screen.blit(scaled_image, (100, 50))
            font = pygame.font.SysFont('Comic Sans MS', 24) 
            text_surface = font.render("Press any key to continue...", True, (101, 176, 108))
            text_rect = text_surface.get_rect(center=(self.screen.get_width() // 2, 430))
            self.screen.blit(text_surface, text_rect)

            pygame.display.update()
            self.clock.tick(60)

    def run(self):
        while True:
            self.handle_events()
            dx = dy = 0
            speed = 3
            if self.movement_keys['shift']:
                speed = 5
        
            if self.movement_keys['up']:
                if self.player.jump_count < self.player.max_jumps:
                    self.player.velocity[1] = -15 
                    self.player.jump_count += 1
                self.movement_keys['up'] = False
            if self.movement_keys['down']:
                dy += speed
            if self.movement_keys['left']:
                dx -= speed
            if self.movement_keys['right']:
                dx += speed

            self.player.update((dx, dy))

            
            self.screen.fill((255, 255, 255))
            bg_width = self.background_image.get_width()
            self.screen.blit(self.background_image, (self.bg_scroll, 0))
            self.screen.blit(self.background_image, (self.bg_scroll + bg_width, 0))
            if abs(self.bg_scroll) > bg_width:
                self.bg_scroll = 0
            self.screen.blit(self.floor_image, (0, 380))

            for sleepy_dino in self.sleepy_dino:
                sleepy_dino.update()
                if sleepy_dino.collides_with(self.player.rect):
                    self.game_over_screen()
                    self.__init__()
                    self.run()
                    return
            for sleepy_dino in self.sleepy_dino:
                sleepy_dino.render(self.screen)

            #print("Player rect:", self.player.rect)
            #print("Enemy rect:", sleepy_dino.rect)
            #print("Collision?", sleepy_dino.collides_with(self.player.rect))

        
            self.player.render(self.screen)

            self.bg_scroll -= self.bg_speed
            pygame.display.update()
            self.clock.tick(60)
    
    def game_over_screen(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        return
            self.screen.fill((101,176,108))
            text = self.font.render("uh oh you lost nooo :(", True, (0, 0, 0))
            prompt = self.font.render("press the space key to try again", True, (0,0,0))
            self.screen.blit(text, (self.screen.get_width()// 2 - 150, self.screen.get_height() // 2 - 40)) 
            self.screen.blit(prompt, (self.screen.get_width()//2 - 225, self.screen.get_height() // 2 + 10 ))
            pygame.display.update()
            self.clock.tick(60)


    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_w, pygame.K_UP):
                    self.movement_keys['up'] = True
                if event.key in (pygame.K_s, pygame.K_DOWN):
                    self.movement_keys['down'] = True
                if event.key in (pygame.K_a, pygame.K_LEFT):
                    self.movement_keys['left'] = True
                if event.key in (pygame.K_d, pygame.K_RIGHT):
                    self.movement_keys['right'] = True
                if event.key in (pygame.K_LSHIFT, pygame.K_RSHIFT):
                    self.movement_keys['shift'] = True

            if event.type == pygame.KEYUP:
                if event.key in (pygame.K_w, pygame.K_UP):
                    self.movement_keys['up'] = False
                if event.key in (pygame.K_s, pygame.K_DOWN):
                    self.movement_keys['down'] = False
                if event.key in (pygame.K_a, pygame.K_LEFT):
                    self.movement_keys['left'] = False
                if event.key in (pygame.K_d, pygame.K_RIGHT):
                    self.movement_keys['right'] = False
                if event.key in (pygame.K_LSHIFT, pygame.K_RSHIFT):
                    self.movement_keys['shift'] = False

if __name__ == "__main__":
    game = Game()
    game.title_screen()
    game.backstory_screen()
    game.run()
