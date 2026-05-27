m = int(input())
plus_one_color = input()
paint_colors = input().split()

del paint_colors[m-1]
paint_colors[2] = plus_one_color

print(f"My favorite colors: {paint_colors}")