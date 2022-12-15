walls = []

try:
    while 1:
        line = input().strip()
        if elements := [
            tuple(map(int, coord.split(","))) for coord in line.split("->")
        ]:
            walls.append(elements)

except EOFError:
    pass


grid = []


def draw_walls(walls):
    def get_frame(walls, idx):
        elements = [coord[idx] for line in walls for coord in line]
        return (min(elements) - 1, max(elements) + 1)

    min_y, max_y = get_frame(walls, 0)
    min_x, max_x = get_frame(walls, 1)

    blocs = set()
    for wall in walls:
        print(wall)
        for i in range(len(wall) - 1):
            cx, cy = curr_bloc = wall[i]
            nx, ny = next_bloc = wall[i + 1]
            if cx != nx:
                while cx > nx:
                    blocs.add((cx, curr_bloc[1]))
                    cx -= 1
                while cx < nx:
                    blocs.add((cx, curr_bloc[1]))
                    cx += 1
            else:
                while cy > ny:
                    blocs.add((curr_bloc[0], cy))
                    cy -= 1
                while cy < ny:
                    blocs.add((curr_bloc[0], cy))
                    cy += 1
            blocs.add(next_bloc)

    sand = set()
    for x in range(max_x, min_x - 100, -1):
        for y in range(max_y, min_y, -1):
            print(y, x)
            if (curr := (y, x)) not in blocs:
                if (
                    (y - 1, x + 1) in sand | blocs
                    and (y, x + 1) in sand | blocs
                    and (y + 1, x + 1) in sand | blocs
                ):
                    sand.add(curr)

    print(sand)
    for x in range(3, 11):
        print(
            " ".join(
                [
                    ("o", "x")[(y, x) in blocs] if (y, x) in blocs | sand else "."
                    for y in range(490, 510)
                ]
            )
        )

    return len(sand)


print(draw_walls(walls))
