nome = input("Nome do cliente: ")
idade = int(input("Idade: "))
renda = float(input("Renda mensal: "))
valor_solicitado = float(input("Valor do empréstimo: "))
n_parcelas = int(input("Número de parcelas (3 a 24): "))
 
if idade > 18 and valor_solicitado <= (renda * 20):
    if n_parcelas <= 6:
        taxa = 0.05
    elif n_parcelas <= 12:
        taxa = 0.08
    else:
        taxa = 0.10
    
    pv = valor_solicitado
    n = n_parcelas
    
    pmt = pv * ((taxa * (1 + taxa) ** n) / ((1 + taxa) ** n - 1))
    total_pago = pmt * n
    juros_pagos = total_pago - pv
    
    print(f"\nEmpréstimo APROVADO para {nome}!")
    print(f"Valor financiado: R$ {pv:.2f}")
    print(f"Taxa de juros: {taxa * 100:.0f}% ao mês")
    print(f"Valor da parcela: R$ {pmt:.2f}")
    print(f"Valor total a ser pago: R$ {total_pago:.2f}")
    print(f"Total de juros pagos: R$ {juros_pagos:.2f}")
else:
    print(f"\nEmpréstimo NEGADO. O cliente não atende aos requisitos de aprovação.")