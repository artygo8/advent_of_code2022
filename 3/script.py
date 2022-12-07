res = []


def priority(char):
    return ord(char) + (-ord("A") + 27, -ord("a") + 1)[char.islower()]


try:
    while True:
        line = input()
        part1, part2 = line[: len(line) // 2], line[len(line) // 2 :]
        for char in part1:
            if char in part2:
                res.append(char)
                break
except EOFError:
    pass


print(sum([priority(char) for char in res]))
