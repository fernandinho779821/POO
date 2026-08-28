from abc import ABC, abstractmethod


class Veiculo(ABC):
    def __init__(self, modelo):
        self.modelo = modelo

    @abstractmethod
    def acelerar(self):
        pass


class Carro(Veiculo):
    def acelerar(self):
        print(f"Carro {self.modelo} está acelerando rapidamente pela pista!")


class Moto(Veiculo):
    def acelerar(self):
        print(f"Moto {self.modelo} está acelerando com muita agilidade!")


class Caminhao(Veiculo):
    def acelerar(self):
        print(f"Caminhão {self.modelo} está acelerando com força e transportando sua carga!")


# Bônus: nova classe sem alterar o laço de repetição
class CarroEletrico(Veiculo):
    def acelerar(self):
        print(f"Carro elétrico {self.modelo} está acelerando silenciosamente e sem emitir fumaça!")


# Lista heterogênea contendo diferentes tipos de veículos
pista_de_corrida = [
    Carro("Ferrari 488"),
    Moto("Honda CBR 1000"),
    Caminhao("Volvo FH"),
    CarroEletrico("Tesla Model 3")
]


# Simulação polimórfica da corrida
for veiculo in pista_de_corrida:
    veiculo.acelerar()