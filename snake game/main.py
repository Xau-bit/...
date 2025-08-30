import pygame, sys, random
from pygame.math import Vector2

pygame.init()

BG_COLOR = (173, 204, 96)
SNAKE_COLOR = (43, 51, 24)

cell_size = 30
number_of_cells = 25

class Food:
   def __init__(self):
     self.position = Vector2(24, 24)
    
   def draw(self):
     food_rect = pygame.Rect(self.position.x * cell_size, self.position.y * cell_size, cell_size, cell_size)
     pygame.draw.rect(screen, SNAKE_COLOR, food_rect)

screen = pygame.display.set_mode((cell_size*number_of_cells, cell_size*number_of_cells))

pygame.display.set_caption("Retro Snakes")

clock = pygame.time.Clock()

food = Food()

while True:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      pygame.quit()
      sys.exit()
  
  # Drawing
  screen.fill(BG_COLOR)
  food.draw()
  
  pygame.display.update()
  clock.tick(60)