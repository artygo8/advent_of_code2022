from collections import defaultdict


content = {}

position = []
try:
    while True:
        line = input()
        if line.startswith('$'):
            _, cmd, *args = line.split()
            if cmd == 'cd':
                folder = ''.join(args)
                if folder == '/':
                    position = list()
                elif folder == '..':
                    position.pop(-1)
                else:
                    position.append(folder)
            elif cmd == 'ls':
                continue # doesnt matter
        else:
            size, filename = line.split()
            current_dir = content
            for element in position:
                current_dir = current_dir[element]
            if size == 'dir':
                current_dir[filename] = dict()
            else:
                current_dir[filename] = int(size)


except EOFError:
    pass


lst = []


def calculate_size_of_dirs(dirs: dict, sizes: defaultdict, current='/'):
    global lst
    total = 0
    for directory, size in dirs.items():
        if type(size) == dict:
            calcul = calculate_size_of_dirs(size, sizes=sizes, current=directory)
            total += calcul
        else:
            total += size
    lst.append((current, total))
    return total

sizes = defaultdict(lambda :0)
calculate_size_of_dirs(content, sizes)

lst = [elem[1] for elem in lst]
lst = [elem for elem in lst if max(lst) - elem < 40000000]
print(sorted(lst))
