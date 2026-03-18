vlInicial = float(input("Qual o preço inicial do veiculo? "))

vlImp = vlInicial *(45/100)
vlLucro = vlInicial * (12/100)

print("O valor total a ser pago pelo cliente é de R$",vlInicial + vlImp + vlLucro)