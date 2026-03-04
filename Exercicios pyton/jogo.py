palavra_secreta = "ornitorrinco" 
dicas = [  
    "Pareço uma mistura de várias criaturas, um mamífero que mais parece uma criação bizarra.",
    "É um mamífero e coloca ovos",
    "Construo tocas na beira de rios e sou um animal noturno.",
    "Além de botar ovos, minha pelagem brilha sob a luz ultravioleta..",
    "Lembrando do desenho de Phineas e Ferb."
]

print("Bem-vindo ao jogo de adivinhação!")
print("Você tem 5 tentativas para adivinhar a palavra secreta.")

for i in range(5):
    print("Dica {}: {}".format(i + 1, dicas[i]))

    palpite = input("Qual é o seu palpite? ").lower()
    
    if palpite == palavra_secreta: 
        print("\nEbaaa, você acertou!")
        print("\n--- Curiosidade ---")
        print("O ornitorrinco é um dos poucos mamíferos que põem ovos em vez de dar à luz filhotes vivos.")
        break
    else:
        tentativas_restantes = 4 - i
        if tentativas_restantes > 0:
            print("Ops, você errou. Você tem mais {} tentativas.".format(tentativas_restantes))
        else:
            print("Ops, você errou e esgotou suas 5 tentativas.")
            print("A palavra secreta era '{}'.".format(palavra_secreta))
