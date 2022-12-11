monkeys = []


class Monkey:
    def __init__(self, id, items, operation, test, true, false):
        self.id = id
        self.items = items
        self.operation = operation
        self.test = test
        self.true = true
        self.false = false
        self.activity = 0

    def __str__(self) -> str:
        return f"Monkey {self.id} has {self.items}"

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
            true = get_contents(input())
            false = get_contents(input())
            return Monkey(id, starting_items, operation, test, true, false)
        else:
            return cls.parse_monkey()

    def do_operation(self, item):
        old = item
        new = eval(self.operation.split('=')[-1])  # new = old [+*] something
        return new

    def do_test(self, item):
        divider = int(self.test.rsplit(" ", 1)[-1])
        return item % divider == 0

    def get_bored(self, item):
        return item // 3

    def do_turn(self):
        while self.items:
            self.activity += 1
            item = self.items.pop(0)
            item = self.do_operation(item)
            item = self.get_bored(item)
            if self.do_test(item):
                to_monkey = int(self.true.rsplit(" ", 1)[-1])
            else:
                to_monkey = int(self.false.rsplit(" ", 1)[-1])
            monkeys[to_monkey].items.append(item)

try:
    while True:
        monkey = Monkey.parse_monkey()
        monkeys.append(monkey)

except EOFError:
    pass


for turn in range(20):
    for monkey in monkeys:
        monkey.do_turn()

monkeys.sort(key=lambda m: m.activity, reverse=True)
monkey_business = monkeys[0].activity * monkeys[1].activity

print(monkey_business)
