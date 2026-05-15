while True:
    operação = (input("Escolha a operação(+, -, /, *): "))
    entrada = float(input("Escolha um número: "))
    entrada2 = float(input("Escolha outro número: "))
    if operação == "+":
        print(entrada + entrada2)
    elif operação == "-":
        print(entrada - entrada2)
    elif operação == "/":
        print(entrada / entrada2)
    elif operação == "*":
        print(entrada * entrada2)
        while  True:
            resposta = input("Deseja continuar ? s/n: ")
            if resposta == "n":
                exit()
            elif resposta == "s":
                break
            else: print("Resposta inválida")