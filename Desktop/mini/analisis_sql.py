import pandas as pd
import sqlite3

conexion = sqlite3.connect('produccion_maderera.db')


consulta = """SELECT Turno, 

COUNT(Fecha) AS Dias_Registrados,
SUM("Materia Prima Ingresada") AS Total_Materia_Prima_Ingresada,
SUM("Producto Terminado") AS Total_Produccion,
ROUND(AVG("Rendimiento (%)"), 2) AS Promedio_Rendimiento,
SUM("Horas Detencion") AS Total_Horas_Detencion
FROM rendimiento GROUP BY Turno ORDER BY Turno ASC;"""


df_resultado = pd.read_sql_query(consulta, conexion)
print("Resultados del analisis SQL:")
print(df_resultado) 
conexion.close()

