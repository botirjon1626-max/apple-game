from kivy.app import App
from kivy.clock import Clock
from kivy.uix.widget import Widget
from kivy.uix.label import Label
from kivy.graphics import Color, Ellipse, Rectangle
from random import randint


class Game(Widget):

    def init(self, **kwargs):
        super().init(**kwargs)

        self.score = 0
        self.lives = 3
        self.apple_x = 100
        self.apple_y = 500
        self.basket_x = 150
        self.game_over = False

        self.info = Label(
            text="Score: 0    Lives: 3",
            font_size=24,
            size_hint=(1, None),
            height=60,
            pos=(0, 0)
        )

        self.add_widget(self.info)

        Clock.schedule_interval(self.update, 1 / 60)

    def new_apple(self):
        self.apple_x = randint(
            20,
            max(20, int(self.width - 60))
        )
        self.apple_y = self.height - 120

    def update(self, dt):

        if self.game_over:
            return

        self.apple_y -= 5

        # Olma savatga tushsa
        if (
            self.apple_y < 100
            and self.basket_x < self.apple_x
            < self.basket_x + 120
        ):
            self.score += 1
            self.new_apple()

        # Olma tushib ketsa
        if self.apple_y < 0:
            self.lives -= 1
            self.new_apple()

        self.info.text = (
            "Score: " + str(self.score) +
            "    Lives: " + str(self.lives)
        )

        # 3 ta jon tugasa
        if self.lives <= 0:
            self.game_over = True

            self.info.text = (
                "GAME OVER\n"
                "Score: " + str(self.score)
            )

        self.draw_game()

    def draw_game(self):

        self.canvas.clear()

        with self.canvas:

            # Osmon
            Color(0.7, 0.9, 1)

            Rectangle(
                pos=(0, 0),
                size=self.size
            )

            # Sharlar
            Color(1, 0.3, 0.4)

            Ellipse(
                pos=(40, 400),
                size=(60, 70)
            )

            Color(0.3, 0.7, 1)

            Ellipse(
                pos=(150, 500),
                size=(60, 70)
            )

            Color(1, 0.7, 0.2)

            Ellipse(
                pos=(280, 430),
                size=(60, 70)
            )

            # Olma
            Color(0.9, 0.05, 0.05)

            Ellipse(
                pos=(self.apple_x, self.apple_y),
                size=(45, 45)
            )

            Ellipse(
                pos=(self.apple_x + 20, self.apple_y),
                size=(45, 45)
            )

            # Olmaning bargi
            Color(0.1, 0.7, 0.1)

            Ellipse(
                pos=(
                    self.apple_x + 30,
                    self.apple_y + 35
                ),
                size=(25, 12)
            )

            # Savat
            Color(0.6, 0.3, 0.1)

            Rectangle(
                pos=(self.basket_x, 30),
                size=(120, 60)
            )

    def on_touch_down(self, touch):

        if self.game_over:
            return

        # Chap tomonga bosilsa
        if touch.x < self.width / 2:
            self.basket_x -= 80

        # O'ng tomonga bosilsa
        else:
            self.basket_x += 80

        # Savat ekrandan chiqib ketmasin
        self.basket_x = max(
            0,
            min(
                self.basket_x,
                self.width - 120
            )
        )


class AppleGameApp(App):

    def build(self):
        return Game()


AppleGameApp().run()
