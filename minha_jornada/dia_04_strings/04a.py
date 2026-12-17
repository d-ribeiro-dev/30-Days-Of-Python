# Dia 04a — Sessão de 17/12/2026
# Exercícios oficiais 01–12: uma sessão, um arquivo.

# Sessão 17/12/2026. Soluções da aprendiz, com correções registradas.

# 01 — Concatenação
# Na primeira tentativa escrevi 'This' em vez de 'Thirty'. Corrigido.
a = 'Thirty'
b = 'Days'
c = 'Of'
d = 'Python'
e = ' '
frase_inteira = a + e + b + e + c + e + d
print(frase_inteira)

# 02 — Concatenação com espaços diretamente na expressão
a = 'Coding'
b = 'For'
c = 'All'
frase_completa = a + ' ' + b + ' ' + c
print(frase_completa)

# 03 e 04 — Declarar e exibir a variável
company = 'Coding For All'
print(company)

# 05 — Comprimento (14, incluindo os espaços)
print(len(company))

# Sessão 17/12/2026

# 06 — Maiúsculas
company = 'Coding For All'
print(company.upper())

# 07 — Minúsculas
company = 'Coding For All'
print(company.lower())

# 08 — Capitalizar, título e inverter maiúsculas/minúsculas
company = 'Coding For All'
print(company.capitalize())

company = 'Coding For All'
print(company.title())

company = 'Coding For All'
print(company.swapcase())

# Observação: as strings são imutáveis. As novas declarações da variável
# não são necessárias, mas foram mantidas para preservar a tentativa.

# Sessão 17/12/2026
# O índice inicial é incluído e o final é excluído.

company = 'Coding For All'
print(company[ :6])

# Equivalente a company[0:6].
# Exercícios posteriores de índices serão acrescentados ao resolver.

# Sessão 17/12/2026

# 10 — Localizar a palavra
company = 'Coding For All'
print(company.find('Coding'))

# 11 — Substituir Coding por Python
company = 'Coding For All'
company = company.replace('Coding', 'Python')
print(company)

# 12 — Alterar a frase
curso = 'Python for Everyone'
curso =curso.replace('Python for Everyone', 'Python for All')
print(curso)

# Também é possível substituir somente 'Everyone' por 'All'.
