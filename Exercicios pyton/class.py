class Produto:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    def exibir_detalhes(self):
        print(f"Nome: {self.nome}")
        print(f"Preço: R${self.preco:.2f}")
        print(f"Quantidade em stock: {self.quantidade}")

    def atualizar_quantidade(self, nova_quantidade):
        self.quantidade = nova_quantidade
        print(f"Quantidade de {self.nome} atualizada para {self.quantidade}.")

# Exemplo de uso da classe Produto
# 1. Criar instâncias da classe (objetos)
tv = Produto("Smart TV 4K", 1500.50, 10)
notebook = Produto("Notebook Gamer", 3200.00, 5)

# 2. Acessar atributos e chamar métodos dos objetos
tv.exibir_detalhes()
notebook.exibir_detalhes()

# 3. Atualizar atributos
tv.atualizar_quantidade(8)
tv.exibir_detalhes()
