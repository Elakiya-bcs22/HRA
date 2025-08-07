import pandas as pd
import pickle
from sklearn.preprocessing import StandardScaler
from scipy.cluster.hierarchy import linkage, fcluster


df = pd.read_csv('social_users.csv')
X = df[['likes', 'comments', 'shares']]


scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

with open('scaler.pkl', 'wb') as f:
    pickle.dump(scaler, f)



linked = linkage(X_scaled, method='ward')
df['Cluster'] = fcluster(linked, t=4, criterion='maxclust')


df.to_csv("clustered_users.csv", index=False)