import pygame

pygame.init()
width, height = 600, 600
rows = cols = 3

square_size = width // cols

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Tic Tac Toe")

yellow = (120, 255, 120)
brown = (139, 69, 20)
grid_color = (200, 200, 200)
strike_color = (255, 165, 0)
other_color = (100,100,100)

font = pygame.font.SysFont(None, 100)

board = [""] * 9
who = "X"
game_over = False
winning_line = None


def draw_grid():
    screen.fill(brown)
    pygame.draw.line(screen, grid_color, (square_size, 0), (square_size, height), 5)
    pygame.draw.line(screen, grid_color, (2 * square_size, 0), (2 * square_size, height), 5)
    pygame.draw.line(screen, grid_color, (0, square_size), (width, square_size), 5)
    pygame.draw.line(screen, grid_color, (0, 2 * square_size), (width, 2 * square_size), 5)


def draw_marks():
    for i, mark in enumerate(board):
        if mark:
            r, c = divmod(i, 3)
            display = font.render(mark, True, other_color)
            x = c * square_size + square_size // 2 - display.get_width() // 2
            y = r * square_size + square_size // 2 - display.get_height() // 2
            screen.blit(display, (x, y))


def draw_strike(line_coords):
    if line_coords:
        pygame.draw.line(screen, strike_color, line_coords[0], line_coords[1], 10)


def check_win(grid):
    # Check rows
    for r in range(3):
        if grid[r * 3] == grid[r * 3 + 1] == grid[r * 3 + 2] != "":
            start_pos = (0, r * square_size + square_size // 2)
            end_pos = (width, r * square_size + square_size // 2)
            return True, (start_pos, end_pos)

    # Check columns
    for c in range(3):
        if grid[c] == grid[c + 3] == grid[c + 6] != "":
            start_pos = (c * square_size + square_size // 2, 0)
            end_pos = (c * square_size + square_size // 2, height)
            return True, (start_pos, end_pos)

    # Check diagonals
    if grid[0] == grid[4] == grid[8] != "":
        start_pos = (0, 0)
        end_pos = (width, height)
        return True, (start_pos, end_pos)

    if grid[2] == grid[4] == grid[6] != "":
        start_pos = (width, 0)
        end_pos = (0, height)
        return True, (start_pos, end_pos)

    return False, None


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            mouseX, mouseY = event.pos

            clicked_row = mouseY // square_size
            clicked_col = mouseX // square_size

            if not (0 <= clicked_row < 3 and 0 <= clicked_col < 3):
                continue

            index = clicked_row * 3 + clicked_col

            if board[index] == "":
                board[index] = who

                win, winning_line = check_win(board)
                if win:
                    game_over = True
                    
                elif "" not in board:
                    game_over = True
                    
                else:
                    who = "O" if who == "X" else "X"

    draw_grid()
    draw_marks()
    draw_strike(winning_line)
    

    pygame.display.update()
    
pygame.quit()
