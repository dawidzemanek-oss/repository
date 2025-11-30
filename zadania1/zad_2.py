import random
def losowe(liczby):
    liczby1 = []
    for liczba in liczby:
        liczba = liczba*2
        liczby1.append(liczba)
    return liczby1
x = [random.randint(1,100) for _ in range(5)]
y = losowe(x)
print(x,y)

def losowe1(liczby):
    liczby1 = [liczba*2 for liczba in liczby]
    return liczby1
x1 = [random.randint(1,100) for _ in range(5)]
y1 = losowe1(x1)
print(x1,y1)