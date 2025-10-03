numero_secreto = 297
tentativas = 3
senha = numero_secreto
print("Olá usuário, digite sua senha para acessar seu saldo bancário :")
while tentativas > 0 :
    int(input("Digite sua Senha de 3 Dígitos = "))
if senha == numero_secreto: 
 print("Senha Correta !")
 print(" Seu saldo bancário é de $$$$$.")

elif senha != numero_secreto:
   tentativas -1
print(" Ops. Senha Incorreta !")
print(" Ainda restam {tentativas} tentativas !")
int(input("Digite sua Senha de 3 Dígitos  = "))

