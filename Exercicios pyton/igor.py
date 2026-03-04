print("=== Sistema de Orientação de Sintomas ===")
print("Sintomas disponíveis: dor, febre, tontura")

sintoma = input("Digite o sintoma que você está sentindo: ").lower()

if sintoma == "dor":
    intensidade = input("A intensidade da dor está aumentando? (sim/nao): ").lower()
    if intensidade == "sim":
        print("Orientação: Procure um médico rapidamente.")
    else:
        print("Orientação: Espere 1 dia para procurar um médico.")

elif sintoma == "febre":
    outros = input("Surgiram outros sintomas além da febre? (sim/nao): ").lower()
    if outros == "sim":
        print("Orientação: Procure um médico rapidamente.")
    else:
        print("Orientação: Aguarde 2 dias para procurar um médico.")

elif sintoma == "tontura":
    tolerancia = input("A tontura é tolerável? (sim/nao): ").lower()
    if tolerancia == "sim":
        print("Orientação: Hidrate-se bastante e aguarde 1 dia.")
        print("Se os sintomas persistirem, consulte um médico após 2 dias.")
    else:
        print("Orientação: Procure um médico rapidamente.")

else:
    print("Sintoma não reconhecido. Tente novamente.")
