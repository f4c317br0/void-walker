import arcade

from effects import ParticleSystem
from objects import Crystal, Checkpoint, Hazard, Enemy
from player import Player
from settings import *


class GameView(arcade.View):
    """Основное игровое представление"""

    def __init__(self):
        super().__init__()
        self.player_list = arcade.SpriteList()
        self.platform_list = arcade.SpriteList()
        self.crystal_list = arcade.SpriteList()
        self.checkpoint_list = arcade.SpriteList()
        self.hazard_list = arcade.SpriteList()
        self.enemy_list = arcade.SpriteList()

        self.player = Player(150, 180)
        self.particle_system = ParticleSystem()
        self.player_list.append(self.player)


        self.lives = MAX_LIVES
        self.game_over = False

        self.invulnerability_timer = 0

        spawn_y = GROUND_HEIGHT + PLAYER_HEIGHT / 2 + 5
        self.checkpoint_position = (150, spawn_y)
        self.active_checkpoint = None
        self.create_platforms()
        self.create_objects()
        self.physics_engine = arcade.PhysicsEnginePlatformer(self.player, walls=self.platform_list,
                                                             gravity_constant=GRAVITY)

        self.camera = arcade.Camera2D()
        self.gui_camera = arcade.Camera2D()
        self.camera.position = (WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2)

    def update_camera(self):
        """Перемещение камеры шоб за игроком двигалась"""

        min_x = WINDOW_WIDTH / 2
        max_x = WORLD_WIDTH - WINDOW_WIDTH / 2
        camera_x = max(min_x, min(self.player.center_x, max_x))
        camera_y = WINDOW_HEIGHT / 2
        self.camera.position = (camera_x, camera_y)

    def create_platforms(self):
        """Создаёт платформы игрового уровня"""

        ground = arcade.SpriteSolidColor(width=WORLD_WIDTH, height=GROUND_HEIGHT, center_x=WORLD_WIDTH // 2,
                                         center_y=GROUND_HEIGHT // 2, color=PLATFORM_COLOR)
        self.platform_list.append(ground)
        platforms = [
            (400, 220, 300, 30),
            (800, 370, 300, 30),
            (1200, 250, 300, 30),
            (1550, 430, 280, 30),
            (1800, 600, 240, 30),
            (2150, 250, 300, 30),
            (2500, 400, 300, 30),
            (2850, 300, 300, 30),
            (3200, 480, 300, 30),
            (3550, 350, 300, 30),
            (3850, 550, 250, 30),
        ]
        for x, y, width, height in platforms:
            platform = arcade.SpriteSolidColor(width=width, height=height, center_x=x, center_y=y, color=PLATFORM_COLOR)
            self.platform_list.append(platform)

    def create_objects(self):
        """Размещение к.т. и кристаллов и т.д."""

        crystal_positions = [(400, 270), (800, 420), (1200, 300), (1600, 480)]
        for x, y in crystal_positions:
            crystal = Crystal(x, y)
            self.crystal_list.append(crystal)
        checkpoint_positions = [(650, GROUND_HEIGHT + 36), (1400, GROUND_HEIGHT + 36)]
        for x, y in checkpoint_positions:
            checkpoint = Checkpoint(x, y)
            self.checkpoint_list.append(checkpoint)
        hazard_positions = [(500, GROUND_HEIGHT + 12), (1050, GROUND_HEIGHT + 12), (1750, GROUND_HEIGHT + 12)]
        for x, y in hazard_positions:
            self.hazard_list.append(Hazard(x, y))
        self.enemy_list.append(Enemy(900, GROUND_HEIGHT + 22, 850, 1050))
        self.enemy_list.append(Enemy(1500, GROUND_HEIGHT + 22, 1450, 1650))

    def collect_crystals(self):
        """Собирание кристаллов"""

        collected = arcade.check_for_collision_with_list(self.player, self.crystal_list)
        for crystal in collected:
            self.player.recharge_dash()
            self.particle_system.emit(crystal.center_x, crystal.center_y, (80, 255, 190), 18, 200)
            self.crystal_list.remove(crystal)

    def activate_checkpoints(self):
        """Активация чекпоинтов"""

        touched = arcade.check_for_collision_with_list(self.player, self.checkpoint_list)
        for checkpoint in touched:
            if checkpoint.is_active:
                continue

            if self.active_checkpoint is not None:
                self.active_checkpoint.is_active = False
                self.active_checkpoint.color = (120, 100, 180)
            checkpoint.activate()
            self.active_checkpoint = checkpoint
            spawn_y = GROUND_HEIGHT + PLAYER_HEIGHT / 2 + 5
            self.checkpoint_position = (checkpoint.center_x, spawn_y)
            self.player.restore_dash_charges()

    def respawn_player(self):
        """Возвращает к к.т."""

        self.player.center_x = self.checkpoint_position[0]
        self.player.center_y = self.checkpoint_position[1]

        self.player.change_x = 0
        self.player.change_y = 0

        self.player.restore_dash_charges()

        self.invulnerability_timer = INVULNERABILITY_DURATION

    def take_damage(self):
        """дамаг и респавн"""

        if self.invulnerability_timer > 0 or self.game_over:
            return

        self.lives -= 1
        self.particle_system.emit(self.player.center_x, self.player.center_y, (255, 65, 95), 20, 220)
        if self.lives <= 0:
            self.lives = 0
            self.game_over = True
            return
        self.respawn_player()

    def check_hazards(self):
        """Столкновение с ловушками"""

        if self.invulnerability_timer > 0:
            return

        hazard_collisions = arcade.check_for_collision_with_list(self.player, self.hazard_list)
        enemy_collisions = arcade.check_for_collision_with_list(self.player, self.enemy_list)
        if hazard_collisions or enemy_collisions:
            self.take_damage()

    def restart_game(self):
        """Если сдохли"""
        self.window.show_view(GameView())

    def on_show_view(self):
        self.window.background_color = BACKGROUND_COLOR

    def on_draw(self):
        self.clear()

        if self.game_over:
            self.gui_camera.use()
            arcade.draw_text("GAME OVER", WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2, GAME_OVER_COLOR, font_size=64,
                             anchor_x="center", bold=True)
            arcade.draw_text("PRESS R TO RESTART", WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 30, GAME_OVER_COLOR,
                             font_size=24,
                             anchor_x="center", bold=True)
            return
        self.camera.use()

        self.platform_list.draw()
        self.crystal_list.draw()
        self.checkpoint_list.draw()
        self.hazard_list.draw()
        self.enemy_list.draw()
        self.particle_system.draw()

        if self.player.dash_effect_timer > 0:
            start = self.player.dash_effect_start
            end = self.player.dash_effect_end
            arcade.draw_line(start[0], start[1], end[0], end[1], ACCENT_COLOR, line_width=5)
            arcade.draw_circle_filled(start[0], start[1], 8, ACCENT_COLOR)
        if self.invulnerability_timer <= 0:
            self.player_list.draw()
        elif int(self.invulnerability_timer * 10) % 2 == 0:
            self.player_list.draw()

        self.gui_camera.use()

        arcade.draw_text("VOIDWALKER", 50, WINDOW_HEIGHT - 65, TEXT_COLOR, font_size=26, bold=True)
        arcade.draw_text("A / D MOVE", 50, WINDOW_HEIGHT - 105, ACCENT_COLOR, font_size=26)
        arcade.draw_text("W / SPACE - JUMP", 50, WINDOW_HEIGHT - 135, ACCENT_COLOR, font_size=17)
        arcade.draw_text("E / SHIFT - VOID DASH", 50, WINDOW_HEIGHT - 165, ACCENT_COLOR, font_size=17)
        arcade.draw_text(f"VOID CHARGES: {self.player.dash_charges}/{MAX_DASHER_CHARGES}", WINDOW_WIDTH - 350,
                         WINDOW_HEIGHT - 65, TEXT_COLOR, font_size=22, bold=True)
        arcade.draw_text(f"LIVES: {self.lives}/{MAX_LIVES}", WINDOW_WIDTH - 350, WINDOW_HEIGHT - 105, HEART_COLOR,
                         font_size=22, bold=True)

    def on_update(self, delta_time):
        if self.game_over:
            return
        self.particle_system.update(delta_time)
        self.player.update_animation(delta_time)
        self.player.update_movement()
        self.physics_engine.update()
        self.update_camera()
        self.player.update_effects(delta_time)
        if self.invulnerability_timer > 0:
            self.invulnerability_timer -= delta_time
        self.collect_crystals()
        self.activate_checkpoints()
        for enemy in self.enemy_list:
            enemy.update_patrol(delta_time)
        self.check_hazards()

    def on_key_press(self, key, modifiers):
        if self.game_over:
            if key == arcade.key.R:
                self.restart_game()
            return
        if key == arcade.key.A or key == arcade.key.LEFT:
            self.player.move_left()

        elif key == arcade.key.D or key == arcade.key.RIGHT:
            self.player.move_right()

        elif key == arcade.key.W or key == arcade.key.SPACE:
            self.player.jump(self.physics_engine)

        elif key in (arcade.key.E, arcade.key.LSHIFT, arcade.key.RSHIFT):
            dash_successful = self.player.void_dash(self.platform_list, WORLD_WIDTH)
            if dash_successful:
                self.particle_system.emit(self.player.center_x, self.player.center_y, (155, 95, 255), 24, 250)

    def on_key_release(self, key, modifiers):
        if self.game_over:
            return

        if key == arcade.key.A or key == arcade.key.LEFT:
            self.player.stop_left()

        elif key == arcade.key.D or key == arcade.key.RIGHT:
            self.player.stop_right()
