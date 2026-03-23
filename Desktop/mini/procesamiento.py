import pandas as pd
import sqlite3

archivo = "bd.xlsx"
df = pd.read_excel(archivo)

#1 Extracción
print("1. Extraccion de datos")
print(df.head())
print("\n")

#2 Transformacion
df['Rendimiento (%)'] = (df['Producto Terminado'] / df['Materia Prima Ingresada'] * 100).round(2)

print("2. Transformacion de datos")
print(df.head())
print("\n")

#Carga

conexion = sqlite3.connect('produccion_maderera.db')

df.to_sql('rendimiento', conexion, if_exists='replace', index=False)
print("3. Carga de datos a la base de datos SQLite")

conexion.close()