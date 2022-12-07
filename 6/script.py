res = []

try:
    while True:
        line = input()
        for i in range(len(line) - 4):
            if len(set(line[i:i + 4])) == 4:
                res.append(i + 4)
                break

except EOFError:
    pass


print(sum(res))
