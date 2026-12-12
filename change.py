Dollar = 100
HalfDollar = Dollar // 2
Quarter = 25
Dime = 10
Nickle = 5
Peny = 1

def ff(s, c, p):
    return f(s, c - p)

def f(s, c):
    tender = [0, 0, 0, 0, 0, 0]

    if c < 0:
        return []

    if s == 1:
        tender = [0, 0, 0, 0, 0, c]
        return tender

    elif s == 2:
        for index, i in enumerate([Dollar, HalfDollar, Quarter, Dime, Nickle, Peny]):
            tender[index] = c // i
            c = c % i

        return tender

    else:
        return []

print(ff(2, 500, 150))