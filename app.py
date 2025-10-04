import pyxel
import threading
import random
from temp.foreground import *
from temp.register import init_db
from ui.speach_bubble import CommandBubble, SpeechBubble
from ui.text_field import text_field


class BranchNoteApp:
    WIN_W, WIN_H = 560, 520
    SPR_W, SPR_H = 256, 256
    PLAYER_X = 8
    PLAYER_Y = WIN_H - SPR_H

    ASSETS = ["assets/think256256.png", "assets/default256256.png"]

    def __init__(
        self,
        title: str = "BranchNote",
        bg_path: str = "assets/background.png",
        sprite_path: str | None = None,
    ):
        if sprite_path is None:
            sprite_path = random.choice(self.ASSETS)
        pyxel.init(self.WIN_W, self.WIN_H, title=title)
        threading.Thread(
            target=keep_topmost_when_not_minimized, args=(title,), daemon=True
        ).start()
        pyxel.mouse(True)

        self.bg_img = pyxel.Image(self.WIN_W, self.WIN_H)
        self.bg_img.load(0, 0, bg_path)

        self.cla_img = pyxel.Image(self.SPR_W, self.SPR_H)
        self.cla_img.load(0, 0, sprite_path)

        self.sprite_key = self.cla_img.pget(1, 1)

        self.bubble = SpeechBubble()
        self.command_bubble = CommandBubble()

        pyxel.run(self.update, self.draw)

    def update(self):
        if pyxel.btnp(pyxel.KEY_Q):
            pyxel.quit()
        if pyxel.btnp(pyxel.KEY_A):
            text_field()

    def draw(self):
        pyxel.cls(0)
        # 背景
        pyxel.blt(0, 0, self.bg_img, 0, 0, self.WIN_W, self.WIN_H, None)
        # キャラクター

        pyxel.blt(
            self.PLAYER_X,
            self.PLAYER_Y,
            self.cla_img,
            0,
            0,
            self.SPR_W,
            self.SPR_H,
            self.sprite_key,
        )

        self.bubble.draw()
        self.command_bubble.draw()


if __name__ == "__main__":
    init_db()
    BranchNoteApp()
