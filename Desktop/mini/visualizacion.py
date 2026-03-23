import matplotlib.pyplot as plt
import pandas as pd
import sqlite3

conexion = sqlite3.connect('produccion_maderera.db')    
consulta = """SELECT Turno, AVG("Horas Detencion") AS Promedio_Horas_Detencion FROM rendimiento GROUP BY Turno ORDER BY Turno ASC;"""



df = pd.read_sql_query(consulta, conexion)

conexion.close()

print("Datos para visualizacion:")

eje_x = df['Turno'].astype(str)
eje_y = df['Promedio_Horas_Detencion']

plt.bar(eje_x, eje_y, color=['blue', 'orange', 'green'])

plt.title('Rendimiento por Turno')
plt.xlabel('Turno') 
plt.ylabel('Horas Detencion Promedio')
plt.xticks(rotation=0)
plt.grid(axis='y', linestyle='--', alpha=0.7)

plt.show()

