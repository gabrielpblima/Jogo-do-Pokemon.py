import random
import copy
import os


from pokemon import *

NOMES = [
    "Sauron", "Yuri", "Tiago Neri", "André Matos", "Victor Von Doom", "Richard",
    "Voldemort", "Godric", "Thanos", "Freeza", "Madara", "Eren", "Orochimaru",
    "Capitão Pátria", "Gary"
    ]

POKEMONS = [
    PokemonFogo("Charmander"), PokemonFogo("Charmilion"), PokemonFogo("Flareon"),
    PokemonEletrico("Pikachu"), PokemonEletrico("Raichu"), PokemonEletrico("Magnemite"),
    PokemonAgua("Squirtle"), PokemonAgua("Staril"), PokemonAgua("Krabby"), PokemonAgua("Vaporeon"),
    PokemonTerra("Geodute"), PokemonTerra("Diglet"), PokemonTerra("Golem"),
    PokemonPlanta("Sanflora"), PokemonPlanta("Bulbasaur"), PokemonPlanta("Scyther"),
    Pokemon("Eevee"), 
    ]


class Pessoa:

    def __init__(self, nome=None, pokemons=None, dinheiro=100, pocoes=3):
        if nome:
            self.nome = nome
        else:
            self.nome = random.choice(NOMES)

        if pokemons is None:
            pokemons = []

        self.pokemons = pokemons

        self.dinheiro = dinheiro

        self.pocoes = pocoes

    def __str__(self):
        return self.nome


    def pokemons_vivos(self):
        return [p for p in self.pokemons if p.esta_vivo]
    

    def mostrar_pokemons(self):
        if self.pokemons:
            print(f"Seus Pokemons:")
            for index, pokemon in enumerate(self.pokemons, start=1):
                print(f"{index} - {pokemon} | HP: {pokemon.vida}/{pokemon.vida_maxima}"
                      f" | XP: {pokemon.xp}/{pokemon.xp_necessario}")
        else:
            print(f"{self} não possúi nenhum pokemon")


    def escolher_pokemon(self):
        vivos = self.pokemons_vivos()
        if vivos:
            escolhido = random.choice(vivos)
            print(f"{self} escolheu {escolhido}")
            return escolhido

    def mostrar_dinheiro(self):
        print(f"Você possui ${self.dinheiro}")
    
    
    def ganhar_dinheiro(self, quantidade):
        self.dinheiro += quantidade
        print(f"Você ganhou ${quantidade}")
        self.mostrar_dinheiro()


    def turno(self, ativo, alvo):
        ativo.atacar(alvo)
        return ativo
    
    
    def batalhar(self, pessoa: "Pessoa"):
        if not self.pokemons_vivos() or not pessoa.pokemons_vivos():
            print("Essa batalha não pode ocorrer")
            return False

        print(f"{self} iniciou uma batalha com {pessoa}")
        inimigo = pessoa.escolher_pokemon()
        meu = self.escolher_pokemon()
        premio = 0
        xp_total = 0
        participante = []

        while True:
            if meu not in participante:
                participante.append(meu)
            print("__________________________________________________________")
            print(f"\n{meu} HP {meu.vida}/{meu.vida_maxima} x "
                  f"{inimigo} HP {inimigo.vida}/{inimigo.vida_maxima}")

            meu = self.turno(meu, inimigo)
            if meu is None:
                print("Você fugiu da batalha")
                return False

            if not inimigo.esta_vivo:
                print(f"{inimigo} foi derrotado")
                premio += inimigo.level * 100
                xp_total += inimigo.level * 40
                if not pessoa.pokemons_vivos():
                    print(f"{self} ganhou a batalha")
                    self.ganhar_dinheiro(premio)
                    for pokemon in participante:
                        if pokemon.esta_vivo:
                            pokemon.ganhar_xp(xp_total)
                    return True
                inimigo = pessoa.escolher_pokemon()
                continue

            inimigo = pessoa.turno(inimigo, meu)

            if not meu.esta_vivo:
                print(f"{meu} foi derrotado")
                if not self.pokemons_vivos():
                    print(f"{pessoa} ganhou a batalha")
                    return False
                meu = self.escolher_pokemon()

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

    
    def turno(self, ativo, alvo):
        while True:
            print("1 - Atacar | 2 - Golpe forte | "
                  f"3 - Poção ({self.pocoes}) | 4 - Trocar | 5 - Fugir")
            acao = input("Sua ação: ")

            if acao == "1":
                ativo.atacar(alvo)
                return ativo
            elif acao == "2":
                ativo.atacar(alvo, poder=2.0, precisao=0.5)
                return ativo
            elif acao == "3":
                if self.pocoes > 0 and ativo.vida < ativo.vida_maxima:
                    vida_antes = ativo.vida
                    ativo.curar(ativo.vida_maxima // 2)
                    self.pocoes -= 1
                    print(f"{self} usou uma poção de cura em {ativo}!")
                    print(f"{ativo} recuperou {ativo.vida - vida_antes} pontos de vida. "
                          f"Poções restantes: {self.pocoes}")
                    return ativo
                print("Não dá para usar a poção agora")
            elif acao == "4":
                novo = self.escolher_pokemon()
                if novo is not ativo:
                    return novo
                print("Esse Pokemon já está lutando")
            elif acao == "5":
                return None
            else:
                print("Ação inválida")

    
    def curar_pokemons(self):
        self.pocoes = 3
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