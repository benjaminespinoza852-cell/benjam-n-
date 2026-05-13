"""
Script para comparar el crecimiento de $10,000 a tasas del 5%, 10% y 15% durante 20 años.
Utiliza interés compuesto anual.

Fórmula: A = P(1 + r)^t
Donde:
- A = Monto final
- P = Principal (inversión inicial)
- r = Tasa de interés anual (en decimal)
- t = Tiempo en años
"""

import matplotlib.pyplot as plt
import pandas as pd

def calcular_crecimiento(principal, tasa_anual, años):
    """
    Calcula el crecimiento del dinero con interés compuesto.
    
    Args:
        principal: Monto inicial
        tasa_anual: Tasa de interés anual (en decimal, ej: 0.05 para 5%)
        años: Número de años
    
    Returns:
        Lista con el monto en cada año
    """
    resultados = []
    for año in range(años + 1):
        monto = principal * (1 + tasa_anual) ** año
        resultados.append(monto)
    return resultados

# Parámetros
principal = 10000  # $10,000
tasas = [0.05, 0.10, 0.15]  # 5%, 10%, 15%
años = 20

# Calcular crecimiento para cada tasa
resultados = {}
for tasa in tasas:
    resultados[f"{int(tasa*100)}%"] = calcular_crecimiento(principal, tasa, años)

# Crear DataFrame para mejor visualización
df = pd.DataFrame(resultados, index=range(años + 1))
df.index.name = "Año"

print("=" * 80)
print("COMPARACIÓN DE CRECIMIENTO DE $10,000 A DIFERENTES TASAS (20 AÑOS)")
print("=" * 80)
print("\nMonto en cada año:")
print(df.round(2).to_string())

print("\n" + "=" * 80)
print("RESUMEN FINAL (Año 20)")
print("=" * 80)

for tasa_str, valores in resultados.items():
    monto_final = valores[-1]
    ganancia = monto_final - principal
    ganancia_porcentaje = (ganancia / principal) * 100
    print(f"\nTasa del {tasa_str}:")
    print(f"  Monto final:     ${monto_final:,.2f}")
    print(f"  Ganancia total:  ${ganancia:,.2f}")
    print(f"  Ganancia %:      {ganancia_porcentaje:.2f}%")

# Crear gráfico
plt.figure(figsize=(12, 7))

años_lista = list(range(años + 1))
colores = ['#3498db', '#2ecc71', '#e74c3c']

for (tasa_str, valores), color in zip(resultados.items(), colores):
    plt.plot(años_lista, valores, marker='o', label=f"Tasa {tasa_str}", 
             linewidth=2.5, markersize=5, color=color)

plt.xlabel('Años', fontsize=12, fontweight='bold')
plt.ylabel('Monto ($)', fontsize=12, fontweight='bold')
plt.title('Crecimiento de $10,000 a Diferentes Tasas de Interés (20 Años)', 
          fontsize=14, fontweight='bold')
plt.legend(fontsize=11, loc='upper left')
plt.grid(True, alpha=0.3)
plt.ticklabel_format(style='plain', axis='y')

# Formatear eje Y con símbolo de dólar
ax = plt.gca()
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x:,.0f}'))

plt.tight_layout()
plt.savefig('crecimiento_comparacion.png', dpi=300, bbox_inches='tight')
print("\n" + "=" * 80)
print("Gráfico guardado como 'crecimiento_comparacion.png'")
print("=" * 80)

plt.show()
