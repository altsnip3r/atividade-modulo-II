

#Crie uma classe Animal com o método falar().Depois, crie as classes Cachorro e Gato que herdam de Animal e implementam falar() de forma diferente:
#O cachorro deve imprimir "Au au!"
class Animal:
    def falar(self):
        pass
class Cachorro(Animal):
    def falar(self):
        print("Au au!")

#o gato deve imprimir Miau!
class Gato(Animal):
    def falar(self):
        print("Miau!")
#Crie uma lista com vários animais e percorra a lista chamando falar() em cada um.
animais = [Cachorro(), Gato(), Cachorro(), Gato()]
for animal in animais:
    animal.falar()

#Crie uma classe Forma com o método area(). Depois, crie duas classes filhas:
#Quadrado, que recebe o lado e calcula a área.
class Forma:
    def area(self):
        pass
class Quadrado(Forma):
    def __init__(self, lado):
        self.lado = lado
    def area(self):
        return self.lado * self.lado

#Círculo, que recebe o raio e calcula a área .
import math
class Circulo(Forma):
    def __init__(self, raio):
        self.raio = raio
    def area(self):
        return math.pi * self.raio * self.raio
#Crie uma função que recebe uma lista de formas geométricas e imprime a área de cada uma.
def imprimir_areas(formas):
    for forma in formas:
        print(f"A área é: {forma.area()}")
formas = [Quadrado(4), Circulo(3), Quadrado(2), Circulo(5)]
imprimir_areas(formas)

#Crie uma classe Funcionario com um método salario().Depois crie duas subclasses:
#Gerente, que retorna 5000.
class Funcionario:
    def salario(self):
        pass
class Gerente(Funcionario):
    def salario(self):
        return 5000
#Estagiario, que retorna 1500.
class Estagiario(Funcionario):
    def salario(self):
        return 1500
#Crie uma lista com funcionários diferentes e mostre o salário de cada um.
funcionarios = [Gerente(), Estagiario(), Gerente(), Estagiario()]
for funcionario in funcionarios:
    print(f"O salário é: {funcionario.salario()}")  
#Crie uma classe Veiculo com o método mover().Depois crie:
#Carro, que imprime "Dirigindo...".
class Veiculo:
    def mover(self):
        pass
        
class Carro(Veiculo):
    def mover(self):
        print("Dirigindo...")
#Bicicleta, que imprime "Pedalando...".
class Bicicleta(Veiculo):
    def mover(self):
        print("Pedalando...")
#Avião, que imprime "Voando...".
class Aviao(Veiculo):
    def mover(self):
        print("Voando...")

#Faça um programa que receba uma lista de veículos e use um loop para chamar o método mover() de cada um.
veiculos = [Carro(), Bicicleta(), Aviao(), Carro()]
for veiculo in veiculos:
    veiculo.mover()
