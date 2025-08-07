from flask import Flask, render_template, request
import numpy as np
import pandas as pd
import pickle
from scipy.cluster.hierarchy import linkage, fcluster

app = Flask(__name__)

# Load scaler
scaler = pickle.load(open('scaler.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    likes = int(request.form['likes'])
    comments = int(request.form['comments'])
    shares = int(request.form['shares'])

    features = np.array([[likes, comments, shares]])
    features_scaled = scaler.transform(features)

    # Load full dataset to re-create clustering (not optimal for large data)
    df = pd.read_csv('social_users.csv')
    X = df[['likes', 'comments', 'shares']]
    X_scaled = scaler.transform(X)

    linked = linkage(X_scaled, method='ward')
    full_clusters = fcluster(linked, t=4, criterion='maxclust')

    # Include new user in clustering
    X_new = np.vstack([X_scaled, features_scaled])
    linked_new = linkage(X_new, method='ward')
    clusters = fcluster(linked_new, t=4, criterion='maxclust')

    new_user_cluster = clusters[-1]

    return render_template('index.html', prediction=f'User belongs to Group: {new_user_cluster}')

if __name__ == '__main__':
    app.run(debug=True)
