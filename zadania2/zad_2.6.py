def laczy(li, l):
    lista1 = set(li+l)
    lista = [y**2 for y in lista1]
    return lista
li = [1,2,3,4,5,6,7,8,9]
l = [10, 2, 5, 11, 1, 78]
print(laczy(li, l))