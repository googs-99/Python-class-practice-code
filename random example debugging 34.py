game_board = [
  input().split(),
  input().split(),
  input().split()
]
rows = -1
for row in game_board:
    rows += 1
    num_o_in_row = 0
    for square in row:
        
        if square == "o":
            num_o_in_row += 1
if num_o_in_row == 3:
       
    print(f'Player o wins at row {rows}.')
                
                
else:
        
    print(f'Player o does not win at row {rows}.')
        