# Tipos de dados em Python

# 1. Tipo Nome
nada = None
print("NoneType:", nada, type(nada))

# 2. Tipo Booleano
verdadeiro = True
falso = False
print("Boolean:", verdadeiro, type(verdadeiro))

# 3. Tipos Numéricos
inteiro = 10
ponto_flutuante = 3.14
número_complexo = 2 + 3j
print("int:", inteiro, type(inteiro))
print("Float:", ponto_flutuante, type(ponto_flutuante))
print("Complex:", número_complexo, type(número_complexo))

# 4. Tipo String
texto = "Olá Mundo!" 
print("String", texto, type(texto))

# 5. Tipo Lista (list)
lista = [1, 2, 3, "quatro", 5,0]
print("List", lista, type(lista))

# 6. Tipo Tupla (tupla)
tupla = (1, 2, 3)
print("Tuple:", tupla, type(tupla))

# 7. Tipo Conjunto (set)
conjunto = {1, 2, 3, 2}
print("Set:", conjunto, type(conjunto)) # elementos duplicados serão removidos

# 8. Tipo Dicionário (dict)
dicionário = {"nome" : "João", "Idade" : 30}
print("Dict:", dicionário, type(dicionário))