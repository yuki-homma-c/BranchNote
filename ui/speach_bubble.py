import pyxel
import PyxelUniversalFont as puf


class SpeechBubble:
    def __init__(
        self,
        x=280,
        y=20,
        w=250,
        h=480,
        text="ごきげんよう！ごきげんはいかがでしょうか？今日は何をしますか？",
        font_size=16,
    ):
        self.font = puf.Writer("IPA_PGothic.ttf")
        self.x, self.y, self.w, self.h = x, y, w, h
        self.text = text
        self.font_size = font_size

    def wrap_text(self):
        if "\n" in self.text:
            return self.text

        wrapped_lines = []
        max_width = self.w - 8
        current_line = ""

        for char in list(self.text):
            if len(current_line) * self.font_size < max_width:
                current_line += char
            else:
                wrapped_lines.append(current_line)
                current_line = char

        if current_line:
            wrapped_lines.append(current_line)

        return "\n".join(wrapped_lines)

    def update(self):
        pass

    def draw(self):
        pyxel.rect(self.x, self.y, self.w, self.h, pyxel.COLOR_WHITE)
        pyxel.rectb(self.x, self.y, self.w, self.h, pyxel.COLOR_BLACK)

        fonts = self.wrap_text().split("\n")

        for i, line in enumerate(fonts):
            self.font.draw(
                x=self.x + 8,
                y=self.y + 12 + i * (self.font_size + 4),
                text=line,
                font_size=self.font_size,
                font_color=pyxel.COLOR_BLACK,
            )


class CommandBubble(SpeechBubble):
    def __init__(
        self,
        x=40,
        y=40,
        w=200,
        h=80,
        text=" A:登録   Z:決定   X:戻る\n       Q:終了",
        font_size=16,
    ):
        super().__init__(x, y, w, h, text, font_size)
        self.text = text
