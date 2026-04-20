import requests 
import fastf1
from fastf1 import plotting
import pandas as pd
import os


fastf1.Cache.enable_cache('./fastf1_cache') # create a folder with all information of seasons 

seasons = [2018, 2019, 2020, 2021, 2022, 2023, 2024] # years for extrac information

def extract_race_results(season, round_num):
    try:
        session = fastf1.get_session(season, round_num, 'R') # information only for race
        session.load(telemetry=False, weather=False) 

        resultados = session.results

        if resultados is None or resultados.empty:
            return None

        race_info = { # Info race only
            'season': season,
            'round': round_num,
            'raceName': session.event['EventName']
        }

        race_data = [] # list to store the extracted information 

        for _, driver in resultados.iterrows(): # iterator for a dataframe
            position = driver.get('Position')

            row = { # Information to be extrated
                'season': season,
                'round': round_num,
                'driverId': driver.get('DriverNumber'),
                'constructorId': driver.get('TeamID'),
                'GridPosition': driver.get('GridPosition'),
                'FinishingPosition': position,
                'Points': driver.get('Points', 0),
                'Status': driver.get('Status'),
                'IsWinner': 1 if position == 1 else 0,
                **race_info
            }

            race_data.append(row) 

        return pd.DataFrame(race_data) # Data structure

    except Exception as e:
        print(f"Error en {season} - Round {round_num}: {e}")
        return None

def build_dataset():
    all_races = []

    print("Extrayendo datos...")

    for season in seasons:
        print(f"Temporada {season}")

        try:
            schedule = fastf1.get_event_schedule(season) # obtain calendary of seasons

            for _, event in schedule.iterrows(): 
                round_num = event.get('RoundNumber')

                if pd.isna(round_num): # identifies null values
                    continue

                df = extract_race_results(season, int(round_num)) # Extract of the library all race results for seasons

                if df is not None:
                    all_races.append(df)
                    print(f"  Round {round_num} OK")

        except Exception as e:
            print(f"Error temporada {season}: {e}")

    if not all_races:
        raise ValueError("No se obtuvieron datos")

    dataset = pd.concat(all_races, ignore_index=True)

    return dataset

dataset = build_dataset()
print(dataset.head())


dataset = dataset.sort_values(by=['season', 'round']) # organize dataset for season and round

output_path = os.path.abspath('f1_dataset.csv') 

if dataset.empty:
    print("Dataset vacío, no se generó CSV")
else:
    dataset.to_csv(output_path, index=False, encoding='utf-8')

    print("CSV generado correctamente")
    print(f"Ruta: {output_path}")
    print(f"Filas: {len(dataset)} | Columnas: {len(dataset.columns)}")