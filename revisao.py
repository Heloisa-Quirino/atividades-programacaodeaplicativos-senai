nome = "Ana"    #string
idade = 20      #int
nota = 9.8      #float
aprovado = True     #bool

print(f"nome: {nome},idade: {idade},nota: {nota},situação: {aprovado}")

x = 1
x = x + 2
x += 2

if nota >= 6:
    print("aprovado")
elif nota >= 4:
    print("recuperacao") 
else:
    print("reprovado")
    
    
for i in range (1,11):
    if i == 5:
        continue #pulando uma interacao com o continue
    print(f"5 X {i} = {5*i}")


soma = 0    
while True: #laco de repeticao infinito
    n = int (input("digite o valor para somar: "))
    soma += n
    print("soma total: ",soma)
    if soma >= 100:
        break    #finalizando o laco com o comando break          