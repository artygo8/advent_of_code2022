forest = []

try:
    while True:
        line = input()
        forest.append(line)


except EOFError:
    pass

total = 0
biggest = 0

height = len(forest)
width = len(forest[0])

for j in range(1, height - 1):
    for i in range(1, width - 1):
        curr_tree = forest[j][i]

        total = 1
        for k in range(1, width + 1):
            if i + k >= width - 1 or curr_tree <= forest[j][i + k]:
                total *= k
                break
        for k in range(1, width + 1):
            if i - k <= 0 or curr_tree <= forest[j][i - k]:
                total *= k
                break
        for k in range(1, height + 1):
            if j + k >= height - 1 or curr_tree <= forest[j + k][i]:
                total *= k
                break
        for k in range(1, height + 1):
            if j - k <= 0 or curr_tree <= forest[j - k][i]:
                total *= k
                break

        if total > biggest:
            biggest = total

print(biggest)
