import pandas as pd
from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler

# Load data
df = pd.read_csv("data/crime_data.csv")

df = df.dropna()

# Normalize data (important ML step ⭐)
scaler = StandardScaler()
coords = scaler.fit_transform(df[['latitude','longitude']])

# Apply DBSCAN
model = DBSCAN(eps=0.3, min_samples=5)
df['cluster'] = model.fit_predict(coords)

# Crime density per cluster
density = df.groupby('cluster').size().reset_index(name='crime_density')

# Merge
df = df.merge(density, on='cluster')

df.to_csv("data/output.csv", index=False)

print("Advanced ML Model Completed")