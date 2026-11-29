import numpy as np

glucosa = np.array([
    [95, 102, 99],
    [140, 135, 148],
    [88, 91, 85],
    [110, 118, 125]
])

prom_paciente = np.mean(glucosa, axis=1)

prom_dia = np.mean(glucosa, axis=0)
dia_mas_alto = np.argmax(prom_dia) + 1

indice_plano = np.argmax(glucosa)
fila, columna = np.unravel_index(indice_plano, glucosa.shape)

print("a) Promedio por paciente:", np.round(prom_paciente, 2))
print(f"b) Promedio por día: {np.round(prom_dia, 2)} -> El día más alto fue el Día {dia_mas_alto}")
print(f"c) Valor máximo ({glucosa[fila, columna]} mg/dL): Paciente {fila + 1}, Día {columna + 1}")