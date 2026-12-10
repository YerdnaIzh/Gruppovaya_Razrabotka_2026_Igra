class Dragon:
    def __init__(self, name, color, age):
        self.name = name
        self.color = color
        self.age = age
        self.hunger_level = 0  # Уровень голода

    def breathe_fire(self):
        print(f"{self.name} изрыгает пламя!")

    def eat(self, food):
        if food > 0:
            self.hunger_level -= food
            print(f"{self.name} съел {food} единиц еды. Остаток голода: {self.hunger_level}")
        else:
            print("Недостаточно еды!")

    def grow_older(self, years):
        self.age += years
        print(f"{self.name} стал старше на {years} лет. Возраст: {self.age}")

    # Создаем дракона


my_dragon = Dragon("Змей Горыныч", "красный", 500)

# Выводим информацию о драконе
print(f"\nИмя: {my_dragon.name}")
print(f"Цвет: {my_dragon.color}")
print(f"Возраст: {my_dragon.age} лет")
print(f"Уровень голода: {my_dragon.hunger_level}")

# Действия дракона
my_dragon.breathe_fire()
my_dragon.eat(10)  # Съел 10 единиц еды
my_dragon.grow_older(100)  # Стал старше на 100 лет

# Обновляем информацию
print(f"\nИмя: {my_dragon.name}")
print(f"Цвет: {my_dragon.color}")
print(f"Возраст: {my_dragon.age} лет")
print(f"Уровень голода: {my_dragon.hunger_level}")

вторая часть

import pygame
import random

class Mob(pygame.sprite.Sprite):
    def __init__(self, screen):
        super().__init__()
        self.screen = screen
        # Загружаем изображение врага
        self.image = pygame.image.load('enemy.png').convert_alpha()
        self.rect = self.image.get_rect()
        # Случайная позиция появления сверху
        self.rect.x = random.randint(0, screen.get_width() - self.rect.width)
        self.rect.y = 0
        # Скорость движения вниз
        self.speedy = 5

    def update(self):
        # Двигаем врага вниз
        self.rect.y += self.speedy
        # Если враг вышел за экран, возвращаемся наверх
        if self.rect.y > screen.get_height():
            self.rect.y = 0
            # Случайное новое положение по горизонтали
            self.rect.x = random.randint(0, screen.get_width() - self.rect.width)