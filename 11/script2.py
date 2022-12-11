monkeys = []


class Monkey:
    def __init__(self, id, items, operation, divider, true, false):
        self.id = id
        self.items = items
        self.operation = operation
        self.divider = divider
        self.true = true
        self.false = false
        self.activity = 0

    def __str__(self) -> str:
        return f"Monkey {self.id} has {self.items} (activity: {self.activity})"

    @classmethod
    def parse_monkey(cls):
        line = input().strip()

        def get_contents(line):
            return line.split(":")[1].strip()

        if line.startswith("Monkey"):
            id = int(line.split()[1][:-1])
            starting_items = list(map(int, get_contents(input()).split(",")))
            operation = get_contents(input())
            test = get_contents(input())
            divider = int(test.rsplit(" ", 1)[-1])
            true = get_contents(input())
            true = int(true.rsplit(" ", 1)[-1])
            false = get_contents(input())
            false = int(false.rsplit(" ", 1)[-1])
            return Monkey(id, starting_items, operation, divider, true, false)
        else:
            return cls.parse_monkey()

    def normalize(self, normalizer):
        self.items = [item % normalizer for item in self.items]

    def do_operation(self, item):
        if "old * old" in self.operation:
            return item * item
        elif "*" in self.operation:
            return item * int(self.operation.split("*")[-1])
        elif "+" in self.operation:
            return item + int(self.operation.split("+")[-1])
        # # This is too slow:
        # old = item
        # new = eval(self.operation.split('=')[-1])  # new = old [+*] something
        # return new

    def do_test(self, item):
        return item % self.divider == 0

    def get_bored(self, item):
        return item // 3

    def do_turn(self):
        while self.items:
            self.activity += 1
            item = self.items.pop(0)
            item = self.do_operation(item)
            # item = self.get_bored(item)
            if self.do_test(item):
                to_monkey = self.true
            else:
                to_monkey = self.false
            monkeys[to_monkey].items.append(item)


# Parse monkeys
try:
    while True:
        monkey = Monkey.parse_monkey()
        monkeys.append(monkey)

except EOFError:
    pass


# Normalize monkeys - to avoid handling too big numbers
normalizer = 1  # ideally it should be the LCM of all dividers
for monkey in monkeys:
    normalizer *= monkey.divider

# Do turns
for turn in range(10_000):
    for monkey in monkeys:
        monkey.do_turn()
        monkey.normalize(normalizer)

# Print them out, just for fun
for monkey in map(str, monkeys):
    print(monkey)

# Find the 2 most active monkey, and calculate the monkey business
monkeys.sort(key=lambda m: m.activity, reverse=True)
monkey_business = monkeys[0].activity * monkeys[1].activity
print(monkey_business)
