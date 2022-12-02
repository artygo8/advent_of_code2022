res = 0

"""
ROCK - PAPER - SCISSORS
foe has A-B-C
me has X-Y-Z
 - wincon: me == (foe + 1) % 3
 - losscon: me == (foe + 2) % 3
"""



try:
    while True:
        line = input()

        # normalize as 0,1,2 for rock,paper,scissors
        foe, me = line.split()
        foe = ord(foe) - ord('A')
        status = ord(me) - ord('X')  # loss-draw-win
        me = (foe - 1 + status) % 3  # find original move

        res += me + 1
        if me == foe:
            res += 3
        elif me == (foe + 1) % 3:
            res += 6

except EOFError:
    pass


print(res)
