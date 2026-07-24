lista_vendas = [100, 50, 1000, 800, 35]

print(len(lista_vendas))#tamnho da lista
print(lista_vendas[2])#pegar um item da lista

#somar todos os itens da lista
print(sum(lista_vendas))

total_vendas = sum(lista_vendas)
print("O total de vendas é: ",total_vendas)

#valor max, min, media

print(max(lista_vendas))
print(min(lista_vendas))
print(total_vendas / len(lista_vendas))

#encontrar um elemento (a posição do elemento na lista)
print(1000 in lista_vendas)

lista_produtos = ["Iphone", "airpod", "Ipod", "macbook"]
print("airpod" in lista_produtos) #se uma letra tiver diferente ele não encontra

posicao = lista_produtos.index("airpod")
print(posicao)

pedaco_da_lista = lista_produtos[posicao:]#printa a lista apartir do indece selecionado adiante
print("lista com parte renderizada ",pedaco_da_lista)

#edita um item
lista_precos = [5000, 7000, 1000, 12000]
print(lista_precos)

novo_preco = lista_precos[0] * 1.1

lista_precos[0] = novo_preco
print("lista de preços após atualização: ", lista_precos)

#remover item da lista
#remove
#lista_produtos.remove("macbook")#aqui edita a lista diretamnete sem precisar ficar passando a variavel diferente de texto
#print("lista com produto removido",lista_produtos)

#pop
item_removido = lista_produtos.pop(2)
print("lista renderiza com item removido pelo pop: ",lista_produtos)
print("o item removido foi: ", item_removido)

#adicionar item na lista
#append
lista_produtos.append("samsung")
print("item inserido via append, o ultimo da lista",lista_produtos)


#extend
lista2_produtos = ["pc", "air tag", "caixa de som"]
lista_produtos.extend(lista2_produtos)
print("lista atualizada via extend: ",lista_produtos)
#fazendo assim não adiciona uma lista dentro da lista dom uma coisa só mas com item por item
#pra esse resultado não usar append


#inserir em um posição especifica
lista_produtos.insert(1, "airpod max")
print(lista_produtos)


#contar quantas vezes um item aparece na lista
print("quantas vezes aparece o item na lista: ",lista_produtos.count("airpod"))


#ordenando uma lista
lista_produtos.sort()#por padrao o metodo sort ordensa em crescente ou ordem alfabetica
#nas tabelas de alfabetos em programação todas as letras maiusculasdo alfabeto vem primeiro que as minusculas
print(lista_produtos)

lista_precos.sort()
print(lista_precos)

lista_precos.sort(reverse=True)#se colocar só o reverse fica =False
print(lista_precos)
