from pokemon import *
from pessoa import *
import time
import os
import pyfiglet


def pausar():
    input("Pressione Enter para continuar...")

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
    print("Você poderá escolher agora o Pokemon que irá lhe acompanhar nessa jornada!")

    bulbasaur = PokemonPlanta("Bulbasaur", level=1)
    charmander = PokemonFogo("Charmander", level=1)
    squirtle = PokemonAgua("Squirtle", level=1)

    print("Você possui 3 escolhas: ")
    print("1 -", bulbasaur, PokemonPlanta.tipo)
    print("2 -", charmander, PokemonFogo.tipo)
    print("3 -", squirtle, PokemonAgua.tipo)

    while True:
        escolha = input("Escolha o seu Pokemon: ")

        if escolha == "1":
            player.capturar(bulbasaur)
            return bulbasaur
        elif escolha == "2":
            player.capturar(charmander)
            return charmander
        elif escolha == "3":
            player.capturar(squirtle)
            return squirtle
        else:
            print("Escolha inválida")
            continue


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
    dialogo("Capture o máximo de pokemons que conseguir e derrote seus oponentes\n")

    if player.pokemons:
        dialogo("Já ví que você possui alguns pokemons\n")
        player.mostrar_pokemons()
        pausar()
    else:
        dialogo("Você não tem nenhum pokemon, portanto precisa escolher seu primeiro companheiro\n")
        pausar()
        os.system("clear")
        pokemon_inicial = escolher_pokemon_inicial(player)
        pausar()
        os.system("clear")

    #escolhendo o pokemon counter para o meu arqui-rival
    if isinstance(pokemon_inicial, PokemonPlanta):
        pokemon_rival = PokemonFogo("Charmander", level=1)
    elif isinstance(pokemon_inicial, PokemonFogo):
        pokemon_rival = PokemonAgua("Squirtle", level=1)
    else:
        pokemon_rival = PokemonPlanta("Bulbasaur", level=1)

    
    dialogo("Pronto, agora que você já possui um pokemon, esolha seu arqui-rival: \n")

    print("1 - Richard")
    print("2 - Thanos")
    print("3 - Gary")
    print("4 - Yuri")    

    while True:
        arqui_rival = input()

        if arqui_rival == "1":
            rival = Inimigo(nome="Richard", pokemons=[pokemon_rival])
            break
        elif arqui_rival == "2":
            rival = Inimigo(nome="Thanos", pokemons=[pokemon_rival])
            break
        elif arqui_rival == "3":
            rival = Inimigo(nome="Gary", pokemons=[pokemon_rival])
            break
        elif arqui_rival == "4":
            rival = Inimigo(nome="Yuri", pokemons=[pokemon_rival])
            break
        else:
            print("Opção inválida")
            continue

    os.system("clear")

    player.batalhar(rival)

    

    while True:
        pausar()
        os.system("clear")
        print("--------------------------")
        print("O que deseja fazer?")
        print("1 - Explorar o mundo")
        print("2 - Lutar com um inimigo")
        print("3 - Ir ao Centro Pokemon")
        print("4 - Mostrar meus Pokemons")
        print("0 - Sair do jogo")
        print("--------------------------")
        escolha = input("Sua escolha: ")
        
        os.system("clear")

        if escolha == "0":
            print("Fechando o jogo...")
            break
        elif escolha == "1":
            player.explorar()
        elif escolha == "2":
            player.batalhar(Inimigo())
        elif escolha == "3":
            player.curar_pokemons()
        elif escolha == "4":
            player.mostrar_pokemons()
        else:
            print("Escolha inválida")