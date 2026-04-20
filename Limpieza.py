import pandas as pd

df = pd.read_csv('f1_dataset.csv')

print("Shape inicial:", df.shape)

df['season'] = df['season'].astype(int)
df['round'] = df['round'].astype(int)
df['GridPosition'] = pd.to_numeric(df['GridPosition'], errors='coerce')
df['FinishingPosition'] = pd.to_numeric(df['FinishingPosition'], errors='coerce')

df = df.dropna(subset=['FinishingPosition'])
df = df[df['FinishingPosition'] > 0]

# 1. Promedio histórico en circuito
df['AvgFinishAtTrack'] = (
    df
    .groupby(['driverId', 'raceName'])['FinishingPosition']
    .transform(lambda x: x.shift().expanding().mean())
)

# 2. Forma reciente (últimas 5)
df['RecentForm'] = (
    df
    .groupby('driverId')['FinishingPosition']
    .transform(lambda x: x.shift().rolling(10).mean())
)

# 3. Mejora desde grid
df['GridToFinishDelta'] = df['GridPosition'] - df['FinishingPosition']

# 4. Rendimiento constructor
df['ConstructorPerformance'] = (
    df
    .groupby(['constructorId', 'season'])['Points']
    .transform(lambda x: x.shift().expanding().mean())
)

df.fillna({
    'AvgFinishAtTrack': df['FinishingPosition'].mean(),
    'RecentForm': df['FinishingPosition'].mean(),
    'ConstructorPerformance': df['Points'].mean()
}, inplace=True)


df = df.sort_values(by=['season', 'round'])


print("Shape final:", df.shape)
print(df.head())

df.to_csv('f1_dataset_clean.csv', index=False)

print("CSV limpio guardado como: f1_dataset_clean.csv")