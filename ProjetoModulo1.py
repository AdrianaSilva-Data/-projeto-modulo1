# Programa para calcular a média de 3 notas de um aluno
# e mostrar se está aprovado, em recuperação ou reprovado

# Entrada de dados
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

# Cálculo da média
media = (nota1 + nota2 + nota3) / 3

# Exibição da média
print(f"\nA média do aluno foi: {media:.2f}")

# Verificação da situação do aluno
if media >= 7.0:
    print("Situação: Aprovado  ")
elif media >= 3.0:
    print("Situação: Recuperação  ")
else:
    print("Situação: Reprovado  ")