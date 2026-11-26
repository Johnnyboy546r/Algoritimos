print(".:Controle de estoque:.")

produto = input("\nDigite o nome do produto:")

vendas=[]

for i in range(4):
    quantidade = int(input(f"Digite a quantidade vendida no {i+1}ª mês:"))
    vendas.append(quantidade) #append add valor ao final do valor

estoque = int(input("Digite a quantitade atual de estoque: "))

media_vendas = sum(vendas) / len(vendas)
total_vendas = sum(vendas)
maior_venda = max(vendas)
menor_venda = min(vendas)

if estoque == 0:
    situacao ="Produto Esgotado"
elif media_vendas > estoque and estoque > 0:
    situacao = "Estoque Baixo"
else:
    situacao = "Estoque Adequado"

print("\n--- Resultado de Estoque ---")
print(f"Produto : {produto}")
print(f"Média de vendas : {media_vendas: .2f}")
print(f"Total de vendas: {total_vendas}")
print(f"Maior venda: {maior_venda}")
print(f"Menos venda: {menor_venda}")
print(f"Estoque atual: {estoque}")
print(f"Situação: {situacao}")