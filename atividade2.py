numero = None

while numero is None:
    try: 
        numero = int(input("Digite um numero positivo: "))
        if numero <0:
            print ("Numero tem que ser positivo")
            numero = None
    except ValueError:
        print ("ERRO, Digite novamente")
print (f"Numero registrado: {numero}")