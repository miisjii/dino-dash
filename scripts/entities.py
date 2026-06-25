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
        idle_image = self.game.assets['player_idle']
        self.current_sprite_size = (idle_image.get_width(), idle_image.get_height())
        self.rect = pygame.Rect(pos[0], pos[1] - self.current_sprite_size[1], self.current_sprite_size[0], self.current_sprite_size[1])#size[0], size[1])
        self.on_ground = False
        self.jump_count = 0 
        self.max_jumps = 2


    def get_current_sprite_and_size(self):
        #Returns both the image and its dimensions
        keys = self.game.movement_keys
        image = self.game.assets['player_idle']
        flip_horizontal = False
        if keys['down'] and (keys['left'] or keys['right']):
            image_list = self.game.assets['player_walk_down']
            image = image_list[self.frame]
            flip_horizontal = keys['left']
        elif keys['up']:
            image = self.game.assets['player_up']
            flip_horizontal = keys['left']
        elif keys['down']:
            image = self.game.assets['player_down']
        elif keys['left']:
            image_list = self.game.assets['player_left']
            image = image_list[self.frame]
            flip_horizontal = True
        elif keys['right']:
            image_list = self.game.assets['player_right']
            image = image_list[self.frame]
            flip_horizontal = False
        elif self.velocity[1] < 0:
            image = self.game.assets['player_up']
            flip_horizontal = (self.last_direction == 'left')           
        else:
            image = self.game.assets['player_idle']
            flip_horizontal = (self.last_direction == 'left')
        sprite_size = (image.get_width(), image.get_height())
        return image, sprite_size, flip_horizontal

    def update_hitbox(self):
        _, sprite_size, _ = self.get_current_sprite_and_size()
        self.current_sprite_size = sprite_size
        self.rect.width = self.current_sprite_size[0]
        self.rect.height = self.current_sprite_size[1]
        self.rect.topleft = (self.pos[0], self.pos[1] - self.current_sprite_size[1])


    def update(self, movement=(0, 0)):
        dx, dy = movement
        gravity = 0.75 
        max_fall_speed = 5
        screen_width, screen_height = 640, 450
        self.velocity[1] += gravity
        if self.velocity[1] > max_fall_speed:
            self.velocity[1] = max_fall_speed
        self.velocity[0] = dx
        dy += self.velocity[1]
        self.pos[0] += self.velocity[0]
        self.pos[1] += dy

        self.update_hitbox()

        screen_width, screen_height = 5000, 450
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
            self.pos[0] += dx
            self.pos[1] += dy
            if dx != 0 or dy != 0:
                self.animation_timer += 1
                if self.animation_timer >= self.animation_speed:
                    self.animation_timer = 0
                    self.frame = (self.frame + 1) % 2
            else:
                self.frame = 0
        self.rect.topleft = (self.pos[0], self.pos[1] - self.current_sprite_size[1])

        self.update_hitbox()

        for platform in self.game.platforms:
            if self.rect.colliderect(platform):
                if self.velocity[1] > 0:
                    self.pos[1] = platform.top+23
                    self.velocity[1] = 0
                    self.on_ground = True
                    self.jump_count = 0
                    self.update_hitbox()
                


    def render(self, surf, camera=None):
        try:
            image, sprite_size, flip_horizontal = self.get_current_sprite_and_size()
            keys = self.game.movement_keys
            image = self.game.assets['player_idle']
            draw_pos = [self.pos[0], self.pos[1] - sprite_size[1]]
            draw_pos = (
                self.pos[0] - (camera.offset.x if camera else 0),
                self.pos[1] - sprite_size[1] - (camera.offset.y if camera else 0))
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
                flip_horizontal = (self.last_direction == 'left')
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
            draw_pos = (self.pos[0] - camera.offset.x if camera else self.pos[0],
                        self.pos[1] - sprite_size[1] - camera.offset.y if camera else self.pos[1] - sprite_size[1])
            if flip_horizontal:
                image = pygame.transform.flip(image, True, False)
            surf.blit(image, draw_pos)
            if camera:
                hitbox_screen = pygame.Rect(
                    self.rect.x - camera.offset.x,
                    self.rect.y - camera.offset.y,
                    self.rect.width,
                    self.rect.height
                )
            else:
                hitbox_screen = self.rect
           # pygame.draw.rect(surf, (255, 0, 0), hitbox_screen, 2)
        except Exception as e: #fallback
            print(f"Render error: {e}")
            pygame.draw.rect(surf, (255, 0, 0), (self.pos[0], self.pos[1] - self.size[1], self.size[0], self.size[1]))
    
