def bubble(lista, quant_maiores_no_final):
    houve_alteracao = False
    for i in range(1, len(lista) - quant_maiores_no_final):
        if lista[i-1] > lista[i]:
            lista[i-1], lista[i] = lista[i], lista[i-1]
            houve_alteracao = True
    return houve_alteracao

def bubble_sort(lista):
    continua = True
    maiores_no_final = 0
    while True:
        continua = bubble(lista, maiores_no_final)
        maiores_no_final += 1
        if not continua:
            break

def main():
    l = [1, 4, 10, 5, 2]
    assert bubble_sort(l) == None
    assert l == [1, 2, 4, 5, 10]
    
    l2 = [7, 5, 10, 6, 8]
    bubble_sort(l2)
    assert l2 == [5, 6, 7, 8, 10]

    #c = bubble(l)
    #assert c == True
    #assert l == [1, 4, 5, 2, 10]
main()
