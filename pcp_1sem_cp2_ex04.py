nome = input("Nome do funcionário: ")
cargo = int(input("Cargo (1-Gerente, 2-Analista, 3-Assistente, 4-Estagiário): "))
sal_base = float(input("Salário base: "))
h_extras = float(input("Total de horas extras: "))
faltas = int(input("Total de faltas no mês: "))
tem_bonus = input("Recebeu bônus por desempenho? (s/n): ")
 
valor_extras = sal_base * 0.015 * h_extras
 
if tem_bonus.lower() == 's':
    if cargo == 1:
        valor_bonus = 1000.0
    elif cargo == 2:
        valor_bonus = 500.0
    elif cargo == 3:
        valor_bonus = 300.0
    elif cargo == 4:
        valor_bonus = 100.0
    else:
        valor_bonus = 0.0
else:
    valor_bonus = 0.0
 
valor_descontos = sal_base * 0.02 * faltas
 
salario_bruto = sal_base + valor_extras + valor_bonus
total_acrescimos = valor_extras + valor_bonus
salario_final = salario_bruto - valor_descontos
 
print(f"\n--- Holerite: {nome} ---")
print(f"Salário Bruto: R$ {salario_bruto:.2f}")
print(f"Total de Acréscimos: R$ {total_acrescimos:.2f}")
print(f"Total de Descontos: R$ {valor_descontos:.2f}")
print(f"Salário Final: R$ {salario_final:.2f}")