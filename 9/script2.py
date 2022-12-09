
been_there = set()
H = (0, 0)
T = (0, 0)

been_there.add(T)


def adjacent(p, q):
    return all([-1 <= p[i] - q[i] <= 1 for i in range(2)])


def go(pos, direction):
    match direction:  # python >= 3.10
        case "U":
            return (pos[0], pos[1] + 1)
        case "D":
            return (pos[0], pos[1] - 1)
        case "R":
            return (pos[0] + 1, pos[1])
        case "L":
            return (pos[0] - 1, pos[1])

def get_closer(from_pos, to_pos):
    for direction in 'UDLR':
        new_pos = go(from_pos, direction)
        if adjacent(new_pos, to_pos):
            return new_pos
    for first in 'UDLR':
        for second in 'UDLR':
            if first == second:  # no 2 steps
                continue
            new_pos = go(go(from_pos, first), second)
            if adjacent(new_pos, to_pos):
                return new_pos


LEN_ROPE = 10
rope = [(0, 0)] * LEN_ROPE

try:
    while True:
        line = input()
        direction, step_count = line.split()
        for _ in range(int(step_count)):
            H = go(H, direction)
            rope[0] = H
            for idx in range(LEN_ROPE - 1):
                if not adjacent(rope[idx], rope[idx + 1]):
                    rope[idx + 1] = get_closer(rope[idx], rope[idx + 1])
            been_there.add(rope[-1])

except EOFError:
    pass


for y in range(-10, 8):    
    for x in range(-10, 12):
        char = ('.', '#')[(x, -y) in been_there]
        print(char, end='')
    print()


print(len(been_there))
