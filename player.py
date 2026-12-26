import arcade
from settings import *


class Player(arcade.SpriteSolidColor):
    def __init__(self, x, y):
        super().__init__(width=PLAYER_WIDTH, height=PLAYER_HEIGHT, center_x=x, center_y=y, color=PLAYER_COLOR)
        self.left_pressed = False
        self.right_pressed = False

    def update_movement(self):
        """обновление горизонтальной скорости персонажа"""

        if self.left_pressed and not self.right_pressed:
            self.change_x = -PLAYER_SPEED
        elif self.right_pressed and not self.left_pressed:
            self.change_x = PLAYER_SPEED
        else:
            self.change_x = 0

    def jump(self, physic_engine):
        if physic_engine.can_jump():
            self.change_y = PLAYER_JUMP_SPEED

    def move_left(self):
        self.left_pressed = True

    def move_right(self):
        self.right_pressed = True

    def stop_left(self):
        self.left_pressed = False

    def stop_right(self):
        self.right_pressed = False