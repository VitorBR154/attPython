def maior_idade(idade):
    
    if idade >= 18:
        return "Maior de idade"
    else:
        return "Menor de idade"
    
ver_idade = maior_idade(int(input("Digite a idade: ")))

print(ver_idade)