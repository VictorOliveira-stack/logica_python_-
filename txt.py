faturamento = 1000
custo = 600

lucro = faturamento - custo

texto = "O lucro dessa venda foi de: "+  str(lucro) + " E o faturamneto de: " + str(faturamento) #o str transforma o int em string
print(texto)

texto2 = f"O lucro do R${lucro} e o faturamento foi de R${faturamento}" #se coloca o f no inicio da string para poder transportar a variavel para dentro do texto
print(texto2)

print("O lucro foi de: ",lucro, " E o faturamneto de: ", faturamento ) 

email = " EMAIL_FALSO@GMAIL.COM "

#print(email.lower())#o "lower()" faz as strings ficarem minusculas
#print(email.strip())#o "strip()" faz perder os espaços dados na string
print(email.lower().strip())#assim funcionou

#tamanho
print(len(email))

email = email.lower()
email = email.strip()
print("email modificado sem ser no print", email)
print(len(email), "printando apos deixar ele como fixo o valor e não no print apenas")

# pegar posição de caracteres
posicao = email.find("@")#find() encontra a posição, mas só mostra a primeira ocorrencia
print(posicao)

#indice do texto
print(email[2])
print(email[11:13])#11:13 do onze ao treze mas aqui ele para no 13 3ntão não printa o 13
print(email[11:])#assim ele printa tudo que há apos o ponto :.
print(email[posicao:])#pega a partit do paramentor na variavel posição
print(email[:posicao])#assim pega do que há antes do paramentro e ate o que vem depois


#trocar um pedaço do texto
email2 = "opython@gmail.com"
print(email2)
novo_email = email2.replace("gmail.com", "yahoo.com.br")#aqui substitue o gmail, pelo yahoo, substituirá todas as ocorrencias
print(novo_email)

#mudando a primeira letra pra maiusculo
nome = "xuxu luli"
nome = nome.capitalize()
print(nome)
nome = nome.title()#aqui faz todas as letras do inicio das palavras serem maiusculas
print(nome)

nome = nome.upper()#aqui deixa todas as letras minusculas
print(nome)

#formatação numerica

faturamento1 = 1_000_000 #o _ underline aqui nao é contabilizado ele serve apenas para vuzualização
#nesse caso acima usar _ em vem de . pois o . quebra o codigo
custo1 = 600

lucro1 = faturamento1 - custo1

margem1 = lucro1 / faturamento1

texto1 = f"O lucro foi de R${lucro1:,.2f} e o faturamento foi de R${faturamento1:,} e a margem foi de {margem1:.1%}"
#acrescentando :, addiciona o separador de milhar
print(texto1)