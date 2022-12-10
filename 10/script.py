
total = 0
cycle = 0
x = 1

def increase_cycle():
    global total
    global cycle
    global x
    cycle += 1
    if (cycle - 20) % 40 == 0:
        total += cycle * x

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

print(total)
