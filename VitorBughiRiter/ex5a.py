nome = input("Digite o nome do jogador: ")
sal = float(input("Digite o salário do jogador: R$"))

aum = 0

if sal>= 0 and sal <= 1000:
    aum = sal * (20/100)
elif sal <= 5000:
    aum = sal * (10/100)
else:
    aum = sal * (5/100)
    
print("O jogador ",nome," recebeu um aumento de R$",aum,". O salário novo é de R$",sal+aum)