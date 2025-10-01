import pyxel
import sys
import threading

sys.path.append("./temp")
from register import init_db
from foreground import foreground_window

sys.path.append("./ui")
from speach_bubble import *


class BranchNoteApp:
    WIN_W, WIN_H = 560, 520
    SPR_W, SPR_H = 256, 256
    PLAYER_X = 8
    PLAYER_Y = WIN_H - SPR_H

    def __init__(
        self,
        title: str = "BranchNote",
        bg_path: str = "assets/background.png",
        sprite_path: str = "assets/character_icon_256x256.png",
    ):
        pyxel.init(self.WIN_W, self.WIN_H, title=title)
        threading.Thread(
            target=foreground_window(), args=(title,), daemon=True
        ).start()
        pyxel.mouse(True)

        self.bg_img = pyxel.Image(self.WIN_W, self.WIN_H)
        self.bg_img.load(0, 0, bg_path)

        self.cla_img = pyxel.Image(self.SPR_W, self.SPR_H)
        self.cla_img.load(0, 0, sprite_path)

        self.sprite_key = self.cla_img.pget(0, 0)

        self.bubble = SpeechBubble()
        self.command_bubble = CommandBubble()

        pyxel.run(self.update, self.draw)

    def update(self):
        if pyxel.btnp(pyxel.KEY_Q):
            pyxel.quit()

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
