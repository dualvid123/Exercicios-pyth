def processar_venda(produto, quantidade):
  match produto:
    case "notebook":
      preco_unitario = 3500.00
      print(f"Produto: Notebook | Quantidade: {quantidade} | Total: R${preco_unitario * quantidade:,.2f}")
    case "mouse":
      preco_unitario = 80.00
      print(f"Produto: Mouse    | Quantidade: {quantidade} | Total: R${preco_unitario * quantidade:,.2f}")
    case "teclado":
      preco_unitario = 150.00
      print(f"Produto: Teclado  | Quantidade: {quantidade} | Total: R${preco_unitario * quantidade:,.2f}")
    case _:
      print("Produto não encontrado no sistema.")

# Exemplo de uso
processar_venda("notebook", 2)
processar_venda("teclado", 5)
processar_venda("webcam", 1)

def calcular_venda(produto, quantidade):
  precos = {
    "notebook": 3500.00,
    "mouse":    80.00,
    "teclado":  150.00,
  }
  preco_unitario = precos.get(produto)
  if preco_unitario:
    total = preco_unitario * quantidade
    print(f"Produto: {produto:<10} | Quantidade: {quantidade:<5} | Total: R${total:,.2f}")
  else:
    print("Produto não encontrado no sistema.")

# Exemplo de uso
calcular_venda("notebook", 2)
calcular_venda("teclado", 5)
calcular_venda("webcam", 1)

# Dados da venda
produtos = ["Notebook", "Mouse", "Teclado"]
precos = [3500.00, 80.00, 150.00]
quantidades = [1, 2, 5]

# Imprimindo cabeçalho da tabela
print(f"{'Produto':<10} | {'Preço':>10} | {'Quantidade':^12} | {'Total':>10}")
print("-" * 50) # Linha divisória

# Imprimindo os itens
for i in range(len(produtos)):
  produto = produtos[i]
  preco = precos[i]
  quantidade = quantidades[i]
  total = preco * quantidade
  print(f"{produto:<10} | R${preco:>8,.2f} | {quantidade:^12} | R${total:>8,.2f}")

