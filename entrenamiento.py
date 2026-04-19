import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import matplotlib.pyplot as plt
from matplotlib import colormaps


df = pd.read_csv('f1_dataset_clean.csv') 

features = [
    'GridPosition',
    'AvgFinishAtTrack',
    'RecentForm',
    'ConstructorPerformance'
]

X = df[features]
y = df['IsWinner']

df = df.sort_values(by=['season', 'round'])

# Usar últimas temporadas como test
train = df[df['season'] < 2023]
test = df[df['season'] >= 2023]

X_train = train[features]
y_train = train['IsWinner']

X_test = test[features]
y_test = test['IsWinner']

model = RandomForestClassifier(
    n_estimators=100,
    max_depth=8,
    class_weight='balanced',
    random_state=42
)

model.fit(X_train, y_train)

df_test = X_test.copy()

# Probabilidad de ganar
df_test['pred'] = model.predict_proba(X_test)[:, 1]

# Añadir info de carrera
df_test['season'] = df.loc[X_test.index, 'season']
df_test['round'] = df.loc[X_test.index, 'round']
df_test['driverId'] = df.loc[X_test.index, 'driverId']

# Elegir el más probable por carrera
predicted_winners = df_test.loc[
    df_test.groupby(['season', 'round'])['pred'].idxmax()
]

real_winners = df.loc[X_test.index]
real_winners = real_winners[real_winners['IsWinner'] == 1]

# Merge para comparar
comparison = predicted_winners.merge(
    real_winners[['season', 'round', 'driverId']],
    on=['season', 'round'],
    how='inner',
    suffixes=('_pred', '_real')
)

accuracy = (comparison['driverId_pred'] == comparison['driverId_real']).mean()

print("\nAccuracy por carrera:", accuracy)
print("\nEjemplo predicciones:")
print(predicted_winners.head())

# Usa el df_test que ya creaste (con columnas: pred, season, round, driverId, ...)
df_plot = df_test.copy()

def plot_top_drivers(season, round_num, top_n=10):
    
    race = df_plot[(df_plot['season'] == season) & (df_plot['round'] == round_num)]
    race = race.sort_values(by='pred', ascending=False).head(top_n)

    colors = plt.cm.viridis(race['pred'] / race['pred'].max())
    plt.bar(race['driverId'].astype(str), race['pred'], color=colors)

    plt.figure()
    plt.bar(race['driverId'].astype(str), race['pred'], color="Paired")
    plt.title(f'Probabilidad de ganar - Season {season} Round {round_num}')
    plt.xlabel('Driver')
    plt.ylabel('Probabilidad')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

plot_top_drivers(2024, 9)

