import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder

df = pd.read_csv('f1_dataset_clean.csv') # Load clean dataset

df = df.sort_values(by=['season', 'round']) # Organize dataset by season and round

df = df.fillna(0) # Replace null values

if 'TireCompounds' in df.columns: # Encode tire compounds because RandomForest does not understand strings

    le = LabelEncoder()

    df['TireCompounds'] = le.fit_transform(
        df['TireCompounds'].astype(str)
    )

features = [ # Features for training

    # Driver performance
    'GridPosition',
    'AvgFinishAtTrack',
    'RecentForm',
    'ConstructorPerformance',

    # Strategy
    'PitStops',
    'TireCompounds',

    # Weather
    'AvgAirTemp',
    'AvgTrackTemp',
    'AvgHumidity',
    'AvgWindSpeed',
    'Rainfall'
]

for col in features: # Verify missing columns

    if col not in df.columns:

        print(f'Column missing: {col}')

        df[col] = 0         # Create the column with default values

X = df[features] # Independent variables

y = df['IsWinner'] # Target variable

train = df[df['season'] < 2024]
test = df[df['season'] >= 2024] # Use last seasons as test

# If dataset only contains 2024
if train.empty:

    print("\nNo seasons before 2024")
    print("Using train_test_split instead...\n")

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

else:

    X_train = train[features]
    y_train = train['IsWinner']

    X_test = test[features]
    y_test = test['IsWinner']

# Debug information
print("\n====================")
print("DEBUG")
print("====================")

print("Dataset shape:", df.shape)
print("X_train shape:", X_train.shape)
print("X_test shape:", X_test.shape)

model = RandomForestClassifier( # Random Forest model
    n_estimators=100,
    max_depth=8,
    class_weight='balanced',
    random_state=42
)

model.fit(X_train, y_train) # Train model

df_test = X_test.copy()# Create test dataframe

df_test['pred'] = model.predict_proba(X_test)[:, 1] # Probability of winning

# Add race information
df_test['season'] = df.loc[X_test.index, 'season']
df_test['round'] = df.loc[X_test.index, 'round']
df_test['driverId'] = df.loc[X_test.index, 'driverId']

# Choose the most probable driver by race
predicted_winners = df_test.loc[
    df_test.groupby(['season', 'round'])['pred'].idxmax()
]

# Real winners
real_winners = df.loc[X_test.index]

real_winners = real_winners[
    real_winners['IsWinner'] == 1
]

# Merge predictions and real winners
comparison = predicted_winners.merge(
    real_winners[['season', 'round', 'driverId']],
    on=['season', 'round'],
    how='inner',
    suffixes=('_pred', '_real')
)

accuracy = ( # Accuracy by race
    comparison['driverId_pred']
    ==
    comparison['driverId_real']
).mean()

print("\nAccuracy por carrera:", accuracy)

print("\nEjemplo predicciones:")
print(predicted_winners.head())

df_plot = df_test.copy() # Copy dataframe for plots

# Function to plot top drivers
def plot_top_drivers(season, round_num, top_n=10):
    
    race = df_plot[     # Filter specific race
        (df_plot['season'] == season)
        &
        (df_plot['round'] == round_num)
    ]

    # Sort by probability
    race = race.sort_values(
        by='pred',
        ascending=False
    ).head(top_n)

    # Convert probability to percentage
    race['pred_percent'] = race['pred'] * 100

    colors = plt.cm.viridis(     # Color map
        race['pred'] / race['pred'].max()
    )

    plt.figure(figsize=(12, 6))     # Create plot
    plt.bar(
        race['driverId'].astype(str),
        race['pred_percent'],
        color=colors
    )

    plt.title(     # Plot title
        f'Probabilidad de ganar - Season {season} Round {round_num}'
    )

    # Labels
    plt.xlabel('Driver')
    plt.ylabel('Probabilidad (%)')

    # Rotate labels
    plt.xticks(rotation=45)

    # Adjust layout
    plt.tight_layout()

    # Show graph
    plt.show()

plot_top_drivers(2024, 2) # Example plot
