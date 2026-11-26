print(".:Média de Notas de Alunos:.")

notas=[] #atribui vetor a variavel notas 

nome = input("Digite o nome do Aluno:") # ler valor através do console

for i in range(4): #laço de repetição de 4 voltas
    #variavel nota recebe valor decimal
    nota = float(input(f"Digite a {i+1}ª nota:"))
    notas.append(nota) # add nota ao final do vetor notas

freq = float(input("Digite a freq. do aluno:"))

# sum soma e len pega o tamanho do vetor
media = sum(notas) / len(notas)

# avaliar resultado final com a média e freq
if media >= 7 and freq>=75:
    resultado = "Aprovado"
elif freq < 75:
    resultado = "Reprovado por falta"
else:
    resultado = "Reprovado por nota"

print("\n --- Resultado Final ---")
print(f"Aluno: {nome}")
print(f"Média: {media: .2f}")
print(f"frequência: {freq:.1f}%")
print(f"Situação final: {resultado}")