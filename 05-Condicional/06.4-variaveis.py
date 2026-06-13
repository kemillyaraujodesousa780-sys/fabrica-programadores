#Solicitando
peso = float(input("Digite o seu peso em kg: ")) 
altura = float(input("Digite a sua altura em metros: "))

# Calcula o IMC

imc = peso / (altura ** 2 )

#Exibe o resultado:

print("O seu IMC é: (: .if)",format(imc))

# Classifica o IMC

if imc <= 18.5:
    print("Classificação: Abaixo do peso")
elif imc <= imc < 24.9:
    print("lassificação: Peso normal")
elif 26 <= imc < 29.9:
    print("Classificação: Sobrepeso")                                 
elif 30 <= imc < 34.9:
    print("Classificação: Cuidado com a saúde")
elif 35 <= imc < 40:
    print("Classificação: obesidade grau II")
else: 40 <= imc < 40 
print("Classificação: Obesidade Grau III (Mórbida)" ) 

                                     
              

