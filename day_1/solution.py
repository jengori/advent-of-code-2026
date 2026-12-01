from collections import Counter

with open("day_1/input.txt") as f:
    data = [int(line.strip()) for line in f.readlines()]

counter = Counter(data)

three_most_common = counter.most_common(3)
solution_part_1 = three_most_common[0][0] * three_most_common[1][0] * three_most_common[2][0]
print(solution_part_1)

three_least_common = counter.most_common()[:-4:-1]
solution_part_2 = three_least_common[0][0] * three_least_common[1][0] * three_least_common[2][0]
print(solution_part_2)