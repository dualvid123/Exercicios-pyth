class Produtos_eletronicos:
 def __init__(self, nome, marca, preço):
  self. nome = nome
  self. marca = marca
  self. preço = preço

 def exibir_detalhes(self):
    print(f"nome = {self. nome},", f"marca = {self. marca}")
    print(f"preço: ${self. preço:.2f}")
 
 def altualizar_marca(self, nova_marca):
   self. marca = nova_marca 
   print(f"marca de {self. nome} atualizada para {nova_marca}.")

 def altualizar_preço(self, novo_preço):
   self. preço = novo_preço
   print(f"preço de {self. nome} atualizar para {novo_preço}")

Tv = Produtos_eletronicos("Smart TV 4K", "samsung", 1500.50)
Notebook = Produtos_eletronicos("Notebook Gamer", "Acer Gamer Nitro V15", 3200.00)
Tablet = Produtos_eletronicos("tablet Samsung", "Galaxy Tab", 2200.00)

Tv.exibir_detalhes()
Notebook.exibir_detalhes()
Tablet.exibir_detalhes()
lista = [Tv, Notebook, Tablet]
for produto in lista:
    while True:
        nova_marca = input(f"\nInforme nova marca de {produto.nome} (ou 'sair' para parar): ")

        if nova_marca.lower() == "sair":
            print("Encerrando atualização de marcas...")
            break 
        elif nova_marca.strip() == "":
            print("Nenhuma marca informada, pulando...")
            continue  
        else:
            produto.altualizar_marca(nova_marca)
            break  
    if nova_marca.lower() == "sair":
        break  


print("\n--- Marcas atualizadas ---")
for produto in reversed(lista):
    produto.exibir_detalhes()

for produto in lista:
    while True:
        novo_preço = input(f"\nInforme novo preço de {produto.nome} (ou '0' para parar): ")

        if novo_preço == "0":
            print("Encerrando atualização de preços...")
            break 
        try:
            novo_preço = float(novo_preço)
        except ValueError:
            print("Digite um número válido.")
            continue 

        if novo_preço <= 0:
            print("Preço inválido! Tente novamente.")
            continue
        else:
            produto.altualizar_preço(novo_preço)
            break 
    if novo_preço == 0:
        break  


print("\n--- Valores atualizados ---")
for produto in reversed(lista):
    produto.exibir_detalhes()