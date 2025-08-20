# Entrada do número de pacientes
n = int(input().strip())

# Lista para armazenar pacientes
pacientes = []

# Loop para entrada de dados
for _ in range(n):
    nome, idade, status = input("nome").strip().split(", ")
    idade = int(idade)
    pacientes.append((nome, idade, status))
