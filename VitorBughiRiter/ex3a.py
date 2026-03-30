codVend = int(input("Digite o código do vendedor: "))
codProd = int(input("Digite o código do produto: "))
precoUn = float(input("Digite o preço unitário do produto: "))
qtd = int(input("Digite a quantidade vendida: "))

precoTotal = precoUn * qtd
commissao = precoTotal * (5/100)

print("O vendedor de código [",codVend,"] vendeu ",qtd," unidades do produto de código [",codProd,"] gerando um total de R$",precoTotal,". O vendedor recebeu uma comissão de R$",commissao,".")