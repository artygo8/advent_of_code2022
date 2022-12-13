pair = []
idx = 1
total = 0


def compare(a, b):
    def to_list(a):
        return a if isinstance(a, list) else [a]

    a = to_list(a)
    b = to_list(b)
    for x, y in zip(a, b):
        if any([isinstance(x, list), isinstance(y, list)]):
            comparison = compare(x, y)
            if comparison != None:
                return comparison
        if x > y:
            return False
        elif x < y:
            return True
    return None if len(a) == len(b) else len(a) < len(b)


try:
    while 1:
        line = input().strip()
        if line:
            pair.append(eval(line))
            if len(pair) == 2:
                if compare(*pair):
                    total += idx
        else:
            idx += 1
            pair = []

except EOFError:
    pass


print(total)
