# ler dados: nome da igreja e data comemorativa, armazenar em uma lista ordenada por data.
def selection(i_ini, lista, por_dia):
    menorDia = lista[i_ini]
    imenor = i_ini

    if por_dia == "porDia":
        parte = (-5, -3) # pega a parte dos dias > "dd"/mm
    else: # "porMes"
        parte = (-2, None) # pega a parte dos meses > dd/"mm"
        
    for i in range(i_ini, len(lista)):
        if int(lista[i][parte[0]:parte[1]]) < int(menorDia[parte[0]:parte[1]]):
            menorDia = lista[i]
            imenor = i
    return imenor

def leva_pra_frente(lista, i_atual, imenor):
    for i in range(imenor, i_atual, -1):
        lista[i-1], lista[i] = lista[i], lista[i-1]

def selection_sort(lista, por_dia):
    for i in range(len(lista)):
        leva_pra_frente(lista, i, selection(i, lista, por_dia))

def main():
    nomes_e_datas = []
    
    print(11 * "=", "Organizador por datas", 11 * "=")
    print("\nDigite as informações no modelo 'nome dd/mm',\nou digite 'fim' para finalizar.")
    while True:
        entrada = input("\n> ")
        if entrada == "fim":
            break
        nomes_e_datas.append(entrada)

    print("\n", 22 * "=")
    print(f'\nSua lista é:\n{nomes_e_datas}')
    print("\n", 22 * "=")
    
    print("\nQuer organizar apenas por dia? Digite 'dia'.\nSe quiser organizar apenas por mês, digite: 'mes'."
    "\nSe quiser organizar por dia e por mês, digite: 'ambos'.\nSe quiser encerrar o programa, digite: 'fim'.")   
    while True:
        porDia_ou_porMes = input("\n> ")
        if porDia_ou_porMes == 'fim':
            break
        elif porDia_ou_porMes == 'dia':
            selection_sort(nomes_e_datas, "porDia")
            print(f"\n{nomes_e_datas}")
        elif porDia_ou_porMes == 'mes':
            selection_sort(nomes_e_datas, "porMes")
            print(f"\n{nomes_e_datas}")
        elif porDia_ou_porMes == 'ambos':
            selection_sort(nomes_e_datas, "porDia")
            selection_sort(nomes_e_datas, "porMes")
            print(f"\n{nomes_e_datas}")
        else:
            print('Tente novamente...')
main()
'''
def asserts():
    l = ["Selma 11/03","Jo 09/01","Gi 05/03"]
#    assert selection(0, l) == 2
#    assert leva_pra_frente(l, 0, 2) == None
#    assert l == ["Gi 05/03", "Selma 11/03", "Jo 09/01"]
    assert selection_sort(l, "porDia") == None
    assert l == ['Gi 05/03', 'Jo 09/01', 'Selma 11/03']
    assert selection_sort(l, "porMes") == None
    assert l == ['Jo 09/01', 'Gi 05/03', 'Selma 11/03']
'''
# ass: JL
