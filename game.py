import pygame  
import sys
from scripts.entities import PhysicsEntity
import os
from scripts.enemies import sleepy_dino
#import random
from scripts.camera import *
from scripts.levels import LEVELS
from scripts.babyDino import BabyDino
from scripts.Buttons import Buttons
from scripts.flyingEnemy import FlyingEnemy

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((640, 480)) #window
        pygame.display.set_caption('Dino Dash')
        self.clock = pygame.time.Clock()
        #ui images
        self.title_screen_image = pygame.image.load(os.path.join("images", "title-removebg-preview.png")).convert_alpha()
        self.font = pygame.font.SysFont('Comic Sans MS', 30)
        self.backstory_image = pygame.image.load(os.path.join("images", "backstory-removebg-preview.png")).convert_alpha()
        self.background_image = pygame.image.load(os.path.join("images", "background.png")).convert_alpha()
        self.platform_image = pygame.image.load(os.path.join("images", "platform.png")).convert_alpha()
        #wife/dino images
        self.babydino_image = pygame.image.load(os.path.join("images", "babydino-nobg.png")).convert_alpha()
        self.dinowife_image = pygame.image.load(os.path.join("images", "DinoWifeBG.png")).convert_alpha()
        self.menuScreen_image = pygame.image.load(os.path.join("images", "MenuScreen.png")).convert_alpha()
        self.levelsButton_image = pygame.image.load(os.path.join("images", "levelsButton.png")).convert_alpha()
        self.controlButton_image = pygame.image.load(os.path.join("images", "controlButton.png")).convert_alpha()
        self.Level1Button_image = pygame.image.load(os.path.join("images", "Level1Button.jpeg")).convert_alpha()
        self.Level2Button_image = pygame.image.load(os.path.join("images", "Level2Button.jpeg")).convert_alpha()
        self.Level3Button_image = pygame.image.load(os.path.join("images", "Level3Button.jpeg")).convert_alpha()
        self.babydinoobjective_image = pygame.image.load(os.path.join("images", "babydinoobjective.png")).convert_alpha()
        self.dinowifeobjective_image = pygame.image.load(os.path.join("images", "dinowifeobjective.png")).convert_alpha()

        self.babydino_remaining = 0
        #self.dinowife_remaining = 0

        self.Level1_button = Buttons(62,110, self.Level1Button_image)
        self.Level2_button = Buttons(62,225, self.Level2Button_image)
        self.Level3_button = Buttons(62,335, self.Level3Button_image)

        self.control_button = Buttons(132, 340, self.controlButton_image)
        self.levels_button = Buttons(132, 220, self.levelsButton_image)

        self.dinonest_image = pygame.image.load(os.path.join("images", "NestEgg-NoBG.png")).convert_alpha()

        self.mouseclick = False

        self.ControlsPage_image = pygame.image.load(os.path.join("images","ControlsPage.png")).convert_alpha()
        self.LevelsBackground_image = pygame.image.load(os.path.join("images", "LevelsBackGround.png")).convert_alpha()
        self.level_complete_babydino1 = pygame.image.load(os.path.join("images", "LevelCompleteBabyDino.png")).convert_alpha()
        self.level_complete_babydino2 = pygame.image.load(os.path.join("images", "LevelCompleteBabyDino1.png")).convert_alpha()
        self.level_complete_dinowife = pygame.image.load(os.path.join("images", "LevelCompleteDinoWife.png")).convert_alpha()
        self.flyingEnemy_image = pygame.image.load(os.path.join("images", "enemies", "FlyingEnemy.png")).convert_alpha()

        self.flying_enemies = []
        self.flying_enemy_limit = 0
        self.flying_enemy_count = 0 
        self.flying_enemy_timer = 0 

        self.state = "menu_screen" # game state///state machine

        self.finalscreen_image = pygame.image.load(os.path.join("images", "Final_screen.png")).convert_alpha()

        self.bg_scroll = 0
        self.bg_speed = 0.2 # bg scroll
        self.world_top = 0
        #dino_image = pygame.image.load("images/characters/idle_dino-removebg-preview.png").convert_alpha()
        self.floor_image = pygame.image.load(os.path.join("images", "floor.png")).convert_alpha()
        self.floor_y = 380
        self.floor_width=self.floor_image.get_width()
        self.world_bottom = self.floor_y
        def scale_image(image, scale_factor):
            width = int(image.get_width() * scale_factor)
            height = int(image.get_height() * scale_factor)
            return pygame.transform.scale(image, (width, height))
        PLAYER_SCALE = 0.69
        ENEMY_SCALE = 0.67
        self.assets = { # dino sprite 
            'player_idle' : scale_image(pygame.image.load(os.path.join("images", "characters", "idle_dino-removebg-preview.png")).convert_alpha(), PLAYER_SCALE),
            'player_up': scale_image(pygame.image.load(os.path.join("images", "characters", "jumping_dino-removebg-preview.png")).convert_alpha(),PLAYER_SCALE),
            'player_down': scale_image(pygame.image.load(os.path.join("images", "characters", "idle_dino_squat-removebg-preview.png")).convert_alpha(),PLAYER_SCALE),
            'player_left': [scale_image(pygame.image.load(os.path.join("images", "characters", "walk_dino1-removebg-preview.png")).convert_alpha(), PLAYER_SCALE),
                            scale_image(pygame.image.load(os.path.join("images","characters", "walk_dino2-removebg-preview.png")).convert_alpha(),PLAYER_SCALE)],
            'player_right':[scale_image(pygame.image.load(os.path.join("images", "characters", "walk_dino1-removebg-preview.png")).convert_alpha(), PLAYER_SCALE),
                            scale_image(pygame.image.load(os.path.join("images", "characters", "walk_dino2-removebg-preview.png")).convert_alpha(), PLAYER_SCALE)],
            'player_walk_down':[scale_image(pygame.image.load(os.path.join("images", "characters", "walk_dino_squat1-removebg-preview.png")).convert_alpha(), PLAYER_SCALE),
                                scale_image(pygame.image.load(os.path.join("images", "characters", "walk_dino_squat2-removebg-preview.png")).convert_alpha(), PLAYER_SCALE)]         
        }
        self.sleepy_dino_images =[ # sleepy dino
            scale_image(pygame.image.load(os.path.join("images", "enemies", "sleepydino_spike1_transparent.png")).convert_alpha(), ENEMY_SCALE),
            scale_image(pygame.image.load(os.path.join("images", "enemies", "sleepydino_spike2_transparent.png")).convert_alpha(), ENEMY_SCALE),
            ]
        self.player = PhysicsEntity(self, 'player', (150, 540), (20, 20))

        self.current_level = 1
        self.tile_size = 32
        self.load_level(LEVELS[self.current_level])
        #self.sleepy_dino = [
        #    sleepy_dino((300, 360), self.sleepy_dino_images),
        #    sleepy_dino((300, 360), self.sleepy_dino_images),
        #]
        #self.sleepy_dino = []
        #for i in range(1):
        #    self.sleepy_dino.append(sleepy_dino((random.randint(100,540), 360), self.sleepy_dino_images))
        #self.player = PhysicsEntity(self, 'player', (150, 540), (20, 20))
        self.camera = Camera(self.player)
        self.follow_method = Follow(self.camera, self.player)
        
        self.camera.setmethod(self.follow_method)

        self.movement_keys = { #dictioner
            'up': False,
            'down': False, # movement flags
            'left': False,
            'right': False,
            'shift': False
        }
    
        #self.tile_size = 32
        #self.platforms = []
        #self.sleepy_dino = []


    def load_level(self, level_map):
        self.platforms = []
        self.sleepy_dino = []
        self.babydino = []
        self.dinowife = []
        self.dinonest = []
        for row_index, row in enumerate(level_map): # enumerate allows the program to loop through the list ya
            for col_index, tile in enumerate(row):
                x = col_index * self.tile_size
                y = row_index * self.tile_size
                if tile == "#":
                    rect = pygame.Rect(x, y, self.platform_image.get_width(), self.platform_image.get_height())
                    self.platforms.append(rect)
                elif tile == "S":
                    self.sleepy_dino.append(sleepy_dino((x, y), self.sleepy_dino_images))
                elif tile == "P":
                    self.player.pos = [x, y]
                elif tile == "B":
                    self.babydino.append(BabyDino((x,y), self.babydino_image))
                elif tile == "W":
                    self.dinowife.append(BabyDino((x,y-60), self.dinowife_image))
                elif tile == "N":
                    rect = pygame.Rect(x, y, self.dinonest_image.get_width(), self.dinonest_image.get_height())
                    self.dinonest.append(rect)
        if self.current_level == 1:
            self.flying_enemy_limit = 3 # flying enemy spawn
        elif self.current_level == 2:
            self.flying_enemy_limit = 5
        elif self.current_level == 3:
            self.flying_enemy_limit = 7
        self.flying_enemy_count = 0
        self.babydino_remaining = len(self.babydino)
        self.dinowife_remaining = len(self.dinowife)

    def draw_tiled_floor(self): 
            start_x=int(self.camera.offset.x // self.floor_width) * self.floor_width #nearest tile boundary for tile to line up 
            for x in range (start_x - self.floor_width, start_x + self.screen.get_width() + self.floor_width, self.floor_width): # draw tile position 
                self.screen.blit(self.floor_image, (x - self.camera.offset.x, self.floor_y - self.camera.offset.y)) #move relative to camerr


    def menu_screen(self):
        self.screen.blit(self.menuScreen_image, (0,0))
        if self.control_button.draw(self.screen):
            self.state = "ControlsPage"
        if self.levels_button.draw(self.screen):
            self.state = "LevelsBackground"
            self.mouseclick = True
    
    def ControlsPage(self):
        self.screen.blit(self.ControlsPage_image, (0,0))
    
    def LevelsBackground(self):
        self.screen.blit(self.LevelsBackground_image, (0,0))
        if self.mouseclick:
            if pygame.mouse.get_pressed()[0]==0:
                self.mouseclick = False
            return

        if self.Level1_button.draw(self.screen):
            self.current_level = 1
            self.load_level(LEVELS[1])
            self.state = "playing"
        if self.Level2_button.draw(self.screen):
            self.current_level = 2
            self.load_level(LEVELS[2])
            self.state = "playing"
        if self.Level3_button.draw(self.screen):
            self.current_level = 3
            self.load_level(LEVELS[3])
            self.state = "playing"
    
    def objective(self):
        if self.current_level == 3:
            self.screen.blit(self.dinowifeobjective_image, (10,10))
            text = "Find the dino wife!"
        elif self.current_level == 1 or self.current_level == 2:
            self.screen.blit(self.babydinoobjective_image, (10,10))
            text = f"Find {self.babydino_remaining} baby dino(s)!"
        else:
            pass
        text_surface = self.font.render (text, True, (55,117,63))
        self.screen.blit(text_surface,(150,50))

    def cutscene(self):
        timer = 0
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()      
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        self.state = "menu_screen"
                        return      
            timer +=1
            if (timer // 30 ) % 2 == 0:
                self.screen.blit(self.level_complete_babydino1, (0,0))
            else:
                self.screen.blit(self.level_complete_babydino2, (0,0))
            pygame.display.update()
            self.clock.tick(60)

    def final_screen(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.K_DOWN:
                    if event.key == pygame.K_SPACE:
                        self.state = "menu_screen"
                        return
            self.screen.blit(self.finalscreen_image, (0,0))
            pygame.display.update()
            self.clock.tick(60)

    def DinoWife_cutscene(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        self.final_screen()
                        self.state = "menu_screen"
                        return
            self.screen.blit(self.level_complete_dinowife, (0,0))
            pygame.display.update()
            self.clock.tick(60)

    def flying_enemy(self):
        y= self.player.pos[1] - 120
        x=self.player.pos[0] + 600
        self.flying_enemies.append(FlyingEnemy((x, y), self.flyingEnemy_image))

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
                    return #exit the backstory screen with any key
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
            speed = 2
            if self.movement_keys['shift']:
                speed = 5
            if self.movement_keys['up']:
                if self.player.jump_count < self.player.max_jumps:
                    self.player.velocity[1] = -15 #jump
                    self.player.jump_count += 1
                self.movement_keys['up'] = False
            if self.movement_keys['down']:
                dy += speed
            if self.movement_keys['left']: # direction movement
                dx -= speed
            if self.movement_keys['right']:
                dx += speed
            
            if self.state == "menu_screen":
                self.menu_screen()
            elif self.state == "ControlsPage":
                self.ControlsPage()
            elif self.state == "LevelsBackground":
                self.LevelsBackground()
            elif self.state == "playing":
                #self.player.update((dx,dy))
                #self.camera.scroll()
                #self.screen.fill((255,255,255))
                self.player.update((dx, dy)) # move player 
                self.camera.scroll() # move cmaer a
                self.screen.fill((255, 255, 255))
                bg_width = self.background_image.get_width()
                bg_x1 = self.bg_scroll - self.camera.offset.x
                bg_x2 = self.bg_scroll + bg_width - self.camera.offset.x #loop
                self.screen.blit(self.background_image, (bg_x1, -self.camera.offset.y))
                self.screen.blit(self.background_image, (bg_x2, -self.camera.offset.y))
            #self.screen.blit(self.background_image, (self.bg_scroll, 0))
            #self.screen.blit(self.background_image, (self.bg_scroll + bg_width, 0))
                if abs(self.bg_scroll) > bg_width: #abs ref# 
                    self.bg_scroll = 0 # reset scroll
            #self.screen.blit(self.floor_image, (0, 380))            
            #self.screen.blit(self.floor_image, (-self.camera.offset.x, 380 - self.camera.offset.y))
                self.draw_tiled_floor()
                for platform in self.platforms:
                    self.screen.blit(self.platform_image, (platform.x - self.camera.offset.x, platform.y - self.camera.offset.y))
                for dinonest in self.dinonest:
                    self.screen.blit(self.dinonest_image, (dinonest.x - self.camera.offset.x, dinonest.y - self.camera.offset.y))
                for dino in self.sleepy_dino:
                    dino.update()
                    dino.render(self.screen, self.camera)#dino.render(self.screen, self.camera.offset)
                
                for babydino in self.babydino:
                    babydino.update()
                    babydino.render(self.screen, self.camera)
                for babydino in self.babydino[:]: #copy of list
                    if self.player.rect.colliderect(babydino.rect):
                        self.babydino.remove(babydino)
                        self.babydino_remaining -=1
                for dinowife in self.dinowife:
                    dinowife.update()
                    dinowife.render(self.screen, self.camera)
                for dinowife in self.dinowife[:]:
                    if self.player.rect.colliderect(dinowife.rect):
                        self.dinowife.remove(dinowife)
                        self.dinowife_remaining -=1

                for dinonest in self.dinonest:
                    if self.player.rect.colliderect(dinonest):
                        if self.babydino_remaining == 0 and self.dinowife_remaining == 0:
                            if self.current_level == 1 or self.current_level == 2:
                                self.cutscene()
                            elif self.current_level == 3:
                                self.DinoWife_cutscene()

                for enemy in self.flying_enemies:
                    enemy.update()
                    enemy.render(self.screen, self.camera)

                for enemy in self.flying_enemies[:]:
                    if enemy.collides_with(self.player.rect):
                        self.game_over_screen()
                        self.__init__()
                        self.run()
                        return
                self.flying_enemy_timer += 1
                if self.flying_enemy_timer > 200:
                        if self.flying_enemy_count < self.flying_enemy_limit:
                            self.flying_enemy() 
                            self.flying_enemy_count += 1
                            self.flying_enemy_timer = 0 

                for enemy in self.sleepy_dino:
                    enemy.update()
                    if enemy.collides_with(self.player.rect): 
                        self.game_over_screen() 
                        self.__init__()
                        self.run()
                        return
                self.player.render(self.screen, self.camera)
                self.objective()
            #print("Player rect:", self.player.rect)
            #print("Enemy rect:", sleepy_dino.rect)
            #print("Collision?", sleepy_dino.collides_with(self.player.rect))   #collision tester
            self.bg_scroll += self.bg_speed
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
        for event in pygame.event.get(): # keyboard input 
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

                if event.key == pygame.K_SPACE:
                    if self.state != "playing":
                        self.state = "menu_screen" # to exit game over an cutsecene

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