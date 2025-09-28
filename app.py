import pyxel

WIN_W, WIN_H = 560, 520
SPR_W, SPR_H = 256, 256

PLAYER_X = 8
PLAYER_Y = WIN_H - SPR_H

pyxel.init(WIN_W, WIN_H, title="our manual")

bg_img = pyxel.Image(WIN_W, WIN_H)
bg_img.load(0, 0, "assets/background.png")

cla_img = pyxel.Image(SPR_W, SPR_H)
cla_img.load(0, 0, "assets/claris_ref_256.png")


def update():
    if pyxel.btnp(pyxel.KEY_Q):
        pyxel.quit()


def draw():
    pyxel.cls(0)

    pyxel.blt(0, 0, bg_img, 0, 0, WIN_W, WIN_H, None)

    pyxel.blt(PLAYER_X, PLAYER_Y, cla_img, 0, 0, SPR_W, SPR_H, 16)


pyxel.run(update, draw)
