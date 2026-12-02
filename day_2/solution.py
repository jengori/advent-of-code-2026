with open("day_2/input.txt", "r") as f:
    my_robots_program = f.read()

color_mapping = {
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
    "r": 6
}

def solve(program):
    total = 0
    for i, color in enumerate(program):
        if i == 0:
            total += color_mapping[color]
        else:
            if color_mapping[color] > color_mapping[program[i - 1]]:
                total += color_mapping[color] - color_mapping[program[i - 1]]
            else:
                total += 6 - (color_mapping[program[i - 1]] - color_mapping[color])
    return total

# Part 1 solution
print(solve(my_robots_program))

color_list = list(my_robots_program)
color_list.sort(key=lambda x: color_mapping[x], reverse=True)
my_robots_new_program = "".join(color_list)

# Part 2 solution
print(solve(my_robots_new_program))
