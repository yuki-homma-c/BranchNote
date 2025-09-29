import pyxel
import PyxelUniversalFont as puf


class SpeechBubble:
    def __init__(self, x=280, y=20, w=250, h=480, text="ごきげんよう！"):
        self.font = puf.Writer("IPA_PGothic.ttf")
        self.x, self.y, self.w, self.h = x, y, w, h
        self.text = text

    def update(self):
        pass

    def draw(self):
        pyxel.rect(self.x, self.y, self.w, self.h, pyxel.COLOR_WHITE)
        pyxel.rectb(self.x, self.y, self.w, self.h, pyxel.COLOR_BLACK)
        self.font.draw(
            x=self.x + 8,
            y=self.y + 12,
            text=self.text,
            font_size=28,
            font_color=pyxel.COLOR_BLACK,
        )


class CommandBubble(SpeechBubble):
    def __init__(self, x=40, y=40, w=200, h=80, text="Q:終了\nZ:決定\nX:戻る"):
        super().__init__(x, y, w, h, text)
        self.text = text
