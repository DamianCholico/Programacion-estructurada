print("\n--- EJERCICIO 4 ---")

import pandas as pd

df = pd.read_csv("pacientes.csv")

filas, columnas = df.shape
print(f"a) Hay {filas} pacientes y {columnas} columnas.")

faltantes = df.isna().sum()
columnas_con_faltantes = faltantes[faltantes > 0]
print("\nb) Columnas con valores faltantes:")
print(columnas_con_faltantes)

print("\nc) Tipo de dato por columna:")
print(df.dtypes)

print("\n--- EJERCICIO 5 ---")

alerta = df[(df["temp_c"] >= 38) & (df["fc_lpm"] > 100)]

print(f"b) Total de pacientes en alerta clínica: {len(alerta)}")
print(alerta[["id", "temp_c", "fc_lpm", "servicio"]])

print("\nc) Distribución por servicio:")
print(alerta["servicio"].value_counts())

print("\n--- EJERCICIO 6 ---")

df["imc"] = df["peso_kg"] / (df["estatura_m"] ** 2)

bins = [0, 18.5, 25, 30, 100]
labels = ["Bajo peso", "Normal", "Sobrepeso", "Obesidad"]
df["categoria_imc"] = pd.cut(df["imc"], bins=bins, labels=labels, right=False)

print("c) Pacientes por categoría de IMC:")
print(df["categoria_imc"].value_counts())

sin_imc = df["imc"].isna().sum()
print(f"\nPacientes sin IMC (NaN): {sin_imc}")
print("Motivo: Tienen valores faltantes (NaN) en la columna 'peso' y/o 'estatura':")
print(df[df["imc"].isna()][["id", "peso_kg", "estatura_m", "imc"]])

print("\n--- EJERCICIO 7 ---")

resumen = (
    df.groupby("servicio")
    .agg(
        num_pacientes=("id", "count"),
        temp_promedio=("temp_c", "mean"),
        fc_promedio=("fc_lpm", "mean")
    )
    .round(1)
    .sort_values(by="fc_promedio", ascending=False)
)

print("Resumen clínico por servicio:")
print(resumen)