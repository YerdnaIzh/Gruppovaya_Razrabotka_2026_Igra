import pygame as pg
from konstants import *

MAP1 = [
["w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w"],
["w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w"],
["w", "w", "w", "w", "w", "w", "t", "t", "t", "t", "w", "t", "w", "t", "w", "t", "w", "w", "w", "w", "w", "t", "w", "w", "w", "w", "w", "t", "t", "t"],
["w", "w", "w", "w", "t", "w", "b", "b", "b", "s", "w", "b", "w", "b", "w", "b", "w", "w", "w", "w", "w", "b", "w", "w", "w", "w", "w", "s", "b", "d"],
["w", "w", "w", "w", "b", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w"],
["w", "w", "t", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w"],
["w", "w", "b", "w", "t", "w", "w", "w", "t", "t", "t", "t", "w", "w", "w", "t", "t", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w"],
["w", "w", "w", "w", "b", "w", "w", "w", "b", "s", "b", "b", "w", "w", "w", "b", "b", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w"],
["w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "t", "t", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w"],
["w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "b", "b", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w"],
["w", "w", "w", "w", "w", "w", "w", "t", "t", "t", "w", "w", "w", "t", "t", "t", "t", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w"],
["w", "w", "w", "w", "t", "t", "w", "b", "s", "b", "w", "w", "w", "b", "s", "s", "b", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w"],
["w", "w", "w", "w", "b", "b", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w"],
["w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w", "w"],
["1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1", "1"],
["2", "2", "2", "2", "2", "2", "2", "2", "2", "2", "2", "2", "2", "2", "2", "2", "2", "2", "2", "2", "2", "2", "2", "2", "2", "2", "2", "2", "2", "2"],
["3", "3", "3", "3", "3", "3", "3", "3", "3", "3", "3", "3", "3", "3", "3", "3", "3", "3", "3", "3", "3", "3", "3", "3", "3", "3", "3", "3", "3", "3"],
]


class Tile(pg.sprite.Sprite):
    def __init__(self, coords, image):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect(
            topleft=(coords[0] * TILE_WIDTH, coords[1] * TILE_HEIGHT)
        )


def load_tile_image(path):
    img = pg.image.load(path).convert_alpha()
    return pg.transform.scale(img, (TILE_WIDTH, TILE_HEIGHT))


def create_map(game_map, group: pg.sprite.Group):
    tile_images = {
        "w": load_tile_image("images/wall.png"),
        "t": load_tile_image("images/torch.png"),
        "b": load_tile_image("images/wall-platform-bottom.png"),
        "1": load_tile_image("images/floor1.png"),
        "2": load_tile_image("images/floor2.png"),
        "3": load_tile_image("images/floor3.png"),
        "d": load_tile_image("images/doorway.png"),
        "s": load_tile_image("images/spikes.png"),
    }

    for i in range(len(game_map)):
        for j in range(len(game_map[i])):
            symbol = game_map[i][j]
            if symbol in tile_images:
                t = Tile(coords=[j, i], image=tile_images[symbol])
                group.add(t)