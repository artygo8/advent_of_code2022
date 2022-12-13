from functools import cmp_to_key

separators = [[[2]], [[6]]]
packets = [] + separators


def compare(a, b):
    def to_list(a):
        return a if isinstance(a, list) else [a]

    a = to_list(a)
    b = to_list(b)
    for x, y in zip(a, b):
        if any([isinstance(x, list), isinstance(y, list)]):
            comparison = compare(x, y)
            if comparison != 0:
                return comparison
            else:
                continue
        if x > y:
            return -1
        elif x < y:
            return 1
    return 0 if len(a) == len(b) else (-1, 1)[len(a) < len(b)]


try:
    while 1:
        line = input().strip()
        if line:
            packets.append(eval(line))

except EOFError:
    pass



packets.sort(key=cmp_to_key(compare), reverse=True)
print(*packets, sep='\n')

total = 1
for e, i in enumerate(packets, 1):
    if i in separators:
        total *= e
        print('>>>', e)

print(total)
