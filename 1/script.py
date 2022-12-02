res = [[]]


try:
    while True:
        line = input()
        if line:
            res[-1].append(int(line))
        else:
            res.append(list())
except EOFError:
    pass


print(max(map(sum, res)))
