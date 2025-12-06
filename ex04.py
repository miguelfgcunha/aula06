numeros = []
qtde = int(input("Quer testar quantos números? "))
for i in range(qtde): 
    numero = int(input(f"Digite o {i+1}º número: "))
    numeros.append(numero)
print(f"Número digitados {numeros}")
print(f"Maior número digitado na lista: {max(numeros)}")
print(f"Menor número digitado na lista: {min(numeros)}")
print(f"Soma dos números digitados na lista: {sum(numeros)}")
print(f"Quantidade de números digitados na lista: {len(numeros)}")
numeros.sort() # ordenar em ordem crescente
print(f"Números em ordem crescente: {numeros}")
numeros.sort(reverse=True) # decrescente 
print(f"Números em ordem decrescente: {numero}")