1.#Atividade – Associação, Agregação e Composição em Python
#Crie uma classe Carro que possui um Motor.
#O Motor só faz sentido dentro do Carro.~
#Se o Carro deixar de existir, o Motor também deixa.
class Motor:
    def __init__(self, potencia):
        self.potencia = potencia    
class Carro:
    def __init__(self, modelo, potencia_motor):
        self.modelo = modelo
        self.motor = Motor(potencia_motor)
    def exibir_informacoes(self):
        print(f"Modelo: {self.modelo}, Potência do Motor: {self.motor.potencia} HP")
#Exemplo de uso
meu_carro = Carro("Fusca", 50)
meu_carro.exibir_informacoes()
#Se o Carro deixar de existir, o Motor também deixa.
del meu_carro
#print(meu_carro.motor.potencia)  # Isso gerará um erro, pois o motor não existe mais.
#!/usr/bin/env python3
#Atividade – Loops e Função em Python
soma = 0
texto = input("Digite um número (ou 0 para sair): ")            

2.#Crie uma classe Professor e uma classe Universidade.
#A Universidade pode ter vários professores.
#Mas os Professores também podem existir sem a Universidade.        
class Professor:
    def __init__(self, nome, disciplina):
        self.nome = nome
        self.disciplina = disciplina
class Universidade:
    def __init__(self, nome):
        self.nome = nome
        self.professores = []
    def adicionar_professor(self, professor):
        self.professores.append(professor)
    def listar_professores(self):
        for professor in self.professores:
            print(f"Professor: {professor.nome}, Disciplina: {professor.disciplina}")
#Exemplo de uso
uni = Universidade("Universidade XYZ")  
prof1 = Professor("Dr. Silva", "Matemática")        
prof2 = Professor("Dra. Costa", "Física")   
uni.adicionar_professor(prof1)  
uni.adicionar_professor(prof2)
uni.listar_professores()
while texto != "0":     
    numero = float(texto)
    soma += numero
    texto = input("Digite um número (ou 0 para sair): ")
print(f"A soma de todos os números digitados é: {soma}")    

3.#Crie uma classe Autor e uma classe Livro.
#Um autor pode escrever vários livros.
#Um livro tem apenas um autor.
# Os objetos devem ser capazes de interagir sem dependência total (um Autor pode existir sem Livro e vice-versa).
class Autor:
    def __init__(self, nome):
        self.nome = nome
        self.livros = []
    def adicionar_livro(self, livro):
        self.livros.append(livro)
class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        autor.adicionar_livro(self)
#Exemplo de uso
autor1 = Autor("Machado de Assis")
livro1 = Livro("Dom Casmurro", autor1)
livro2 = Livro("Memórias Póstumas de Brás Cubas", autor1)
print(f"Autor: {autor1.nome}")  
for livro in autor1.livros:
    print(f"Livro: {livro.titulo}")
