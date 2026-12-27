# Dia 04a — Sessão de 17/12/2026
# Exercícios oficiais 01–12: uma sessão, um arquivo.

# Sessão 17/12/2026. Soluções da aprendiz, com correções registradas.

# 01 — Concatenação
# Na primeira tentativa escrevi 'This' em vez de 'Thirty'. Corrigido.
# a = 'Thirty'
# b = 'Days'
# c = 'Of'
# d = 'Python'
# e = ' '
# frase_inteira = a + e + b + e + c + e + d
# print(frase_inteira)

# 02 — Concatenação com espaços diretamente na expressão
# a = 'Coding'
# b = 'For'
# c = 'All'
# frase_completa = a + ' ' + b + ' ' + c
# print(frase_completa)

# 03 e 04 — Declarar e exibir a variável
# company = 'Coding For All'
# print(company)

# 05 — Comprimento (14, incluindo os espaços)
# print(len(company))

# Sessão 17/12/2026

# 06 — Maiúsculas
# company = 'Coding For All'
# print(company.upper())

# 07 — Minúsculas
# company = 'Coding For All'
# print(company.lower())

# 08 — Capitalizar, título e inverter maiúsculas/minúsculas
# company = 'Coding For All'
# print(company.capitalize())

# company = 'Coding For All'
# print(company.title())

# company = 'Coding For All'
# print(company.swapcase())

# Observação: as strings são imutáveis. As novas declarações da variável
# não são necessárias, mas foram mantidas para preservar a tentativa.

# Sessão 17/12/2026
# O índice inicial é incluído e o final é excluído.

# company = 'Coding For All'
# print(company[ :6])

# Equivalente a company[0:6].
# Exercícios posteriores de índices serão acrescentados ao resolver.

# Sessão 17/12/2026

# 10 — Localizar a palavra

# company = 'Coding For All'
# print(company.find('Coding'))
# 0

# 11 — Substituir Coding por Python
# company = 'Coding For All'
# company = company.replace('Coding', 'Python')
# print(company)
# Python For All

# 12 — Alterar a frase

# curso = 'Python for Everyone'
# curso =curso.replace('Python for Everyone', 'Python for All')
# print(curso)
#  Python For All

# Também é possível substituir somente 'Everyone' por 'All'.

# Exercício 13 — Oficial
# Divida a string 'Coding For All' utilizando o espaço como separador, com o método split().

# frase = 'Coding For All'
# print(frase.split())
# ['Coding', 'For', 'All']

# Exercício 14 — Oficial
# Separe a seguinte string utilizando a vírgula como separador:

# lista = 'Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon'
# print(lista.split(','))
# ['Facebook', ' Google', ' Microsoft', ' Apple', ' IBM', ' Oracle', ' Amazon']

# Duas aplicações do método split():
# - split() — separação por espaços em branco.
# - split(',') — separação por vírgulas.

# Exercício 15 — Oficial
# Qual é o caractere no índice 0 da string 'Coding For All'?

# frase = 'Coding For All'
# print(frase[0])
#  C

# Exercício 16 — Oficial
# Qual é o último índice da string 'Coding For All'?

# frase = 'Coding For All'
# print(len(frase) - 1)
# 13
# solução dinâmica, que funciona independentemente do tamanho da string, desde que ela não esteja vazia.

# Exercício 17 — Oficial
# Qual é o caractere no índice 10 da string 'Coding For All'?

# frase = 'Coding For All'
# print(frase[10])
# espaço
#  o índice 10 contém um espaço.

# Mas precisamos distinguir dois conceitos:
# - 10º caractere: índice 9.
# - Caractere no índice 10: 11º caractere.

# Exercício 18 — Oficial
# Crie uma sigla a partir da string 'Python For Everyone'.

# frase = 'Python For Everyone'

# 1. Separação das palavras — split()

# palavras = frase.split()
#
# 2. Extração do primeiro caractere de cada palavra

# sigla = palavras[0][0] + palavras [1][0] + palavras[2][0]
#
# 3. Concatenação e conversão para maiúsculas

# sigla_maiuscula = sigla.upper()

# print(sigla_maiuscula)
# PFE

# O upper() era dispensável nessa frase, pois as iniciais já são maiúsculas. Entretanto, foi uma boa decisão utilizá-lo para garantir a padronização da sigla.


# Exercício 19 — Oficial
# Crie uma sigla a partir da string 'Coding For All':

# frase = 'Coding For All'
# palavras = frase.split()
# sigla = palavras[0][0] + palavras[1][0]+ palavras[2][0]
# sigla_maiuscula = sigla.upper()
# print(sigla_maiuscula)
# CFA


# Desafio complementar — Pega-ratão 🐭

# Crie um programa que:
# - Solicite ao usuário o nome de uma empresa com quatro palavras.
# - Separe as palavras.
# - Extraia a última letra de cada palavra.
# - Concatene essas letras.
# - Converta o resultado para maiúsculas.
# - Exiba o resultado e a quantidade de caracteres da sigla.

# nome_empresa = input('Qual nome da empresa com até quatro palavras? ')
# nome_separado = nome_empresa.split()
# sigla = nome_separado[0][-1] + nome_separado[1][-1] + nome_separado[2][-1] + nome_separado[3][-1]
# sigla_maiuscula = sigla.upper()
# caracteres = len(sigla_maiuscula)
# print(f'Nome da empresa: {nome_empresa}\nSigla: {sigla_maiuscula}\nQuantidade de caracteres: {caracteres}')

