while True:
    try:
        Nome = str(input("Insira o seu nome para entrevista: "))
        print(f"Olá {Nome}, seja bem-vindo(a) para a entrevista para viajar internacionalmente.")
        Idade = int(input("Insira a sua idade: "))

        if 4 <= Idade < 13:
            print("Você é uma criança. Só poderá fazer a entrevista juntamente com o responsável.")
            continue
        elif 13 <= Idade <= 17:
            print("Você é um adolescente. Só poderá fazer a entrevista com a autorização do responsável.")
            
        elif 18 <= Idade <= 60:
            print("Você é um adulto.")
            
        else:
            print("idade acima do esperado.")
        break
    except ValueError:
        print("Por favor, insira um número válido para a idade.")
    

    Paises = str(("Qual desses paises deseja viajar"))
    print("1. Grécia")
    print("2. Albânia")
    print("3. Croácia")
    escolha = input("Digite o número da sua escolha: ")
    if escolha == "1":
     print("Ótima escolha! Grécia é a cidade da história.")
     print("\n--- Curiosidade ---")
     print("Você sabia que A Grécia é um país localizado no sudeste da Europa, conhecido pela sua rica história antiga, ilhas deslumbrantes e cultura. Sua capital é Atenas, e o país é formado por uma área continental montanhosa e milhares de ilhas. A língua oficial é o grego, e a moeda é o euro.")
    elif escolha == "2":
     print("Excelente! Albânia é a cidade que tem  muitos castelos e sítios arqueológicos.")
     print("\n--- Curiosidade ---")
     print("A Albânia, conhecida como 'Terra das Águias'.")
    elif escolha == "3":
     print("Uau, que aventura! Croácia é um país  medieval e conhecido por diversos museus.")
     print("\n--- Curiosidade ---")
     print("A Croácia é conhecida por suas praias deslumbrantes no mar Adriático, paisagens naturais como o Parque Nacional dos Lagos de Plitvice e sua rica história e cultura, com cidades medievais como Dubrovnik.")
    else:
     print("Opção inválida. Por favor, escolha um número da lista.")
    break
    #  