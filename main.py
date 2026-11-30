import random

numero_secreto = random.randint(1, 100)

print("=== JOGO DE ADIVINHAÇÃO ===")
print("Tente descobrir o número entre 1 e 100!")

tentativas = 0

while True:
    palpite = int(input("Digite seu palpite: "))
    tentativas += 1

    if palpite == numero_secreto:
        print("Parabéns! Você acertou!")
        print("Tentativas:", tentativas)
        break

    elif palpite < numero_secreto:
        print("Tente um número maior!")

    else:
        print("Tente um número menor!")
