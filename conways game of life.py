import pygame
import random
import sys

ROWS, COLS = 90, 200
CELL_SIZE = 15
WIDTH = COLS * CELL_SIZE
HEIGHT = ROWS * CELL_SIZE
FPS_RUNNING = 12
FPS_PAUSED = 60

BG = (18, 18, 20)
GRID_LINE = (60, 60, 70)
ALIVE = (220, 220, 100)

def count_neighbors(grid, r, c):
    count = 0
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            nr, nc = (r + dr) % ROWS, (c + dc) % COLS
            count += grid[nr][nc]
    return count

def next_generation(grid):
    new_grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
    
    for r in range(ROWS):
        for c in range(COLS):
            neighbors = count_neighbors(grid, r, c)
            
            if grid[r][c] == 1:
                new_grid[r][c] = 1 if neighbors in (2, 3) else 0
            else:
                new_grid[r][c] = 1 if neighbors == 3 else 0
    
    return new_grid

def draw_grid(screen, grid):
    screen.fill(BG)
    
    for r in range(ROWS):
        for c in range(COLS):
            rect = pygame.Rect(c * CELL_SIZE, r * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            
            if grid[r][c] == 1:
                pygame.draw.rect(screen, ALIVE, rect)
            
            pygame.draw.rect(screen, GRID_LINE, rect, 1)

def random_grid(density=0.3):
    return [[1 if random.random() < density else 0 for _ in range(COLS)] for _ in range(ROWS)]

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Conway's Game of Life - Space: Pause, R: Random, P: Paint")
    
    clock = pygame.time.Clock()
    grid = random_grid()
    paused = True
    painting = False
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    paused = not paused
                elif event.key == pygame.K_r:
                    grid = random_grid()
                elif event.key == pygame.K_c:
                    grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]
                elif event.key == pygame.K_p:
                    painting = not painting
                    paused = True
                elif event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                c = pos[0] // CELL_SIZE
                r = pos[1] // CELL_SIZE
                if 0 <= r < ROWS and 0 <= c < COLS:
                    grid[r][c] = 1 if event.button == 1 else 0
            
            if event.type == pygame.MOUSEMOTION and painting:
                if pygame.mouse.get_pressed()[0]:
                    pos = pygame.mouse.get_pos()
                    c = pos[0] // CELL_SIZE
                    r = pos[1] // CELL_SIZE
                    if 0 <= r < ROWS and 0 <= c < COLS:
                        grid[r][c] = 1
        
        if not paused:
            grid = next_generation(grid)
        
        draw_grid(screen, grid)
        
        pygame.display.flip()
        clock.tick(FPS_PAUSED if paused else FPS_RUNNING)

if __name__ == "__main__":
    main()