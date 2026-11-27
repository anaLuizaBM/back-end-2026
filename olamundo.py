altura = float(input("digite sua altura: "))
peso = float(input("digite seu peso: ")) 

imc = peso / (altura * altura)
print(imc)

#Análise detalhadad dos pesos

if imc < 18.5:
    print ("Peso abaixo do normal")
elif imc < 24.9: 
    print("Peso normal")
elif imc < 29.9:
    print("Está em sobrepeso")
elif imc < 34.9:
    print("Obesidade grau 1")
elif imc < 39.9:
    print("Obesidade grau 2")
else:
    print("Obesidade grau 3")