# Listas contendo dicionários de animais
mamifero = [
    {"leão": {"alimento": "Carne (girafas, zebras, antilopes, búfalos)", "quantidade": "5 a 7 kg por dia"}},
    {"pantera": {"alimento": "Carne (aves, peixes, tartarugas, pequenos mamiferos)", "quantidade": "3 a 5 kg por dia"}},
    {"girafa": {"alimento": "folhagem (folhas de diversas arvores e arbustos, folha de acácia, pequenos brotos e rebentos de arvores, flores e frutos)", "quantidade": "30 kg por dia"}},
    {"elefante": {"alimento": "folhagem (folhas, casca de arvores, frutas e raizes, minerais e sal, gramineas)", "quantidade": "150 a 200 kg por dia"}},
    {"sagui": {"alimento": "onívoro(frutas, legumes, proteinas e fontes de insetos)", "quantidade em porcentagem": "45% para exsudatos, 35% para frutos, 15% para materia animal, 5% para outros por dia"}},
    {"gorila": {"alimento": "herbivoro (folha, casca de arvores, invertebrados, frutas )", "quantidade": "18 a 30 kg por dia"}},
    {"onça": {"alimento": "Carne (capivaras, queixadas, preguiças, gado, peixes, aves e repteis)", "quantidade": "35 a 40 kg por semana"}},
    {"hipopotamo": {"alimento": "onívora (raizes, frutas, folhas)", "quantidade": "40 kg por dia"}},
    {"anta": {"alimento": "onivora (plantas aquaticas, brotos, ramos, folhas, casca de arvores e frutos)", "quantidade": "8 a 9 kg por dia"}},
    {"zebra": {"alimento": "herbivora (frutas, folhas, casca, galhos, ervas, ração)", "quantidade": "2 a 5 kg por dia"}}
]

aves = [
    {"arara": {"alimento": "onivora (frutas, invertebrados, semente, nozes, verduras)", "quantidade": "60%, do seu dia", "observação": "filhote"}},
    {"avestruz": {"alimento": "onivora (frutas, pequenos animais, semente, nozes, verduras, pedras )", "quantidade": "4 kg por dia de pasto verde"}},
    {"maritacas": {"alimento": "frutifera (frutas, vegetais)", "quantidade": "14 a 25 gramas por dia"}}
]
repteis = [
    {"cobras":{"alimento": "roedores, aves e alguns casos répteis ","quantidade":"7 a 14 dias", "observação": "cobras jovens de 5 a 7 dias; cobras maiores a cada 2 a 3 semanas; cobras em reprodução alimentação frequênte"}},
    {"jacaré":{"alimentação": "peixes, ratos, coelho e até mesmo carne bovina e frango", "quantidade":"aproximadamente 1 kg por semana"}},
    {"jabuti":{"alimentação": "vegetais, folhas verdes, frutas, proteína animal, cálcio", "quantidade": "uma vez por dia"}},
    {"tartaruga":{"alimentação": "folhas verdes, legumes, frutas, flores, ervas, vegetais, insetos, caranguejos, moluscos, camarões, peixes pequenos", "quantidade":"2 kg por dia", "observação":"tartarugas marinhas 2 a 2,5 kg; enquanto a doce é 2 kg"}}
    
]

def buscar_info(animal, lista_animais):
    for dicionario in lista_animais:
        if animal in dicionario:
            return dicionario[animal]
    return None

def exibir_animal(nome_animal, classe_animal):
    if classe_animal == "mamifero":
        info = buscar_info(nome_animal, mamifero)
    elif classe_animal == "ave":
        info = buscar_info(nome_animal, aves)
    else:
        print("Classe inválida. Por favor, digite 'mamifero' ou 'ave'.")
        return
    
    if info:
        print(f"\nInformações sobre o {nome_animal.capitalize()}:")
        print(f"Alimento Ideal: {info.get('alimento', 'Não informado')}")
        print(f"Quantidade Diária: {info.get('quantidade', info.get('quantidade em porcentagem', 'Não informado'))}")
        if "observação" in info:
            print(f"Observação: {info['observação']}")
    else:
        print(f"{nome_animal.capitalize()} não está no zoológico.")

def sistema_zoologico():
    print("Bem-vindo ao sistema de alimentação do zoológico!") 
    while True:
        nome = input("\nDigite o nome do animal (ou 'sair' para encerrar): ").lower()      
        if nome == "sair":
            print("Encerrando o sistema.")
            break
        classe = input("Digite a classe do animal ('mamifero' ou 'ave'): ").lower()
        exibir_animal(nome, classe)

sistema_zoologico()


       

