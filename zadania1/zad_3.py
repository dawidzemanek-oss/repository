import random
def parzyste(liczby = [random.randint(1,100) for _ in range(10)]):
    parzyste=[]
    for i in liczby:
        if i % 2 == 0:
            parzyste.append(i)
    print(parzyste)
parzyste()