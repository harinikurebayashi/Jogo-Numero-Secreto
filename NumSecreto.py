import random

print("----- Jogo Número Secreto -----")
nome = input("Insira o seu nome: ")

print("Bem vindo(a) " + nome + "!")
num_secreto = random.randint(1, 10)

num_tentativa = 0

while True:
    tentativa = int(input("Advinhe o número secreto: "))
    num_tentativa += 1

    if tentativa == num_secreto:
        print("Parabéns! Você acertou em ", num_tentativa, "tentativas!")
        break
    else:
        print("Tente novamente!");
