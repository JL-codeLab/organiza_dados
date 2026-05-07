def selection(i_ini, lista):
    menorDia = lista[i_ini]
    imenor = i_ini
    for i in range(i_ini, len(lista)):
        if int(lista[i][-5:-3]) < int(menorDia[-5:-3]):
            menorDia = lista[i]
            imenor = i
    return imenor

def leva_pra_frente(l, i_atual, imenor):
    for i in range(imenor, i_atual, -1):
        l[i-1], l[i] = l[i], l[i-1]
    return l

def selection_sort(lista):
    i = 0
    while True:
        if i == len(lista):
            break
        leva_pra_frente(lista, i, selection(i, lista))
        i += 1

def main():
    l = ["Jo 09/01","Gi 05/03", "Mãe 11/03"]
    l2 = ["Gi 05/03", "Mãe 11/03", "Jo 09/01"]
    l3 = ["Jo 09/01", "Mãe 11/03", "Gi 05/03"]
    l4 = ["Jo 09/01", "Gi 05/03"]
    
    #selection_sort:
    assert selection_sort(l) == None
    assert l == ["Gi 05/03", "Jo 09/01", "Mãe 11/03"]
    assert selection_sort(l2) == None
    assert l2 == ["Gi 05/03", "Jo 09/01", "Mãe 11/03"]
    assert selection_sort(l3) == None
    assert l3 == ["Gi 05/03", "Jo 09/01", "Mãe 11/03"]
    assert selection_sort(l4) == None
    assert l4 == ["Gi 05/03", "Jo 09/01"]

    #leva pra frente:
    '''
    assert leva_pra_frente(l, 0, 2) == ["Mãe 11/03", "Jo 09/01", "Gi 05/03"]
    assert leva_pra_frente(l2, 1, 2) == ["Gi 05/03", "Jo 09/01", "Mãe 11/03"]
    assert leva_pra_frente(l3, 2, 2) == ["Jo 09/01", "Mãe 11/03", "Gi 05/03"]
    assert leva_pra_frente(l4, 0, 1) == ["Gi 05/03", "Jo 09/01"]
    '''
    
    #seleciona_menor __selection__:
    '''
    assert selection(0, l) == 1
    assert selection(0, l2) == 0
    assert selection(0, l3) == 2
    assert selection(0, l4) == 1
    '''

main()
