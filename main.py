from pokemon import *
from pessoa import *
import time
import os
import pyfiglet



def pausar():
    input("Pressione qualquer tecla para continuar...")

def dialogo(text, atraso=0.035):
    for letra in text:
        print(letra, end="", flush=True)
        if letra in ".!?":
            time.sleep(atraso * 8)
        elif letra in ",;:":
            time.sleep(atraso * 4)
        else:
            time.sleep(atraso)

def escolher_pokemon_inicial(player):
    print(f"Olá {player}, você poderá escolher agora o Pokemon que irá lhe acompanhar nessa jornada!")

    bulbasaur = PokemonPlanta("Bulbasaur", level=1)
    charmander = PokemonFogo("Charmander", level=1)
    squirtle = PokemonAgua("Squirtle", level=1)

    print("Você possui 3 escolhas: ")
    print("1 -", bulbasaur)
    print("2 -", charmander)
    print("3 -", squirtle)

    while True:
        escolha = input("Escolha o seu Pokemon: ")

        if escolha == "1":
            player.capturar(bulbasaur)
            break
        elif escolha == "2":
            player.capturar(charmander)
            break
        elif escolha == "3":
            player.capturar(squirtle)
            break
        else:
            print("Escolha inválida")


if __name__ == "__main__":
    print("===============================================================")
    print(pyfiglet.figlet_format("Bem-vindo ao jogo Pokemon RPG de Terminal"))
    print("===============================================================")
    pausar()
    os.system("clear")

    dialogo("Olá, qual é o seu nome? ")
    nome = input()
    player = Player(nome)
    dialogo(f"Olá {player}, esse é um mundo habitado por pokemons, a partir de agora "
          "sua missão é se tornar o melhor mestre dos pokemons\n")
    pausar()
    dialogo("Capture o máximo de pokemons que conseguir e derrote seus oponentes\n")
    pausar()

    if player.pokemons:
        dialogo("Já ví que você possui alguns pokemons\n")
        player.mostrar_pokemons()
        pausar()
    else:
        dialogo("Você não tem nenhum pokemon, portanto precisa escolher seu primeiro companheiro\n")
        pausar()


    player = Player("Gabriel")
    player.mostrar_dinheiro()
    player.capturar(PokemonFogo("Charmander", level=1))

    inimigo1 = Inimigo(nome="Richard", pokemons=[PokemonPlanta("Sanflora", level=1)])
    player.batalhar(inimigo1)

    #player.explorar()
    #player.mostrar_pokemons()