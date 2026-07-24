faturamento = 1000 
custo = 600

lucro = faturamento - custo

if lucro > 0:
    print("Lucro de", lucro)
    print("Deu lucro")
else:
    print("prejuizo de: ", lucro)
    print("Deu prejuizo")

print("Acabou") #criar uma linha de codigo fora da indentação do if por exemplo indica que acabou a execução do if, assim sera em outras coisas tambem

#exemplo
produtos = ["iphone", "ipad", "airpod"]
novo_produto = input("Digite o nome do produto: ")

if novo_produto in produtos:
    print("produto ja existente")

else:
    print(f"{novo_produto} cadastrado com sucesso")
    produtos.append(novo_produto)

print(produtos)


#exemplo 2
#bonus dos funcionarios
#vendas maiores do que 15000, então ele ganha 500 de bonus
#se as vendas forem entre 5000 e 15000, então ele ganha 100 de bonus
#se as vendas foram menores do que 5000 então ele não ganha bonus

print("executando sem elif")
vendas = 20000

if vendas >= 15000:
    bonus = 500
else:
    if vendas >= 5000:
        bonus = 100
    else:
        bonus = 0

print(f"Bonus do funcionario: {bonus}")


#executando com elif
print("executando com elif")

vendas1 = 22000

if vendas1 >= 15000:
    bonus1 = 500
elif vendas >= 5000:
    bonus1 = 100
else:
    bonus1 = 0

print(f"Bonus do funcionario: {bonus1}")
    

#exemplo 2 (elif rebuscado)
#bonus dos funcionarios
#vendas maiores do que 15000, então ele ganha 500 de bonus
#se as vendas forem entre 5000 e 15000, então ele ganha 100 de bonus
#se as vendas foram menores do que 5000 então ele não ganha bonus
#só ganha bonus se as vendas totais da empresa foram maiores do que 100.000

print("(elif rebuscado)")
vendas_empresa = 900_000 #lembra de usar _ pra vizualizar os numeros
meta_empresa = 100_000
vendas_funcionario = 15000

if vendas_funcionario >= 15000 and vendas_empresa >= meta_empresa: #veja a tabela verdade aqui atuando
    bonus2 = 500
    
elif vendas_funcionario >= 5000 and vendas_empresa >= meta_empresa:
    bonus2 = 100
else:
    bonus2 = 0
    if vendas_funcionario >= 15000 and vendas_empresa < meta_empresa:  
        print("a empresa não bateu a meta de vendas, você não receberá bonus esse mês!")



print(f"Bonus do funcionario:  {bonus2}")
