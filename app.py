aparelho = input("Digite o nome do aparelho: ")
potencia = int(input("Digite a potencia do aparelho: (W)"))
Tempo_medio = float(input("Digite o tempo medio de uso por dia: "))

consumoMensal = (potencia * Tempo_medio * 30)/1000

valor_kwh = 0.75

custo_mensal = consumoMensal * valor_kwh

print("\nAparelho:", aparelho)
print(f"Consumo estimado: {consumoMensal:.2f} kWh/mês")
print(f"Custo estimado: R$ {custo_mensal:.2f} por mês")