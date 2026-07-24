# usar #para comentario em python
faturamento = 1100 #int
print("Faturamento", faturamento)

custo = 600
print("Custo", custo)

lucro = faturamento - custo
print("Lucro", lucro)

novas_vendas = 1000



faturamento = faturamento + novas_vendas 
print("faturamento + novas_vendas  ", faturamento)

imposto = 0.15 * faturamento #imposto é uma variavel tipo float
print("imposto", imposto)


mensagens = "O faturamento da loja foi" #string
print(mensagens, faturamento)

lucro = faturamento - custo - imposto
print("Lucro com imposto", lucro)


teve_lucro = True #boolean 
#boolean em phyton tem que ser maiusculo True/False

margem_lucro = lucro / faturamento
print("Margem", margem_lucro)

#operadores especiais

#mod -> %
# o mod é o resto da divisão de um numero pelo outro
#10 % 3 exemplo
#é o resto da divisão não o numero divisor, mas o que resta la embaixo
print(10 % 4)#mod aqui


anos = int(310 / 12)
print(anos, "anos")

anos_round = round(310 / 12) #round arredonda pra cima
print(anos_round, "anos")

meses = 310 % 12
print(meses, "meses")


#floor division -> //
#o floor division pega a parte inteira da divisão ou seja o divisor do valor
print(310 // 12)