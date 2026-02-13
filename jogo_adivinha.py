print("JOGO DE ADIVINHA")

numero_escolhido = 6
numero_max = 100
numero_min = 0

numero_jogo = int(input(f"Escolha um número de {numero_min} a {numero_max}: "))

if (numero_jogo < numero_min) or (numero_jogo > numero_max):
    print("Número invalido")
else:
    if numero_escolhido > numero_jogo:
        print("O número é maior")
    elif numero_escolhido < numero_jogo:
        print("O número é menor")
    else:
        print("Parabéns, você acertou!")