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
    golpe = "investida"
    golpe_forte = "investida brutal"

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

        self.xp = 0
        self.atualizar_atributos()
        self.vida = self.vida_maxima

    @property
    def esta_vivo(self):
        return self.vida > 0

    def curar(self, quantidade=None):
        if quantidade is None:
            self.vida = self.vida_maxima
        else:
            self.vida = min(self.vida_maxima, self.vida + quantidade)

    def __str__(self):
        return f"{self.especie}({self.level})"


    def atualizar_atributos(self):
        self.ataque = self.level * 5
        self.vida_maxima = self.level * 10


    @property
    def xp_necessario(self):
        return 50 * self.level ** 2

    
    def ganhar_xp(self, quantidade):
        self.xp += quantidade
        print(f"{self} ganhou {quantidade} de XP")

        while self.level < 100 and self.xp >= self.xp_necessario:
            self.xp -= self.xp_necessario
            self.subir_de_nivel()


    def subir_de_nivel(self):
        vida_antiga = self.vida_maxima
        self.level += 1
        self.atualizar_atributos()
        self.vida += self.vida_maxima - vida_antiga
        print(f"{self.nome} subiu para o level {self.level}!!!")

    
    def atacar(self, alvo: "Pokemon", poder=1.0, precisao=1.0):
        nome_golpe = self.golpe_forte if poder > 1 else self.golpe
        print(f"{self} usou {nome_golpe} em {alvo}!")

        if random.random() > precisao:
            print("Mas errou!")
            return
        
        multiplicador = VANTAGENS.get(self.tipo, {}).get(alvo.tipo, 1)
        if multiplicador > 1:
            print("É super efetivo!")
        elif multiplicador < 1:
            print("Não foi muito efetivo...")

        dano = int(self.ataque * random.uniform(0.5, 1.0) * poder * multiplicador)
        alvo.vida = max(0, alvo.vida - dano)
        print(f"{alvo} perdeu {dano} pontos de vida")


class PokemonEletrico(Pokemon):
    tipo = "Elétrico"
    golpe = "choque do trovão"
    golpe_forte = "trovejada do Thor"

class PokemonFogo(Pokemon):
    tipo = "Fogo"
    golpe = "bola de fogo"
    golpe_forte = "lança-chamas"

class PokemonAgua(Pokemon):
    tipo = "Água"
    golpe = "jato de água"
    golpe_forte = "hidro bomba"

class PokemonPlanta(Pokemon):
    tipo = "Planta"
    golpe = "chicote de vinhas"
    golpe_forte = "raio solar"

class PokemonTerra(Pokemon):
    tipo = "Terra"
    golpe = "tremor"
    golpe_forte = "terremoto"