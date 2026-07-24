faturamento = input("Prencha com o faturamento (apenas numeros)")#todo valor que vem de um input vem como texto
faturamento = float(faturamento)#transformou em inteiro o valor do input(int ou float são as opçoes)
custo = 600

lucro = faturamento - custo

print(faturamento)
print("o lucro foi de: ",lucro)

vendas_dia1 = float(input("Vendas Dia 1: "))
vendas_dia2 = float(input("vendas Dia 2: "))

print(vendas_dia1 + vendas_dia2)