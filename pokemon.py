import random


VANTAGENS = {
    "Fogo": {"Planta": 2, "Água": 0.5, "Fogo": 0.5},
    "Água": {"Fogo": 2, "Terra": 2, "Água": 0.5, "Planta": 0.5},
    "Planta": {"Água": 2, "Terra": 2, "Fogo": 0.5, "Planta": 0.5},
    "Elétrico": {"Água": 2, "Planta": 0.5, "Elétrico": 0.5, "Terra": 0.5},
    "Terra": {"Fogo": 2, "Elétrico": 2, "Planta": 0.5},
}

class Pokemon:
    tipo = "Normal"
    def __init__(self, especie, level=None, nome=None):
        self.especie = especie

        if level:
            self.level = level
        else:
            self.level = random.randint(1, 100)
        
        if nome:
            self.nome = nome
        else:
            self.nome = especie

        self.ataque = self.level * 5
        self.vida_maxima = self.level * 10
        self.vida = self.vida_maxima

    @property
    def esta_vivo(self):
        return self.vida > 0

    def curar(self):
        self.vida = self.vida_maxima

    def __str__(self):
        return f"{self.especie}({self.level})"

    def atacar(self, pokemon):
        multiplicador = VANTAGENS.get(self.tipo, {}).get(pokemon.tipo, 1)
        ataque_efetivo = int(self.ataque * random.random() * 1.3 * multiplicador)

        if multiplicador == 0:
            print(f"Não teve efeito em {pokemon}...")
        elif multiplicador > 1:
            print("É super efetivo!")
        elif multiplicador < 1:
            print("Não foi muito efetivo...")

        pokemon.vida = max(0, pokemon.vida - ataque_efetivo)
        pokemon.vida -= ataque_efetivo

        print(f"{pokemon} perdeu {ataque_efetivo} pontos de vida")

        if pokemon.vida <= 0:
            print(f"{pokemon} foi derrotado")
            return True
        else:
            return False


class PokemonEletrico(Pokemon):
    tipo = "Elétrico"

    def atacar(self, pokemon):
        print(f"{self} usou choque do trovão em {pokemon}!")
        return super().atacar(pokemon)

class PokemonFogo(Pokemon):
    tipo = "Fogo"

    def atacar(self, pokemon):
        print(f"{self} usou bola de fogo em {pokemon}")
        return super().atacar(pokemon)

class PokemonAgua(Pokemon):
    tipo = "Água"

    def atacar(self, pokemon):
        print(f"{self} usou jato de água em {pokemon}")
        return super().atacar(pokemon)

class PokemonPlanta(Pokemon):
    tipo = "Planta"

    def atacar(self, pokemon):
        print(f"{self} usou chicote de vinhas em {pokemon}")
        return super().atacar(pokemon)

class PokemonTerra(Pokemon):
    tipo = "Terra"

    def atacar(self, pokemon):
        print(f"{self} usou tremor em {pokemon}")
        return super().atacar(pokemon)