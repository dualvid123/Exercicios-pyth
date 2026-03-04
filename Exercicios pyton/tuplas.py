sorvete_de_frutas = ["banana","maçã","uva"]
coberturas = ["morango","chocolate"]
sobremesa= ['doce de leite', 'banana', 'bolo', 'mousse', 'torta', 'pudim']
 
pedido = input("informe seu pedido (fruta, doce): ")
 
if pedido == "fruta":
    for item in sorvete_de_frutas:
        print(item)
    escolha = input("Qual sorvete de fruta você escolhe? ")
 
elif pedido == "cobertura":
    for item in coberturas:
        print(item)
    escolha = input("Qual cobertura você quer? ")
 
elif pedido == "sobremesa":
    for item in sobremesa:
        print(item)
    escolha = input("Qual sobremesa você quer? ")
 
else:
    print("ESSA ESCOLHA NÃO PODE !!!!!!! ")