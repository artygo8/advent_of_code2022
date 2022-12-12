hill = list()

class Point:
    def __init__(self, x, y, value=None):
        self.x = x
        self.y = y
        self.value = value
    
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __repr__(self):
        return f'Point({self.x}, {self.y}, {self.value})'

    def __hash__(self):
        return hash((self.x, self.y))

    def right(self):
        return Point(self.x + 1, self.y)
    
    def down(self):
        return Point(self.x, self.y + 1)

    def left(self):
        return Point(self.x - 1, self.y)

    def up(self):
        return Point(self.x, self.y - 1)

    def can_go(self, other, visited):
        if other in visited or other.value == None:
            return False

        if other.value == 'E' and self.value not in 'yz':
            return False

        if self.value == 'S':
            return True

        if ord(other.value) - 1 > ord(self.value):
            return False

        return True

    def manhattan_distance(self, other):
        return abs(self.x - other.x) + abs(self.y - other.y)

try:
    for y in range(int(10e10)):
        for x, c in enumerate(input()):
            hill.append(Point(x, y, c))

except EOFError:
    pass


visited = set()

for point in hill:
    if point.value == 'S':
        start = point
    if point.value == 'E':
        end = point

possible_paths = [[start]]

def order_paths(paths):
    return sorted(paths, key=lambda path: path[-1].manhattan_distance(end))
    return sorted(paths, key=len)

while possible_paths:
    order_paths(possible_paths)
    curr_path = possible_paths.pop(0)
    curr_point = curr_path[-1]
    if curr_point.value == 'E':
        print(len(curr_path) - 1)
        break
    if curr_point in visited:
        continue
    visited.add(curr_point)
    for direction in [curr_point.right, curr_point.down, curr_point.left, curr_point.up]:
        new_point = direction()
        for point in hill:
            if point == new_point:
                new_point = point
                break
        if curr_point.can_go(new_point, visited):
            possible_paths.append(curr_path + [new_point])
