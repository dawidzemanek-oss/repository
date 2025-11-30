import random as r
def co_drugi(liczby = [r.randint(0,100) for _ in range(10)]):
    co2 = [y for i,y in enumerate(liczby) if i % 2 != 0]
    return co2
l = [r.randint(0,100) for _ in range(10)]
x = co_drugi(l)
print(l,x)