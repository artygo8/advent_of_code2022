
total = 0
cycle = 0
x = 1

lst = []


def increase_cycle():
    global lst
    global total
    global cycle
    global x
    cycle += 1
    if cycle %40 in [x %40, (x + 1) % 40, (x + 2) % 40]:
        lst.append('#')
    else:
        lst.append('.')
        

try:
    while True:
        line = input().strip()
        if line == 'noop':
            increase_cycle()
        else:
            _, count = line.split()
            count = int(count)
            for _ in range(2):
                increase_cycle()
            x += count

except EOFError:
    pass

for i in range(100):
    line = ''.join(lst[i*40:(i+1)*40])
    if not line:
        break
    print(line)

