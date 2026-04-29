#PEDRA, PAPEL E TESOURA

from random import choice

mov = ["Pedra", "Papel", "Tesoura"]

#usuario  = -1

print(mov)
usuario = input ("Escolha entre os movimentos da lista: ").capitalize()
while usuario not in mov:
    usuario = input("Introduça uma das opções da lista: ").capitalize()

ia = choice(mov)

print(f"Usuario: {usuario}")
print(f"ia: {ia}")

if ia == usuario:
        print("Empatado")
elif ia == "Pedra" and usuario =="Tesoura":
        print("ia ganhou")
elif ia == "Pedra" and usuario =="Papel":
        print("Usuario ganhou")
elif ia == "Papel" and usuario =="Pedra":
        print("ia ganhou")
elif ia == "Papel" and usuario == "Tesoura":
        print("Usuario ganhou")
elif ia == "Tesoura" and usuario == "Papel":
        print("ia ganhou")
elif ia == "Tesoura" and usuario == "Pedra":
        print("Usuario ganhou")