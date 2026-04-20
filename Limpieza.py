import pandas as pd

df = pd.read_csv('f1_dataset.csv')

print("Shape inicial:", df.shape) # return the dimentions of a dataframe

df['season'] = df['season'].astype(int)
df['round'] = df['round'].astype(int)
df['GridPosition'] = pd.to_numeric(df['GridPosition'], errors='coerce') # error handling
df['FinishingPosition'] = pd.to_numeric(df['FinishingPosition'], errors='coerce')

df = df.dropna(subset=['FinishingPosition']) # detelete null values
df = df[df['FinishingPosition'] > 0]

# 1. Promedio histórico en circuito
df['AvgFinishAtTrack'] = (
    df
    .groupby(['driverId', 'raceName'])['FinishingPosition']
    .transform(lambda x: x.shift().expanding().mean()) # historic avg
)

df['RecentForm'] = (
    df
    .groupby('driverId')['FinishingPosition']
    .transform(lambda x: x.shift().rolling(10).mean()) # 10 historic data
)

df['GridToFinishDelta'] = df['GridPosition'] - df['FinishingPosition'] # defines the driver's improvement relative to the starting and finishing positions

df['ConstructorPerformance'] = (
    df
    .groupby(['constructorId', 'season'])['Points']
    .transform(lambda x: x.shift().expanding().mean())
)

df.fillna({ # change the null data with the avg
    'AvgFinishAtTrack': df['FinishingPosition'].mean(),
    'RecentForm': df['FinishingPosition'].mean(),
    'ConstructorPerformance': df['Points'].mean()
}, inplace=True)


df = df.sort_values(by=['season', 'round'])


print("Shape final:", df.shape)
print(df.head())

df.to_csv('f1_dataset_clean.csv', index=False) # return clean csv

print("CSV limpio guardado como: f1_dataset_clean.csv")