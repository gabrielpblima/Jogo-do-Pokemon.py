import random

class Pokemon:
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

    def __str__(self):
        return f"{self.especie}({self.level})"

    def atacar(self, pokemon):
        print(f"{self} atacou {pokemon}!")


class PokemonEletrico(Pokemon):
    tipo = "Elétrico"

    def atacar(self, pokemon):
        print(f"{self} usou choque do trovão em {pokemon}!")

class PokemonFogo(Pokemon):
    tipo = "Fogo"

    def atacar(self, pokemon):
        print(f"{self} usou bola de fogo em {pokemon}")

class PokemonAgua(Pokemon):
    tipo = "Água"

    def atacar(self, pokemon):
        print(f"{self} usou jato de água em {pokemon}")

class PokemonPlanta(Pokemon):
    tipo = "Planta"

    def atacar(self, pokemon):
        print(f"{self} usou chicote de vinhas em {pokemon}")