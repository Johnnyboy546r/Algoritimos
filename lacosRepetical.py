print("Exercicios de Repetição")

print("\nLaço for/para\n")
for i in range(10):
    print(f"{i +1}ª volta!")

print("\nLaços de Repetição condicionais\n")
print("- Laço while/Enquanro -")
op1 = 0
while op1 == 0: #este laço primeiro testa, depois faz
    print("Para saltar para o do while digite 1 ou 0 para continuar")
    op1 = int(input("Digite 0 ou 1: "))

print("\n- Laço while/Enquanro -")
while True: #este laço faz primeiro testa depois
    print("Para encerrar o exercicio digite 1 ou 0 para continuar")
    op2 = int(input("Digite 0 ou 1: "))
    if op2 == 0:
        continue
    else:
        print("\nExercicios de laços encerrado pelo user!")
        break