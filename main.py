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
            if e.type == pg.QUIT:
                return

        #2 Обновление состояний

        #3 Отрисовка
        screen.fill("cyan")

        tiles.draw(screen)
        pg.display.update()
        pg.time.delay(1000 // 60)

main()