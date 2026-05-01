codigo_estado = int(input("Digite o código do estado (1 a 5): "))
peso_toneladas = float(input("Digite o peso da carga em toneladas: "))
codigo_carga = int(input("Digite o código da carga (10 a 40): "))
 
peso_quilos = peso_toneladas * 1000
 
preco_por_quilo = (codigo_carga >= 10 and codigo_carga <= 20) * 100 + (codigo_carga >= 21 and codigo_carga <= 30) * 250 + (codigo_carga >= 31 and codigo_carga <= 40) * 340
 
preco_carga = peso_quilos * preco_por_quilo
 
percentual_imposto = (codigo_estado == 1) * 35 + (codigo_estado == 2) * 25 + (codigo_estado == 3) * 15 + (codigo_estado == 4) * 5 + (codigo_estado == 5) * 0
 
valor_imposto = preco_carga * (percentual_imposto / 100)
valor_total = preco_carga + valor_imposto
 
print("\n--- RESULTADOS ---")
print(f"Peso da carga em quilos: {peso_quilos} kg")
print(f"Preço da carga: R$ {preco_carga:.2f}")
print(f"Percentual de imposto: {percentual_imposto}%")
print(f"Valor do imposto: R$ {valor_imposto:.2f}")
print(f"Valor total transportado: R$ {valor_total:.2f}")