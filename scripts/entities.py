import pygame

class PhysicsEntity:
    def __init__(self, game, e_type, pos, size):
        self.frame = 0 
        self.animation_timer = 0 
        self.animation_speed = 10
        self.game = game 
        self.type = e_type
        self.pos = list(pos)
        self.size = size 
        self.velocity = [0, 0]
        self.direction = 'right'
        self.last_direction = 'right' 
        self.rect = pygame.Rect(pos[0], pos[1], size[0], size[1])
        self.on_ground = False
        self.jump_count = 0 
        self.max_jumps = 2

    def update(self, movement=(0, 0)):
        dx, dy = movement


        gravity = 0.75   
        max_fall_speed = 5

        self.velocity[1] += gravity
        if self.velocity[1] > max_fall_speed:
            self.velocity[1] = max_fall_speed

        self.velocity[0] = dx
        dy += self.velocity[1]


        self.pos[0] += self.velocity[0]
        self.pos[1] += dy

        screen_width, screen_height = 515, 450
        self.pos[0] = max(0, min(self.pos[0], screen_width - self.size[0]))
        if self.pos[1] > screen_height - self.size[1]:
            self.pos[1] = screen_height - self.size[1]
            self.velocity[1] = 0  
            self.on_ground = True
            self.jump_count = 0 
        else:
            self.on_ground = False

        if self.velocity[0] > 0:
            self.direction = 'right'
            self.last_direction = 'right'
        elif self.velocity[0] < 0:
            self.direction = 'left'
            self.last_direction = 'left'
        elif self.velocity[1] < 0:
            self.direction = 'up'
        elif self.velocity[1] > 0:
            self.direction = 'down'

        if self.velocity[0] != 0 or self.velocity[1] != 0:
            self.animation_timer += 1
            if self.animation_timer >= self.animation_speed:
                self.animation_timer = 0
                self.frame = (self.frame + 1) % 2
        else:
            self.frame = 0

            if dx != 0:
                if dx > 0:
                    self.direction = 'right'
                    self.last_direction = 'right'
                elif dx < 0:
                    self.direction = 'left'
                    self.last_direction = 'left'
            elif dy > 0:
                self.direction = 'down'
            elif dy < 0:
                self.direction = 'up'
            
            self.pos[0] += dx
            self.pos[1] += dy

            screen_width, screen_height = 515,450

            self.pos[0] = max(0, min(self.pos[0], screen_width - self.size[1]))
            self.pos[1] = max(0, min(self.pos[1], screen_height - self.size[1]))
            
            if dx != 0 or dy != 0:
                self.animation_timer += 1
                if self.animation_timer >= self.animation_speed:
                    self.animation_timer = 0
                    self.frame = (self.frame + 1) % 2
            else:
                self.frame = 0
        
        self.rect.topleft = (self.pos[0], self.pos[1])
    


    def render(self, surf):
        try:
            keys = self.game.movement_keys
            image = self.game.assets['player_idle']
            draw_pos = [self.pos[0], self.pos[1] - image.get_height()]
            flip_horizontal = False
                
            if keys['down'] and (keys['left'] or keys['right']):
                image_list = self.game.assets['player_walk_down']
                image = image_list[self.frame]
                draw_pos = [self.pos[0], self.pos[1] - image.get_height()]
                flip_horizontal = keys['left']
            elif keys['up']:
                image = self.game.assets['player_up']
                draw_pos = [self.pos[0], self.pos[1] - image.get_height()]
                flip_horizontal = keys['left']
            elif keys['down']:
                image = self.game.assets['player_down']
                draw_pos = [self.pos[0], self.pos[1] - image.get_height()]

            elif keys['left']:
                image_list = self.game.assets['player_left']
                image = image_list[self.frame]
                draw_pos = [self.pos[0], self.pos[1] - image.get_height()]
                flip_horizontal = True
            elif keys['right']:
                image_list = self.game.assets['player_right']
                image = image_list[self.frame]
                draw_pos = [self.pos[0], self.pos[1] - image.get_height()]
                flip_horizontal = False
            elif self.velocity[1] < 0:
                image = self.game.assets['player_up']
                draw_pos = [self.pos[0], self.pos[1] - image.get_height()]
                flip_horizontal = (self.last_direction == 'left')           
            else:
                image = self.game.assets['player_idle']
                draw_pos = [self.pos[0], self.pos[1] - image.get_height()]
                flip_horizontal = (self.last_direction == 'left')
            
            if flip_horizontal:
                image = pygame.transform.flip(image, True, False)
            surf.blit(image, draw_pos)





        except Exception as e:
            print(f"Render error: {e}")
            pygame.draw.rect(surf, (255, 0, 0), (self.pos[0], self.pos[1] - self.size[1], self.size[0], self.size[1]))
    
