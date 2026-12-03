with open("day_3/input.txt", "r") as f:
    map = [line.strip() for line in f.readlines()]

map_width = len(map[0])
map_height = len(map)

squares = 0

for i in range(map_height- 1 ):
    for j in range(map_width - 1):
        if map[i][j] == "#":
            for k in range(1, map_height - max(i, j)):
                if map[i + k][j] == "#" and map[i][j + k] == "#" and map[i + k][j + k] == "#":
                    squares += 1

# Part 1 solution
print(squares)

squares_any_rotation = 0

for i in range(map_height - 1):
    for j in range(map_width - 1):
        if map[i][j] == "#":
            for k in range(1, map_height - max(i, j)):
                if map[i + k][j] == "#" and map[i][j + k] == "#" and map[i + k][j + k] == "#":
                    squares_any_rotation += 1

            for k in range(1, map_height - i):
                for l in range(1, map_width - j):
                    try:
                        if map[i + k][j + l] == "#" and map[i + l][j - k] == "#"  and map[i + k + l][j - k + l] == "#":
                            if j - k >= 0 and j - k + l >= 0:
                                squares_any_rotation += 1
                    except IndexError:
                        pass

# Part 2 solution
print(squares_any_rotation)

