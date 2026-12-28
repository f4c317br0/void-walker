import arcade
from settings import *


class Crystal(arcade.SpriteSolidColor):
    """Кристаллы - возвращают заряды"""

    def __init__(self, x, y):
        super().__init__(width=CRYSTAL_SIZE, height=CRYSTAL_SIZE, center_x=x, center_y=y, color=CRYSTAL_COLOR)


class Checkpoint(arcade.SpriteSolidColor):
    """Контрольные точки"""

    def __init__(self, x, y):
        super().__init__(width=CHECKPOINT_WIDTH, height=CHECKPOINT_HEIGHT, center_x=x, center_y=y,
                         color=CHECKPOINT_COLOR)
        self.is_active = False

    def activate(self):
        """Активация к.т."""
        self.is_active = True
        self.color = ACTIVE_CHECKPOINT_COLOR


class Hazard(arcade.SpriteSolidColor):
    """Ловушки"""

    def __init__(self, x, y):
        super().__init__(width=HAZARD_WIDTH, height=HAZARD_HEIGHT, center_x=x, center_y=y, color=HAZARD_COLOR)

class Enemy(arcade.SpriteSolidColor):
    """Противники патруль"""

    def __init__(self, x, y, left_bound, right_bound):
        super().__init__(width=ENEMY_WIDTH, height=ENEMY_HEIGHT, center_x=x, center_y=y, color=ENEMY_COLOR)
        self.left_bound = left_bound
        self.right_bound = right_bound
        self.direction = 1
        self.speed = ENEMY_SPEED

    def update_patrol(self, delta_time):
        self.center_x += (self.direction * delta_time * self.speed)
        if self.center_x >= self.right_bound:
            self.center_x = self.right_bound
            self.direction = -1

        elif self.center_x <= self.left_bound:
            self.center_x = self.left_bound
            self.direction = 1