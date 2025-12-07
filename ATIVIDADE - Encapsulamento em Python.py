#Crie uma classe ContaBancaria com um atributo privado __saldo.Inicialize o saldo com 0.
#Crie métodos depositar(valor) e sacar(valor).
class ContaBancaria:
    def __init__(self):
        self.__saldo = 0

    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
        else:
            print("O valor do depósito deve ser positivo.")

    def sacar(self, valor):
        if 0 < valor <= self.__saldo:
            self.__saldo -= valor
        else:
            print("Saldo insuficiente ou valor inválido.")

    def ver_saldo(self):
        return self.__saldo
 #Crie também um método ver_saldo() que retorne o valor do saldo.
conta = ContaBancaria()
conta.depositar(1000)
conta.sacar(500)
print(f"Saldo atual: {conta.ver_saldo()}")

#Crie uma classe Pessoa com os atributos:
#nome (público)
class Pessoa:
    def __init__(self, nome, ano_nascimento):
        self.nome = nome              
        self._anoNasceu = ano_nascimento 
        self.__idade = 2024 - ano_nascimento
#anoNasceu (protegido)
    def calcular_idade(self):
        return 2024 - self._anoNasceu

#Instancie um objeto e mostre que é possível acessar _idade, mas que não é recomendado.
pessoa = Pessoa("Kessya", 2002)
print(f"Nome: {pessoa.nome}")   
print(f"Ano de Nascimento: {pessoa._anoNasceu}")
print(f"Idade calculada: {pessoa.calcular_idade()}")
#print(f"Idade: {pessoa.__idade}")  # Isso causará um erro

#.Modifique a classe ContaBancaria para usar @property:
class ContaBancaria:
    def __init__(self, saldo_inicial):
        # O underline (_) indica que é um atributo protegido/interno
        self._saldo = saldo_inicial
# O getter deve retornar o saldo.
    @property
    def saldo(self):
        return self._saldo
#O setter deve permitir alterar o saldo somente se o valor for maior ou igual a zero.
    @saldo.setter
    def saldo(self, valor):
        if valor >= 0:
            self._saldo = valor
        else:
            print("O saldo não pode ser negativo.") 
conta = ContaBancaria(100)0
print(f"Saldo inicial: {conta.saldo}")
conta.saldo = 500
print(f"Saldo após alteração: {conta.saldo}")   
conta.saldo = -200  # Tentativa de definir saldo negativo
print(f"Saldo após tentativa de alteração negativa: {conta.saldo}")

#Crie uma classe Produto com atributos privados __nome e __preco. O nome só pode ser lido, não alterado.
class Produto:
    def __init__(self, nome, preco):
        self.__nome = nome
        self.__preco = preco

# O preço pode ser lido e alterado, mas não pode ser negativo.
#Use @property e @setter.
    @property
    def nome(self):
        return self.__nome

    @property
    def preco(self):
        return self.__preco

    @preco.setter
    def preco(self, valor):
        if valor >= 0:
            self.__preco = valor
        else:
            print("O preço não pode ser negativo.") 
produto = Produto("Caneta", 2.5)
print(f"Nome do produto: {produto.nome}")
print(f"Preço inicial: {produto.preco}")
produto.preco = 3.0
print(f"Preço após alteração: {produto.preco}")
produto.preco = -1.0  # Tentativa de definir preço negativo
print(f"Preço após tentativa de alteração negativa: {produto.preco}")
