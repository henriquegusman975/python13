numero = None

while numero is None:
    try:
        numero = int(input("Digite um numero inteiro: "))
    except ValueError:
        print ("ERRO! Digite novamente um numero inteiro")

print (f"Numero digitado: {numero}")