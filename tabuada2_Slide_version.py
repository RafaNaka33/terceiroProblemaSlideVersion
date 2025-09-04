#A tabuada é uma ferramenta importante para facilitar a multiplicação de numeros.
#Crie um programa que mostre a tabuada de qualquer numero de forma rapida e pratica.
#o programa ao receber um número, mostra a tabuada desse numero.
# a tabuada deve conter a multiplicação desse numero de 1 a 10

numero = int(input("Tabuada do número:"))
def tabuada(numero):
    for valor in range(1, 11):
        print(f"{numero} x {valor} = {numero * valor}")
tabuada(numero)