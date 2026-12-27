import arcade
from player import Player
from settings import *


class GameView(arcade.View):
    """Основное игровое представление"""

    def __init__(self):
        super().__init__()
        self.player_list = arcade.SpriteList()
        self.platform_list = arcade.SpriteList()

        self.player = Player(150, 180)
        self.player_list.append(self.player)
        self.create_platforms()
        self.physics_engine = arcade.PhysicsEnginePlatformer(self.player, walls=self.platform_list,
                                                             gravity_constant=GRAVITY)

    def create_platforms(self):
        """Создаёт платформы игрового уровня"""

        ground = arcade.SpriteSolidColor(width=WINDOW_WIDTH, height=GROUND_HEIGHT, center_x=WINDOW_WIDTH // 2,
                                         center_y=GROUND_HEIGHT // 2, color=PLATFORM_COLOR)
        self.platform_list.append(ground)
        platforms = [
            (400, 220, 300, 30),
            (800, 370, 300, 30),
            (1200, 250, 300, 30),
            (1550, 430, 280, 30),
            (1800, 600, 240, 30),
        ]
        for x, y, width, height in platforms:
            platform = arcade.SpriteSolidColor(width=width, height=height, center_x=x, center_y=y, color=PLATFORM_COLOR)
            self.platform_list.append(platform)

    def on_show_view(self):
        self.window.background_color = BACKGROUND_COLOR

    def on_draw(self):
        self.clear()
        self.platform_list.draw()
        if self.player.dash_effect_timer > 0:
            start = self.player.dash_effect_start
            end = self.player.dash_effect_end
            arcade.draw_line(start[0], start[1], end[0], end[1], ACCENT_COLOR, line_width=5)
            arcade.draw_circle_filled(start[0], start[1], 8, ACCENT_COLOR)
        self.player_list.draw()
        arcade.draw_text("VOIDWALKER", 50, WINDOW_HEIGHT - 65, TEXT_COLOR, font_size=26, bold=True)
        arcade.draw_text("A / D - MOVE", 50, WINDOW_HEIGHT - 105, ACCENT_COLOR, font_size=17)
        arcade.draw_text("W / SPACE - JUMP", 50, WINDOW_HEIGHT - 135, ACCENT_COLOR, font_size=17)
        arcade.draw_text("E / SHIFT - VOID DASH", 50, WINDOW_HEIGHT - 165, ACCENT_COLOR, font_size=17)
        arcade.draw_text(f"VOID CHARGES: {self.player.dash_charges}/{MAX_DASHER_CHARGES}", WINDOW_WIDTH - 350,
                         WINDOW_HEIGHT - 65, TEXT_COLOR, font_size=22, bold=True)

    def on_update(self, delta_time):
        self.player.update_movement()
        self.physics_engine.update()
        self.player.update_effects(delta_time)

    def on_key_press(self, key, modifiers):
        if key == arcade.key.A or key == arcade.key.LEFT:
            self.player.move_left()

        elif key == arcade.key.D or key == arcade.key.RIGHT:
            self.player.move_right()

        elif key == arcade.key.W or key == arcade.key.SPACE:
            self.player.jump(self.physics_engine)

        elif key in (arcade.key.E, arcade.key.LSHIFT, arcade.key.RSHIFT):
            self.player.void_dash(self.platform_list, WINDOW_WIDTH)

    def on_key_release(self, key, modifiers):
        if key == arcade.key.A or key == arcade.key.LEFT:
            self.player.stop_left()

        elif key == arcade.key.D or key == arcade.key.RIGHT:
            self.player.stop_right()
