import pygame as pg
from konstants import *
import map1

pg.init()

screen = pg.display.set_mode((WIDTH, HEIGHT), pg.SCALED | pg.FULLSCREEN)

tiles = pg.sprite.Group()
map1.create_map(map1.MAP1, tiles)

def main():
    while True:
        #1 Обработка ввода пользователя

        for e in pg.event.get():
            if e.type == pg.MOUSEBUTTONDOWN and e.button == 1:
                if e.pos[0] > WIDTH - 50 and e.pos[1] < 50:
                    pg.quit()
                    return

        #2 Обновление состояний

        #3 Отрисовка
        screen.fill("cyan")
        tiles.draw(screen)
        pg.draw.line(screen, "red", (WIDTH - 40, 10), (WIDTH - 10, 40), 3)
        pg.draw.line(screen, "black", (WIDTH - 40, 40), (WIDTH - 10, 10), 3)

        pg.display.update()
        pg.time.delay(1000 // 60)

main()