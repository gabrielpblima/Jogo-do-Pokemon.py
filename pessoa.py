import random
import copy


from pokemon import *

NOMES = [
    "Sauron", "Yuri", "Tiago Neri", "André Matos", "Victor Von Doom", "Richard",
    "Voldemort", "Godric", "Thanos", "Freeza", "Madara", "Eren", "Orochimaru",
    "Capitão Pátria", "Gary"
    ]

POKEMONS = [
    PokemonFogo("Charmander"), PokemonFogo("Charmilion"), PokemonFogo("Flareon"),
    PokemonEletrico("Pikachu"), PokemonEletrico("Raichu"),
    PokemonAgua("Squirtle"), PokemonAgua("Staril"),
    PokemonTerra("Geodute"), PokemonTerra("Diglet"),
    PokemonPlanta("Sanflora"), PokemonPlanta("Bulbasaur"),
    ]


class Pessoa:

    def __init__(self, nome=None, pokemons=None, dinheiro=100):
        if nome:
            self.nome = nome
        else:
            self.nome = random.choice(NOMES)

        if pokemons is None:
            pokemons = []

        self.pokemons = pokemons

        self.dinheiro = dinheiro

    def __str__(self):
        return self.nome


    def pokemons_vivos(self):
        return [p for p in self.pokemons if p.esta_vivo]
    

    def mostrar_pokemons(self):
        if self.pokemons:
            print(f"Seus Pokemons:")
            for index, pokemon in enumerate(self.pokemons, start=1):
                print(f"{index} - {pokemon} | HP: {pokemon.vida}/{pokemon.vida_maxima}")
        else:
            print(f"{self} não possúi nenhum pokemon")


    def escolher_pokemon(self):
        if self.pokemons:
            pokemon_escolhido = random.choice(self.pokemons)
            print(f"{self} escolheu {pokemon_escolhido}")
            return pokemon_escolhido
        else:
            print("Esse jogador não possui nenhum pokemon para ser esolhido")


    def mostrar_dinheiro(self):
        print(f"Você possui ${self.dinheiro}")
    
    
    def ganhar_dinheiro(self, quantidade):
        self.dinheiro += quantidade
        print(f"Você ganhou ${quantidade}")
        self.mostrar_dinheiro()
    
    
    def batalhar(self, pessoa: "Pessoa"):
        if not self.pokemons_vivos():
            print("Seus Pokemons estão desmaiados! Vá ao centro Pokemon.")
            return False
        
        print(f"{self} iniciou uma batalha com {pessoa}")

        pokemon_inimigo = pessoa.escolher_pokemon()
        
        pokemon = self.escolher_pokemon()

        if pokemon and pokemon_inimigo:
            while True:
                vitoria = pokemon.atacar(pokemon_inimigo)
                if vitoria:
                    print(f"{self} ganhou a batalha")
                    self.ganhar_dinheiro(pokemon_inimigo.level * 100)
                    return True
                
                vitoria_inimiga = pokemon_inimigo.atacar(pokemon)
                if vitoria_inimiga:
                    print(f"{pessoa} ganhou a batalha")
                    return False

        else:
            print("Essa  batalha não pôde ocorrer")
        

class Player(Pessoa):
    tipo = "Jogador"

    def capturar(self, pokemon):
        self.pokemons.append(pokemon)
        print(f"{self} capturou um(a) {pokemon}")


    def escolher_pokemon(self):
        self.mostrar_pokemons()

        if not self.pokemons_vivos():
            print("Você não possui nenhum Pokemon em condições de lutar")
            return None

        while True:
            try:
                escolha = int(input("Escolha seu Pokemon: "))
                if escolha < 1:
                    raise IndexError
            
                pokemon = self.pokemons[escolha - 1]
            except (ValueError, IndexError):
                print("Escolha inválida")
                continue

            if not pokemon.esta_vivo:
                print(f"{pokemon} está desmaiado, escolha outro")
                continue

            print(f"Você escolheu {pokemon}")
            return pokemon

    def curar_pokemons(self):
        for pokemon in self.pokemons:
            pokemon.curar()
        print("Seus Pokemons foram curados!")


    def explorar(self):
        if not self.pokemons:
            print("Você precisa de um Pokemon para explorar")
            return
        
        if random.random() <= 0.3:
            meu_level = max(p.level for p in self.pokemons)
            level = max(1, random.randint(meu_level - 1, meu_level + 1))

            modelo = random.choice(POKEMONS)
            pokemon = type(modelo)(modelo.especie, level=level)
            print(f"Um pokemon selvagem apareceu: {pokemon}")

            escolha = input("Deseja batalhar com esse pokemon? (s/n): ")
            if escolha == "s":
                selvagem = Pessoa(nome="Pokemon Selvagem", pokemons=[pokemon])
                if self.batalhar(selvagem):
                    self.tentar_capturar(pokemon)
            else:
                print("Você figiu da batalha")
        else:
            print("Continue explorando")

    def tentar_capturar(self, pokemon):
        escolha = input(f"Deseja tentar capturar {pokemon}? (s/n): ").strip().lower()
        if escolha != "s":
            return

        if random.random() <= 0.5:
            pokemon.curar()
            self.capturar(pokemon)
        else:
            print(f"{pokemon} escapou!")


class Inimigo(Pessoa):
    tipo = "Inimigo"

    def __init__(self, nome=None, pokemons=None):
        if not pokemons:
            pokemons = []
            for i in range(random.randint(1, 6)):
                pokemons.append(copy.copy(random.choice(POKEMONS)))

        super().__init__(nome=nome, pokemons=pokemons)