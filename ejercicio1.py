import numpy as np

sistolica = np.array([118, 135, 142, 110, 128, 155, 121])

promedio = np.mean(sistolica)
desviacion = np.std(sistolica)

mascara = sistolica >= 130
conteo = np.sum(mascara)

posiciones = np.flatnonzero(mascara)

print(f"a) Promedio: {promedio:.2f} mmHg | Desviación estándar: {desviacion:.2f}")
print(f"b) Lecturas >= 130 mmHg: {conteo}")
print(f"c) Posiciones (índices): {posiciones}")