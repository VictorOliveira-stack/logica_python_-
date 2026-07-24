#dicionario
dic_produtos = {"ipad": 7000, "iphone": 5000, "airpod": 2000, "samsung": 3000}

print("vindo do dicionario: ",dic_produtos["iphone"])

#exemplo pra ver diferença entre lista e dicionarios quando busca o item
#pegar item na lista
lista_produtos = ["ipad", "iphone", "airpod"]
lista_precos = [7000, 5000, 2000]

produto = "iphone"
posicao = lista_produtos.index(produto)
preco = lista_precos[posicao]
print(produto, preco)

#adicionar um item
#editar um item
dic_produtos["iphone"] = dic_produtos["iphone"] * 1.1 # ou como feito abaixo
#dic_produtos["iphone"] = 5500 
print(dic_produtos)

#assim adiciona
dic_produtos["macbook"] = 12000
print(dic_produtos)


#remover um item
#dic_produtos.pop("macbook")
#print(dic_produtos)

item_removido = dic_produtos.pop("macbook")
print(item_removido)

#verificar se há um produto
print("iphone" in dic_produtos)
print("iphone" in dic_produtos.keys())
print(2000 in dic_produtos.values())

#contagem de item no dicionario
dic_produtos2 = {"reid":{5000, 4000, 1000}, "mawtt": {4000, 5500, 500}}

qtde = len(dic_produtos2)
print("quantidade de itens no dicionario: ",qtde)


#exercicio
#buscador de produtos
dic_exer_produtos = {"ipod": 7000, "iphone": 5000, "airpode": 2000, "mackbook": 12}

produto_buscado = input("Digite o nome do produto: ")
produto_buscado = produto_buscado.strip()
produto_buscado = produto_buscado.lower()

if produto_buscado in dic_exer_produtos:
    preco = dic_exer_produtos[produto_buscado]
    print("Produto encontrado")
    print(f"Produto: {produto_buscado}, Preço: R${preco} ")

else:
    print("Produto não encontrado")