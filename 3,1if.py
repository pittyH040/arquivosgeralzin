def sabersomaroe():
    print("Escolha um número para definir a classe")
    num1 = float(input("Digite um número "))
    num2 = float(input("Digite um segundo número "))
    a = num1
    b = num2
    c = a + b 
    print(c, "\n")

    if c < 6:
        print("É um número pequeno\n")
    elif c < 15:
        print("É um número grande\n")
    else:
        print("É um número grandão\n")
sabersomaroe()