# Qual nome da empresa com até quatro palavras? centro de tecnologia digital
# Nome da empresa: centro de tecnologia digital
# Sigla: OEAL
# Quantidade de caracteres: 4


# Exercício 20:
# Use index para determinar a posição da primeira ocorrência de C na string 'Coding For All'.

# frase = 'Coding For All'
# posicao = frase.index('C')
# print(posicao)
# 0

#  Exercício 21:

# Use index to determine the position of the first occurrence of F in Coding For All.
# Ou seja: descobrir em qual posição aparece a primeira letra F na frase.

# frase = 'Coding For All'
# posicao = frase.index('F')
# print(posicao)
# 7

# Exercício 22 — Oficial
# Use o método rfind() para descobrir a posição da última ocorrência da letra l na frase Coding For People.


# frase = 'Coding For People'
# posicao = frase.rfind('l')
# print(posicao)
# 15

#  rfind(), retorna a posição da última ocorrência do caractere procurado.

# Exercício 23 — Oficial
# Use index() para descobrir a posição da primeira ocorrência da palavra because na frase:

# You cannot end a sentence with because because because is a conjunction

# frase = 'You cannot end a sentence with because because because is a conjunction'
# posicao = frase.index('because')
# print(posicao)
# 31

# Exercício 24 — Oficial
# Use rindex() para descobrir a posição da última ocorrência da palavra because na mesma frase.

# frase = 'You cannot end a sentence with because because because is a conjunction'
# posicao = frase.rindex('because')
# print(posicao)
# 47

# - rfind() retorna -1 se não encontrar o texto.
# - rindex() gera um erro (ValueError) se não encontrar.


# Exercício 25 — Oficial
# Verifique se a frase Coding For All começa com a palavra Coding, utilizando o método startswith().

# frase = 'Coding For All'
# posicao = frase.startswith('Coding')
# print(posicao)
# True

# O método startswith() verifica se uma string começa com o texto informado.


# Exercício 26 — Oficial
# Verifique se a frase Coding For All termina com a palavra coding, utilizando o método endswith().

# frase = 'Coding For All'
# local = frase.endswith('coding')
# print(local)
# False
# O método endswith() verifica exatamente o final da frase.


# Exercício 27 — Oficial
# Use isidentifier() para verificar se a palavra 30DaysOfPython é um identificador válido em Python.

# frase = '30DaysOfPython'
# idetificador = frase.isidentifier()
# print(idetificador)
# False

# um identificador em Python não pode começar com um número.

# Para que serve isidentifier()?
# Esse método verifica se um texto pode ser usado como nome de um identificador em Python.

# Mas o que é um identificador?

# É simplesmente o nome que damos a elementos do nosso código, como:
# - Variáveis.
# - Funções.
# - Classes.
# Por exemplo:
# nome = 'Diná'
# idade = 44

# Aqui, nome e idade são identificadores.
# Regras básicas
# Texto	         É válido?	Por quê?
# nome	           Sim	    Começa com letra
# nome_completo	   Sim	    Pode usar _
# nome30	       Sim	    Pode ter números depois
# 30nome	       Não	    Não pode começar com número
# nome completo	   Não	    Não pode ter espaço


# Exercício 28 — Oficial
# Use isidentifier() para verificar se thirty_days_of_python é um identificador válido em Python.

# frase = 'thirty_days_of_python'
# identificador = frase.isidentifier()
# print(identificador)
# True


# Exercício 29 — Oficial
# Junte as seguintes palavras em uma única string, usando o caractere # como separador:

# palavras = 'Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon'
# lista = ' # '.join(palavras)
# print(lista)
# Django # Flask # Bottle # Pyramid # Falcon

# Exercício 30 — Oficial
# Use o caractere de escape \n para separar as seguintes frases, colocando cada uma em uma linha:
# - I am enjoying this challenge.
# - I just wonder what is next.


# frase1 = 'I am enjoying this challenge.'
# frase2 = 'I just wonder what is next.'
# print(f'{frase1}\n {frase2}')
# I am enjoying this challenge.
#  I just wonder what is next.

# - Duas variáveis para armazenar as frases.
# - Uma f-string para montar a saída.
# - \n para quebrar a linha.

# Exercício 31 — Oficial
# Use o caractere de tabulação \t para escrever as seguintes linhas:
# Name      Age     Country   City
# Dinara    44      Brazil    Aceguá

# cabecalho = 'Name\tAge\tCountry\tCity'
# informacoes = 'Dinara\t44\tBrasil\tAceguá'
# print(cabecalho)
# print(informacoes)
# Name    Age     Country City
# Dinara  44      Brasil  Aceguá

# \t corretamente para inserir tabulações entre os campos e separou cabeçalho e informações em duas linhas.


# Exercício:
# Use a sequência de escape \ para escrever o seguinte texto:
# frase1 = 'I am enjoying this challenge.'
# frase2 = 'I just wonder what is next.'
# print(f'{frase1}\n {frase2}')
# I am enjoying this challenge.
# I just wonder what is next.




