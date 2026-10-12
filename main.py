import arcade
import arcade.gui

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "IASE Assignment G7"

BACKGROUND = (25, 28, 35, 255)

class MainMenuView(arcade.View):
    def __init__(self):
        super().__init__()

        self.ui_manager = arcade.gui.UIManager()
        self.ui_manager.enable()

        self.particle_button = arcade.gui.UIFlatButton(
            text="Particle Smoke",
            width=300,
            height=55,
        )

        self.procedural_button = arcade.gui.UIFlatButton(
            text="Generative Smoke",
            width=300,
            height=55,
        )

        self.fire_button = arcade.gui.UIFlatButton(
            text="Generative Fire",
            width=300,
            height=55,
        )

        # @self.particle_button.event("on_click")
        # def on_particle_click(event):
        #     self.window.show_view(ParticleSmokeView())

        # @self.procedural_button.event("on_click")
        # def on_procedural_click(event):
        #     self.window.show_view(generativeSmokeView())

        # @self.fire_button.event("on_click")
        # def on_fire_click(event):
        #     self.window.show_view(ParticleFireView())

        self.ui_manager.add(self.particle_button)
        self.ui_manager.add(self.procedural_button)
        self.ui_manager.add(self.fire_button)

    def on_draw(self):
        self.clear()

        arcade.draw_text(
            "Gourmet Bar",
            SCREEN_WIDTH / 2,
            430,
            arcade.color.WHITE,
            30,
            anchor_x="center",
            bold=True,
        )

        arcade.draw_text(
            "A normal experience of dining!",
            SCREEN_WIDTH / 2,
            385,
            (190, 195, 205),
            17,
            anchor_x="center",
        )

        self.ui_manager.draw()

    def on_show_view(self):
        arcade.set_background_color(BACKGROUND)
        self.ui_manager.enable()

        self.particle_button.center_x = SCREEN_WIDTH / 2
        self.particle_button.center_y = 300

        self.procedural_button.center_x = SCREEN_WIDTH / 2
        self.procedural_button.center_y = 220

        self.fire_button.center_x = SCREEN_WIDTH / 2
        self.fire_button.center_y = 140

    def on_hide_view(self):
        self.ui_manager.disable()

window = arcade.Window(
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    SCREEN_TITLE,
)

window.show_view(MainMenuView())
arcade.run()