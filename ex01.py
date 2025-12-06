print("Teste seu salário\n")
for i in range (1,4):
    print(f"---Funcionário {i}---")
    nome = input("Nome: ")
    salario = float(input("Salário: ").replace(',','.'))
    if salario > 3000: 
        desconto = salario * 0.11
    else:
        desconto = salario * 0.09
    salariofinal = salario - desconto 
    #resultados
    print("\n--Resultado--\n")
    print(f"Nome: {nome}")
    print(f"Salário: {salario:.2f}".replace(',','.'))
    print(f"Desconto: {desconto:.2f}".replace(',','.'))
    print(f"Salário final: {salariofinal:.2f}".replace(',','.'))
    