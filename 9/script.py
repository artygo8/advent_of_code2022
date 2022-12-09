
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


try:
    while True:
        line = input()
        direction, step_count = line.split()
        for _ in range(int(step_count)):
            prev_H = H
            H = go(H, direction)
            if not adjacent(T, H):
                T = prev_H
                been_there.add(T)

except EOFError:
    pass

print(len(been_there))
