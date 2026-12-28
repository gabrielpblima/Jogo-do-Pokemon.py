from pokemon import *
from pessoa import *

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



player = Player("Gabriel")
player.mostrar_dinheiro()
player.capturar(PokemonFogo("Charmander", level=1))

#inimigo1 = Inimigo(pokemons=[PokemonPlanta("Sanflora", level=1)])
#player.batalhar(inimigo1)

player.explorar()
player.mostrar_pokemons()