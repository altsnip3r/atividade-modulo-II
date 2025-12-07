#ATIVIDADE ORIENTAÇÃO A OBJETOS COM PYTHON - CLASSES, OBJETOS, HERANÇA

1. #Crie uma classe chamada Carro com os atributos marca e modelo. Depois crie dois objetos diferentes dessa classe e imprima os valores.
class Carro:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
carro1 = Carro("Toyota", "Corolla")
carro2 = Carro("Honda", "Civic")
print(f"Carro 1: {carro1.marca} {carro1.modelo}")
print(f"Carro 2: {carro2.marca} {carro2.modelo}")

2. #Crie uma classe chamada Cachorro com os atributos nome e idade. Adicione um método que exibe "Au au, meu nome é X e tenho Y anos".
class Cachorro:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def latir(self):
        print(f"Au au, meu nome é {self.nome} e tenho {self.idade} anos.")
cachorro = Cachorro("Rex", 5)
cachorro.latir()

3#Crie uma classe chamada Livro com atributos titulo, autor e ano. Instancie três livros diferentes e mostresuas informações.
class Livro:
    def __init__(self, titulo, autor, ano):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano

    def mostrar_informacoes(self):
        print(f"Título: {self.titulo}, Autor: {self.autor}, Ano: {self.ano}")
livro1 = Livro("1984", "George Orwell", 1949)
livro2 = Livro("O Senhor dos Anéis", "J.R.R. Tolkien",
1954)
livro3 = Livro("Dom Quixote", "Miguel de Cervantes", 1605)
livro1.mostrar_informacoes()
livro2.mostrar_informacoes()
livro3.mostrar_informacoes()

4. #Adicione à classe Carro um método chamado dirigir() que imprime "O carro está em movimento".
class Carro:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def dirigir(self):
        print("O carro está em movimento.") 
carro = Carro("Ford", "Mustang")
carro.dirigir()

5.#Na classe Cachorro, adicione um método aniversario() que aumenta a idade em 1 e mostre o novo valor.
class Cachorro:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def aniversario(self):
        self.idade += 1
        print(f"{self.nome} agora tem {self.idade} anos.")  
cachorro = Cachorro("Buddy", 3)
cachorro.aniversario()

6. #Crie uma classe ContaBancaria com os atributos titular e saldo. Adicione métodos para depositar(valor) e sacar(valor). Garanta que o saldo não fique negativo.
class ContaBancaria:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo  
    def depositar(self, valor):
        self.saldo += valor
        print(f"Depósito de R${valor} realizado. Saldo atual: R${self.saldo}")
    def sacar(self, valor):
        if valor > self.saldo:
            print("Saldo insuficiente para saque.")
        else:
            self.saldo -= valor
            print(f"Saque de R${valor} realizado. Saldo atual: R${self.saldo}")
conta = ContaBancaria("João", 1000)
conta.depositar(500)
conta.sacar(2000)
conta.sacar(300)

7. #Crie uma classe Pessoa com atributos nome e idade. Depois crie uma classe Estudante que herda de Pessoa e adiciona matricula e curso.
class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
class Estudante(Pessoa):
    def __init__(self, nome, idade, matricula, curso):
        super().__init__(nome, idade)
        self.matricula = matricula
        self.curso = curso
estudante = Estudante("Ana", 20, "2024001", "Engenharia")
print(f"Nome: {estudante.nome}, Idade: {estudante.idade}, Matrícula: {estudante.matricula}, Curso: {estudante.curso}")

8. #Crie uma classe Funcionario que herda de Pessoa e adiciona salario. Crie um método que calcula o 13º salário (um salário extra).
class Funcionario(Pessoa):
    def __init__(self, nome, idade, salario):
        super().__init__(nome, idade)
        self.salario = salario

    def calcular_13_salario(self):
        return self.salario
funcionario = Funcionario("Carlos", 30, 3000)
print(f"O 13º salário de {funcionario.nome} é R${funcionario.calcular_13_salario()}")

9. #Crie uma classe Professor que herda de Funcionario e adiciona a propriedade disciplina. Crie um método que exiba "Professor X leciona Y".
class Professor(Funcionario):
    def __init__(self, nome, idade, salario, disciplina):
        super().__init__(nome, idade, salario)
        self.disciplina = disciplina

    def exibir_informacao(self):
        print(f"Professor {self.nome} leciona {self.disciplina}.")
professor = Professor("Mariana", 40, 5000, "Matemática")
professor.exibir_informacao()

10.#Crie uma classe Artista com um método apresentar() que imprime "Sou artista". Crie uma classe Programador com um método apresentar() que imprime "Sou programador".Depois crie uma classe PessoaMultiTalento que herda de ambas e veja qual método é chamado
class Artista:
    def apresentar(self):
        print("Sou artista.")   
class Programador:
    def apresentar(self):
        print("Sou programador.")
class PessoaMultiTalento(Artista, Programador):
    pass
pessoa = PessoaMultiTalento()
pessoa.apresentar()  # Chama o método da classe Artista devido à ordem de herança

11.#Use super() em todas as classes do exercício anterior para que os métodos sejam chamados em cadeia, seguindo a MRO.
class Artista:  
    def apresentar(self):
        print("Sou artista.")
        super().apresentar()
class Programador:
    def apresentar(self):
        print("Sou programador.")
        super().apresentar()
class PessoaMultiTalento(Artista, Programador):
    def apresentar(self):
        super().apresentar()
pessoa = PessoaMultiTalento()
pessoa.apresentar()  # Chama os métodos em cadeia seguindo a MRO

12. #Modele um sistema escolar simples:
#Classe Pessoa (nome, idade)
# #Classe Aluno (herda de Pessoa, com matrícula e notas)
#Classe Professor (herda de Pessoa, com disciplina e salário)
#Crie métodos para cadastrar notas no aluno e calcular a média.
#Crie objetos de alunos e professores e exiba os dados formatados.
class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
class Aluno(Pessoa):
    def __init__(self, nome, idade, matricula):
        super().__init__(nome, idade)
        self.matricula = matricula
        self.notas = []

    def cadastrar_nota(self, nota):
        self.notas.append(nota)

    def calcular_media(self):
        if self.notas:
            return sum(self.notas) / len(self.notas)
        return 0
class Professor(Pessoa):
    def __init__(self, nome, idade, disciplina, salario):
        super().__init__(nome, idade)
        self.disciplina = disciplina
        self.salario = salario
aluno = Aluno("Lucas", 18, "2024002")
aluno.cadastrar_nota(8.5)
aluno.cadastrar_nota(7.0)   
print(f"Aluno: {aluno.nome}, Idade: {aluno.idade}, Matrícula: {aluno.matricula}, Média: {aluno.calcular_media()}")
professor = Professor("Sofia", 35, "História", 4000)
print(f"Professor: {professor.nome}, Idade: {professor.idade},  Disciplina: {professor.disciplina}, Salário: R${professor.salario}")
    




        





