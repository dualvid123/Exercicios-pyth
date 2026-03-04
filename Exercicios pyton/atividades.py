print("Bem vindo a nossa conceoncessionária🚗")
marcaCarro = str(input("Nos temos no momento carros da marca Volkswagen, Chevrolet e Ford. De qual marca vc prevere "))
if marcaCarro == "Volkswagen":
    carrosVolks = str(input("ok, carros da Volks, os carros que nos temos da Volkswagen são: Gol, Golf e Saveiro "))
    if carrosVolks == "Gol":
        print("Muito bem nos temos disponivel então se for a escolha de vcs ja podem ir pagar que eu vou prepara o carro pra vcs e muito obg por pegar o seu carro com nosco")
    elif carrosVolks == "Golf":
        pinturaGolf = str(input("Certo, o Golf a gente tem nas cores solidas e metalicas qual a sua escolha "))
        if pinturaGolf == "solida":
            print("Uma boa escolha nos temos nessa cor agora ja pode se dirigir pro caixa acerta a documentação do carro que eu vou prepra ele pra vcs")
        elif pinturaGolf == "metalica":
            print("infelizmente nos não temos no momento dessa cor")
    elif carrosVolks == "saveiro":
        print("Muito bem nos temos disponivel então se for a escolha de vcs ja podem ir pagar que eu vou prepara o carro pra vcs e muito obg por pegar o seu carro com nosco")
elif marcaCarro == "Chevrolet":
    carrosChevro = str(input("ok, carros da Chevrolet, os carros que nos temos da Chevrolet são: Onix e Tracker "))
    if carrosChevro == "Onix":
        print("Muito bem nos temos disponivel então se for a escolha de vcs ja podem ir pagar que eu vou prepara o carro pra vcs e muito obg por pegar o seu carro com nosco")
    elif carrosChevro == "Tracker":
        pinturaTracker = str(input("Certo, o Tracker a gente tem nas cores solidas e metalicas qual a sua escolha "))
        if pinturaTracker == "solida":
            print("Uma boa escolha nos temos nessa cor agora ja pode se dirigir pro caixa acerta a documentação do carro que eu vou prepra ele pra vcs")
        elif pinturaTracker == "metalica":
            print("infelizmente nos não temos no momento dessa cor")
elif marcaCarro == "Ford":
    carrosFord = str(input("ok, carros da Ford, os carros que nos temos da Ford são: FordKa e o Focus "))
    if carrosFord == "FordKa":
        print("Infelizmente nos não temos este por agora já compraram os ultimo mas deixa seu numero com a gente que nos avisamos quando tiver")
    elif carrosFord == "Focus":
        pinturaFocus = str(input("Certo, o Focus a gente tem nas cores solidas e metalicas qual a sua escolha "))
        if pinturaFocus == "solida":
            print("infelizmente nos não temos no momento dessa cor")
        elif pinturaFocus == "metalica":
            print("Uma boa escolha nos temos nessa cor agora ja pode se dirigir pro caixa acerta a documentação do carro que eu vou prepra ele pra vcs")
   
 