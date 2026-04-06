a = float(input("Digite sua altura:"))
p = float(input("Digite o seu peso:"))

imc = p * (a * a)

if imc <= 18:
    print("Abaixo do peso")

elif imc <= 24.9:
    print("Peso Normal")

elif imc <= 29.9:
    print("excesso de peso")

elif imc <= 34.9:
    print("obesidade I")

elif imc <= 39.9:
    print("obesidade II")

else:
    print("obesidade III")