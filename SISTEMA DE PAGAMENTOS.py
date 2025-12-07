from abc import ABC, abstractmethod 
1.#Crie um sistema de pagamento para uma loja online.
# Isso deve ser definido em uma classe abstrata chamada Pagamento.
# 1. Crie a classe abstrata Pagamento com o atributo valor e o método abstrato processar_pagamento().
class Pagamento(ABC):
    def __init__(self, valor):
        self.valor = valor

    @abstractmethod
    def processar_pagamento(self):
        pass


#A loja deve aceitar diferentes formas de pagamento (Cartão de Crédito, Pix e Boleto).
#Cada classe filha deve implementar o método abstrato processar_pagamento() de acordo com sua forma de pagamento.
class CartaoCredito(Pagamento):
    def processar_pagamento(self):
        return f"Processando pagamento de R${self.valor} via Cartão de Crédito."    
class Pix(Pagamento):
    def processar_pagamento(self):
        return f"Processando pagamento de R${self.valor} via Pix."  
class Boleto(Pagamento):
    def processar_pagamento(self):
        return f"Processando pagamento de R${self.valor} via Boleto."

#Para garantir que qualquer forma de pagamento possa ser cancelada, crie uma interface Cancelavel que tenha o método abstrato cancelar_pagamento().
class Cancelavel(ABC):
    @abstractmethod
    def cancelar_pagamento(self):
        pass        
#Todas as classes de pagamento devem implementar essa interface.
class CartaoCredito(Pagamento, Cancelavel):
    def processar_pagamento(self):
        return f"Processando pagamento de R${self.valor} via Cartão de Crédito."
    
    def cancelar_pagamento(self):
        return f"Pagamento de R${self.valor} via Cartão de Crédito cancelado."
class Pix(Pagamento, Cancelavel):
    def processar_pagamento(self):
        return f"Processando pagamento de R${self.valor} via Pix."
    
    def cancelar_pagamento(self):
        return f"Pagamento de R${self.valor} via Pix cancelado."
class Boleto(Pagamento, Cancelavel):
    def processar_pagamento(self):
        return f"Processando pagamento de R${self.valor} via Boleto."
    
    def cancelar_pagamento(self):
        return f"Pagamento de R${self.valor} via Boleto cancelado."
