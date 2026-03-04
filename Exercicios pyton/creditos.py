nome = input("Digite seu nome: ")
print(f"olá, {nome}, seja bem-vindo(a)")

idade = int(input("Digite sua idade: "))
if idade >= 21: 
    print("Você é maior de idade")
else:
  print("Você é menor de idade")

score = float(input("digite seu score: "))
if score >= 800: 
    print("Seu score atende o requisito.")
    pontos_score = 10
else:
 print("Seu score não atende o requisito.")
pontos_score = 5

renda = float(input("Digite sua renda: "))
if renda >= 2500:
    print("Sua renda atende os requisitos.")
else:
    print("Sua renda não atende os requisitos.")

casa = input("Você tem casa própria?(sim ou não)")
if casa == "sim":
  print("Resposta registrada: sim")
  pontos_casa = 20
  bonus_casa = 0.10
elif casa == "não":
  print("Resposta registrada: não")
  pontos_casa = 5
  bonus_casa = 0.0
else:
  print("Resposta invalida: 0")
  pontos_casa = 0
  bonus_casa = 0.0

filhos = input("Você tem filhos? (sim ou não): ").strip().lower()
if filhos == "sim":
    print("Resposta registrada: sim")
    pontos_filhos = 20
    bonus_filhos = 0.20
elif filhos == "não":
    print("Resposta registrada: não")
    pontos_filhos = 5
    bonus_filhos = 0.0
else:
    print("Resposta inválida. Assumindo valor 0.")
    pontos_filhos = 0
    bonus_filhos = 0.0

pontos_totais = pontos_score + pontos_casa + pontos_filhos
bonus_total = pontos_totais * (bonus_casa + bonus_filhos)
pontuacao_final = pontos_totais + bonus_total

print("\n--- Resultado ---")

if pontuacao_final >= 25:
    print(" Você foi aceito(a) !")
else:
    print("Você não foi aceito(a).")