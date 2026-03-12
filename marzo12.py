# Calculadora de inversión con interés compuesto mensual

capital_inicial = float(input("Ingresa tu capital inicial: $"))
meses = int(input("¿Cuántos meses deseas invertir? "))

tasa_interes = 0.05  # 5% mensual

capital_actual = capital_inicial

print("\n--- Detalles de tu inversión ---")
print(f"Capital inicial: ${capital_inicial:.2f}")
print(f"Tasa de interés: {tasa_interes * 100}% mensual")
print(f"Período: {meses} meses\n")

for mes in range(1, meses + 1):
    interes_ganado = capital_actual * tasa_interes
    capital_actual += interes_ganado
    print(f"Mes {mes}: ${capital_actual:.2f}")

ganancia_total = capital_actual - capital_inicial

print(f"\n--- Resumen Final ---")
print(f"Capital final: ${capital_actual:.2f}")
print(f"Ganancia total: ${ganancia_total:.2f}")
print(f"Porcentaje de ganancia: {(ganancia_total / capital_inicial) * 100:.2f}%")