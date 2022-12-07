crates = []


try:
    while True:
        line = input()
        if '[' in line:
            while len(crates) < len(line) // 4 + 1:
                crates.append(list())
            for idx, char in enumerate(line):
                if char.isalpha():
                    crates[idx // 4] = [char] + crates[idx // 4]  # push in front
        if line.startswith(' ') or line.strip() == '':
            continue
        if line.startswith('move'):
            _, how_much, _, origin, _, target = line.split()
            how_much, origin, target = map(int, [how_much, origin, target])
            load = []
            for i in range(how_much):
                load.append(crates[origin - 1].pop(-1))
            crates[target - 1] += load[::-1]

except EOFError:
    pass


print(''.join([c[-1] for c in crates]))
