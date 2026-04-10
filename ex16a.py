def vl_total(vl, qtd):
    return vl * qtd

total_pag = vl_total(float(input("Digite o valor do produto: ")), int(input("Digite a quantidade do produto: ")))

print(total_pag)