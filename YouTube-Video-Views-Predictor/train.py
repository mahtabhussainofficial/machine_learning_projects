import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
import joblib

data = {
    'video_length_mins': [5, 8, 10, 12, 15, 7, 20, 18, 6, 14],
    'thumbnail_score':   [6, 7, 8, 7, 9, 5, 9, 8, 6, 8],
    'views_k':           [12, 22, 35, 30, 55, 14, 70, 60, 15, 45] 
}
df = pd.DataFrame(data)

X = df[['video_length_mins', 'thumbnail_score']]
y = df['views_k']

model = LinearRegression()
model.fit(X, y)

predictions = model.predict(X)
cost = mean_squared_error(y, predictions) / 2
print(f"Model Train Ho Gaya! Final Cost (Error): {cost:.2f}")

joblib.dump(model, 'youtube_model.pkl')
