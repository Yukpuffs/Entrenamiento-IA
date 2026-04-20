# Proyecto de entrenamiento neurona sobre F1 🏎️

## Este proyecto busca encontrar o predecir el ganador de una carrera de F1 por medio de datos historicos (2018-2025). <br> La fuentes que nos sirven para obtener toda esta información es la libreria de Python <b> Fast F1 </b>.

### Pasos: 

1. <b> Instalar librerias necesarias: 🏁 </b> <br>
    ```bash
    pip install fastf1 # Obteción de información 
    pip install pandas # Limpieza de Información  
    pip install os #Rutas de carpetas mas cortas) 
    pip install matplotlip #Generar graficos
    pip install scikit-learn # Para analisis predictivo
    ```

2. <b> Hacer consumo de la libreria fastf1 </b>

    Lo primero que debemos hacer es determinar el rango en el cual se van a escoger los datos (2018-2025) y definir de que queremos ver los datos (FP1, PF2 o Carrera) para hacer el consumo de datos correctamente.

    Ademas, se debe identificar que datos vamos a obtener de la liberia.
    
    | Name | Description |
    | --- | --- |
    | Season | Año de la temporada  |
    | round | El numero de la season o carrera  |
    | raceName | Nombre del circuito o carrera |
    | driverId | Numero del corredor |
    | constructorId | Show file differences that|
    | FinishingPosition | Posicion en la que el corredor terminó la carrera|
    | Status | Si finalizó o no la carrera|
    | IsWinner | Identifica si fue ganador o no (1 o 0)|

    Ya con todos los datos identificados se procede a realizar el dataset y crear el csv con la información ya recolectada.

3. <b> Limpieza del Dataset </b> 🧹 <br>

    La limpieza del dataset se realiza para:

    - Valores faltantes (NaN)

    - Rellenar con media para columnas numéricas

    - Rellenar con moda para categóricas

    - Verificación de rangos

    - IsWinner debe ser 0 o 1

    - Indicar que tipo de dato es

    Ejemplo: 

    ``` python
    df['season'] = df['season'].astype(int)
    df['round'] = df['round'].astype(int)
    df['GridPosition'] = pd.to_numeric(df['GridPosition'], errors='coerce')
    df['FinishingPosition'] = pd.to_numeric(df['FinishingPosition'], errors='coerce')
    ```

    Luego de haber realizado la limpieza retorna un archivo nuevo mejorado.

4. <b> Entrenamiento predictivo </b> 🤖 <br>

    Luego de obtener el CSV con los datos limpios se procede a entrenar la neurona con la información.

    Ejemplo:
    
    ``` python
    features = [
    'GridPosition',
    'AvgFinishAtTrack',
    'RecentForm',
    'ConstructorPerformance',
    ]
    ``` 
    Tambien indicandole con que información va a ser entrenada y con cual va a predecir 

    ``` python
    train = df[df['season'] < 2024]
    test = df[df['season'] >= 2024]
    ``` 

    Principalmente el modelo no predice con mucha exactitud por la falta de datos con la que fue entrenada, por ahora da una exactitud de 37.5 por ganador de cada carrera. Lo cual lo compara con los ganadores reales de cada carrera.

    ``` python
    ``` 
