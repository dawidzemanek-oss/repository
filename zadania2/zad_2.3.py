def czy_parz(liczba:int) -> bool:
    x = liczba % 2 == 0
    return x
y = czy_parz(3)
if y == True:
    print('Liczba parzysta')
else:
    print('Liczba nieparzysta')