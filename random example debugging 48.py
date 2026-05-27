import pygame
import random
import sys
import pygame
import random
import sys
pygame.init()
rows, cols = 30, 48
cell = 20
margin = 1

fps_r = 12
fps = 60
WIDTH, HEIGHT = 600, 600
SQUARE_SIZE = WIDTH // cols
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Conway's Game of Life")
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRID_COLOR = (200, 200, 200)
font = pygame.font.SysFont(None, 100)
board = [""] * 9

def draw_grid():
    SCREEN.fill(BLACK)
    for y in range(0,cols):
        y += 2
        pygame.draw.line(SCREEN, GRID_COLOR, (SQUARE_SIZE, 0), (SQUARE_SIZE, HEIGHT), 2)
        pygame.draw.line(SCREEN, GRID_COLOR, (y * SQUARE_SIZE, 0), (y * SQUARE_SIZE, HEIGHT), 2)
    for x in range(0,cols):
        x += 2
        pygame.draw.line(SCREEN, GRID_COLOR, (0, SQUARE_SIZE), (WIDTH, SQUARE_SIZE), 2)
        pygame.draw.line(SCREEN, GRID_COLOR, (0, x * SQUARE_SIZE), (WIDTH, x * SQUARE_SIZE), 2)

def draw_marks():
    for i, mark in enumerate(board):
        if mark:
            x = (i % rows) * SQUARE_SIZE + SQUARE_SIZE // 2
            y = (i // cols) * SQUARE_SIZE + SQUARE_SIZE // 2
            text = font.render(mark, True, WHITE)
            text_rect = text.get_rect(center=(x, y))
            SCREEN.blit(text, text_rect)

running = True
while running:
    draw_grid()
    draw_marks()
    pygame.display.flip()
    
def cell_counting(draw_grid):
    while True:
        cell_count = random.randint(0,1440)
        cell_count1 = 0
        rand.int
        for row in grid:
            for live in row:
                if live:
                    cell_count +=1
                else:
                    pass
                
                
                
                
                