forest = []

try:
    while True:
        line = input()
        forest.append(line)


except EOFError:
    pass

total = 0

for j in range(len(forest)):
    for i in range(len(forest[0])):
        curr_tree = forest[j][i]

        left = all([prev < curr_tree for prev in forest[j][:i]])
        right = all([foll < curr_tree for foll in forest[j][i+1:]])
        top = all([prev < curr_tree for prev in [row[i] for row in forest[:j]]])
        bottom = all([foll < curr_tree for foll in [row[i] for row in forest[j+1:]]])

        total += any([left , right , top , bottom])

print(total)
