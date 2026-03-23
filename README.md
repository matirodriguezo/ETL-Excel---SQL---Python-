# ETL Pipeline: Análisis de Producción Maderera

## Descripción del Proyecto
Este proyecto es una simulación a escala de un flujo de trabajo de Ingeniería de Datos (Data Engineering) aplicado a un entorno industrial. Consiste en un pipeline ETL (Extracción, Transformación y Carga) automatizado con Python, diseñado para procesar registros diarios de producción, calcular indicadores de rendimiento y almacenar la información en una base de datos relacional para su posterior análisis y visualización.

El objetivo es reemplazar el procesamiento manual en hojas de cálculo por una arquitectura robusta, escalable y tolerante a fallos.

## Arquitectura y Tecnologías
* **Extracción y Transformación:** Python + Pandas
* **Carga y Almacenamiento:** SQLite / PostgreSQL (vía SQLAlchemy)
* **Análisis Relacional:** Lenguaje SQL (Consultas agrupadas)
* **Visualización:** Matplotlib

## Estructura de Archivos
El proyecto se divide en tres módulos secuenciales:

1. `bd.xlsx`: Archivo de origen que simula el ingreso manual de datos en planta (Fecha, Turno, Materia Prima, Producto Terminado, Horas Detención).
2. `procesamiento.py`: Script principal (ETL). Extrae los datos crudos, aplica la lógica de negocio calculando el `Rendimiento (%)` matemático, maneja excepciones (archivos faltantes, divisiones por cero) y carga los datos limpios a la base de datos `produccion_maderera.db`.
3. `analisis_sql.py`: Script que se conecta al motor de base de datos y ejecuta una consulta SQL pura para agrupar los datos por turno y calcular métricas consolidadas (promedios y sumas).
4. `visualizacion.py`: Se conecta a la base de datos SQL, extrae el resumen matemático y renderiza un gráfico de barras comparativo del rendimiento promedio por turno.

## Instrucciones de Ejecución (Paso a Paso)

Para replicar este entorno en tu máquina local, sigue estos pasos:

**1. Clonar el repositorio y preparar el entorno:**
Asegúrate de tener Python instalado y agregado al PATH de tu sistema operativo.

**2. Instalar las dependencias necesarias:**
Abre una terminal en la carpeta del proyecto y ejecuta el siguiente comando para instalar las librerías requeridas:
```bash
pip install pandas openpyxl matplotlib sqlalchemy
