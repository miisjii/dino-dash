import pygame
vec = pygame.math.Vector2
from abc import ABC

class Camera:
    def __init__(self, player):
        self.player = player
        self.offset = vec(0, 0)
        self.offset_float = vec(0, 0)
        self.DISPLAY_W, self.DISPLAY_H = 640, 480

        player_ground_y = 380
        camera_y_offset = 80
        self.CONST = vec(-self.DISPLAY_W / 2 + player.rect.w / 2, -player_ground_y + camera_y_offset)
        self.method = Follow(self, player)


    def setmethod(self, method):
        self.method = method

    def scroll(self):
        self.method.scroll()

class CamScroll(ABC):
    def __init__(self, camera, player):
        self.camera = camera
        self.player = player

class Follow(CamScroll):
    def __init__(self, camera, player):
        super().__init__(camera, player)

    def scroll(self):
        ease_factor = 0.1

        target_x = self.player.rect.x + self.camera.CONST.x
        self.camera.offset_float.x += (target_x - self.camera.offset_float.x) * ease_factor

        self.camera.offset_float.y = 0

        self.camera.offset.x = int(self.camera.offset_float.x)
        self.camera.offset.y = 0

class Border(CamScroll):
    def __init__(self, camera, player):
        super().__init__(camera, player)

    def scroll(self):
        ease_factor = 0.1

        target_x = self.player.rect.x + self.camera.CONST.x
        self.camera.offset_float.x += (target_x - self.camera.offset_float.x) * ease_factor

        # Lock Y axis
        self.camera.offset_float.y = 0

        self.camera.offset.x = int(self.camera.offset_float.x)
        self.camera.offset.y = 0

        if hasattr(self.player, 'left_border'):
            self.camera.offset.x = max(self.player.left_border, self.camera.offset.x)
        if hasattr(self.player, 'right_border'):
            self.camera.offset.x = min(self.camera.offset.x, self.player.right_border - self.camera.DISPLAY_W)

class Auto(CamScroll):
    def __init__(self, camera, player):
        super().__init__(camera, player)

    def scroll(self):
        self.camera.offset.x += 1










