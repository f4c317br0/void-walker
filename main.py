import arcade
from settings import *


class VoidwalkerWindow(arcade.Window):

    def __init__(self):
        super().__init__(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE, resizable=False)
        self.background_color = BACKGROUND_COLOR
        self.center_window()

    def on_draw(self):
        self.clear()
        center_x = WINDOW_WIDTH // 2
        center_y = WINDOW_HEIGHT // 2
        arcade.draw_circle_outline(center_x, center_y + 100, 42, ACCENT_COLOR, border_width=3)
        arcade.draw_text("VOIDWALKER", center_x, center_y - 10, TEXT_COLOR, font_size=64, anchor_x="center", bold=True)
        arcade.draw_text('THE VOID IS YOUR PATH', center_x, center_y - 65, PLAYER_COLOR, font_size=20,
                         anchor_x="center")
        arcade.draw_text("PROJECT BUILD 0.1.0", center_x, 75, (100, 105, 125), font_size=14, anchor_x="center")


def main():
    VoidwalkerWindow()
    arcade.run()


if __name__ == "__main__":
    main()
