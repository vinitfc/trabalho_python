cp1 = float(input("Digite a nota do Checkpoint 1: "))
cp2 = float(input("Digite a nota do Checkpoint 2: "))
cp3 = float(input("Digite a nota do Checkpoint 3: "))
sp1 = float(input("Digite a nota da Sprint 1: "))
sp2 = float(input("Digite a nota da Sprint 2: "))
gs = float(input("Digite a nota da Global Solution: "))
 
menor = cp1
 
if cp2 < menor:
    menor = cp2
if cp3 < menor:
    menor = cp3
 
soma_checkpoints = cp1 + cp2 + cp3 - menor
 
media_semestre = (soma_checkpoints + sp1 + sp2) / 4
 
media_final = (media_semestre * 0.4) + (gs * 0.6)
 
print(f"Média do semestre (sem peso): {media_semestre:.1f}")
print(f"Média do semestre com peso: {media_final:.1f}")