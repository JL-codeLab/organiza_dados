#insertion_sort

def insertion(lista, i_atual):
    for i in range(i_atual, 0, -1):
        if lista[i-1] > lista[i]:
            lista[i-1], lista[i] = lista[i], lista[i-1]
        else:
            break

def insertion_sort(lista):
    for i in range(1, len(lista)):
        insertion(lista, i)

def asserts():
    l = [1, 20, 33, 3, 2, 25, 4, 0]
    insertion_sort(l)
    assert l == [0, 1, 2, 3, 4, 20, 25, 33]
    l2 = [9, 18, 15, 5, 4, 13, 8, 6, 21, 17, 10, 12, 18, 28, 30, 9, 6]
    insertion_sort(l2)
    assert l2 == [4, 5, 6, 6, 8, 9, 9, 10, 12, 13, 15, 17, 18, 18, 21, 28, 30]
#asserts()