import math
import arcade
from settings import *


class Player(arcade.SpriteSolidColor):
    def __init__(self, x, y):
        super().__init__(width=PLAYER_WIDTH, height=PLAYER_HEIGHT, center_x=x, center_y=y, color=PLAYER_COLOR)

        self.left_pressed = False
        self.right_pressed = False

        self.faction_direction = 1
        self.dash_charges = MAX_DASHER_CHARGES
        self.dash_effect_timer = 0
        self.dash_charge_start = None
        self.dash_charge_end = None

        self.animation_timer = 0
        self.base_color = PLAYER_COLOR

    def update_animation(self, delta_time):
        self.animation_timer += delta_time

        if abs(self.change_x) > 0:
            pulse = math.sin(self.animation_timer * 10) * 15
        else:
            pulse = math.sin(self.animation_timer * 3) * 5

        red = max(0, min(255, int(self.base_color[0] + pulse)))
        green = max(0, min(255, int(self.base_color[1] + pulse)))
        blue = max(0, min(255, int(self.base_color[2] + pulse)))
        self.color = (red, green, blue)

    def update_movement(self):
        """обновление горизонтальной скорости персонажа"""

        if self.left_pressed and not self.right_pressed:
            self.change_x = -PLAYER_SPEED
            self.faction_direction = -1
        elif self.right_pressed and not self.left_pressed:
            self.change_x = PLAYER_SPEED
            self.faction_direction = 1
        else:
            self.change_x = 0

    def jump(self, physic_engine):
        if physic_engine.can_jump():
            self.change_y = PLAYER_JUMP_SPEED

    def void_dash(self, platform_list, world_width):
        """Телепортация"""

        if self.dash_charges <= 0:
            return False

        old_x = self.center_x
        old_y = self.center_y
        new_x = old_x + self.faction_direction * DASH_DISTANCE
        half_width = self.width / 2

        if not half_width <= new_x <= world_width - half_width:
            return False

        self.center_x = new_x
        collisions = arcade.check_for_collision_with_list(self, platform_list)

        if collisions:
            self.center_x = old_x
            return False

        self.change_x = 0
        self.change_y = 0
        self.dash_charges -= 1
        self.dash_effect_start = (old_x, old_y)
        self.dash_effect_end = (new_x, old_y)
        self.dash_effect_timer = DASH_EFFECT_DURATION
        return True

    def recharge_dash(self, amount=1):
        """Восстановление зарядов"""

        self.dash_charges = min(self.dash_charges + amount, MAX_DASHER_CHARGES)

    def restore_dash_charges(self):
        self.dash_charges = MAX_DASHER_CHARGES

    def update_effects(self, delta_time):
        """Обновление визуальных эффектов"""

        if self.dash_effect_timer > 0:
            self.dash_effect_timer -= delta_time

    def move_left(self):
        self.left_pressed = True

    def move_right(self):
        self.right_pressed = True

    def stop_left(self):
        self.left_pressed = False

    def stop_right(self):
        self.right_pressed = False
