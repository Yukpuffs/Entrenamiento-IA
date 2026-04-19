import requests 
import fastf1
from fastf1 import plotting
import pandas as pd
import os


fastf1.Cache.enable_cache('./fastf1_cache')

seasons = [2018, 2019, 2020, 2021, 2022, 2023, 2024]

def extract_race_results(season, round_num):
    try:
        session = fastf1.get_session(season, round_num, 'R')
        session.load(telemetry=False, weather=False)

        resultados = session.results

        if resultados is None or resultados.empty:
            return None

        race_info = {
            'season': season,
            'round': round_num,
            'raceName': session.event['EventName']
        }

        race_data = []

        for _, driver in resultados.iterrows():
            position = driver.get('Position')

            row = {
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

        return pd.DataFrame(race_data)

    except Exception as e:
        print(f"Error en {season} - Round {round_num}: {e}")
        return None

def build_dataset():
    all_races = []

    print("Extrayendo datos...")

    for season in seasons:
        print(f"Temporada {season}")

        try:
            schedule = fastf1.get_event_schedule(season)

            for _, event in schedule.iterrows(): 
                round_num = event.get('RoundNumber')

                if pd.isna(round_num):
                    continue

                df = extract_race_results(season, int(round_num))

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


dataset = dataset.sort_values(by=['season', 'round'])

output_path = os.path.abspath('f1_dataset.csv')

if dataset.empty:
    print("Dataset vacío, no se generó CSV")
else:
    dataset.to_csv(output_path, index=False, encoding='utf-8')

    print("CSV generado correctamente")
    print(f"Ruta: {output_path}")
    print(f"Filas: {len(dataset)} | Columnas: {len(dataset.columns)}")