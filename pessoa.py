import random
from pokemon import *

NOMES = [
    "Sauron", "Yuri", "Tiago Neri", "André Matos", "Victor Von Doom", "Richard",
    "Voldemort", "Godric", "Thanos", "Freeza", "Madara", "Eren", "Orochimaru",
    "Capitão Pátria", "Gary"
    ]

POKEMONS = [
    PokemonFogo("Charmander"), PokemonFogo("Charmilion"), PokemonFogo("Vaporeon"),
    PokemonEletrico("Pikachu"), PokemonEletrico("Raichu"),
    PokemonAgua("Squirtle"), PokemonAgua("Staril"),
    ]

class Pessoa:

    def __init__(self, nome=None, pokemons=[]):
        if nome:
            self.nome = nome
        else:
            self.nome = random.choice(NOMES)

        self.pokemons = pokemons

    def __str__(self):
        return self.nome

    def mostrar_pokemons(self):
        if self.pokemons:
            print(f"Pokemons de {self}:")
            for pokemon in self.pokemons:
                print(pokemon)
        else:
            print(f"{self} não possúi nenhum pokemon")


class Player(Pessoa):
    tipo = "Jogador"

    def capturar(self, pokemon):
        self.pokemons.append(pokemon)
        print(f"{self} capturou um(a) {pokemon}")


class Inimigo(Pessoa):
    tipo = "Inimigo"

    def __init__(self, nome=None, pokemons=[]):
        if not pokemons:
            for i in range(random.randint(1, 6)):
                pokemons.append(random.choice(POKEMONS))

        super().__init__(nome=nome, pokemons=pokemons)


meu_inimigo = Inimigo()
print(meu_inimigo)
meu_inimigo.mostrar_pokemons()