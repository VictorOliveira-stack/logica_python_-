lista_precos = [1500, 1000, 800, 2000]

def calcular_imposto(lista_valores):

    #produtos até 1000 pagam 10% de imposto
    #produtos acima de 1000 pagam 15% de imposto

    imposto_total = 0

    for preco in lista_valores:
        if preco > 1000:
            taxa = 0.15
        else:
            taxa = 0.1
        imposto = preco * taxa
        imposto_total = imposto_total + imposto

    return imposto_total #return permite essa variavel criada aqui ser chamada fora da função

print("lista precos")
print(calcular_imposto(lista_precos))

lista2_precos = [500, 4000, 3200, 2600, 1000]
imposto_lista2 = calcular_imposto(lista2_precos)
print("essa é a imposto_lista2 ")
print(imposto_lista2)

def ola_mundo ():
    print("ola mundo def")
    print("curso python")

ola_mundo()

