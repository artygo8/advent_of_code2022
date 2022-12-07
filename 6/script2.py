MARKER_LEN = 14
res = []

try:
    while True:
        line = input()
        for i in range(len(line) - MARKER_LEN):
            if len(set(line[i:i + MARKER_LEN])) == MARKER_LEN:
                res.append(i + MARKER_LEN)
                break

except EOFError:
    pass


print(sum(res))
