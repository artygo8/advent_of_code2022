res = []


def priority(char):
    return ord(char) + (-ord("A") + 27, -ord("a") + 1)[char.islower()]


group = []

try:
    while True:
        line = input()
        group.append(line)
        if len(group) == 3:
            a,b,c = group
            for letter in a:
                if letter in b and letter in c:
                    res.append(letter)
                    break
            group = []
except EOFError:
    pass


print(sum([priority(char) for char in res]))
