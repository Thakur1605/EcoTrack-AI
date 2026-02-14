import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

print("Loading dataset...")

data = pd.read_csv("aqi.csv")

# select useful columns
data = data[['AQI', 'PM2.5', 'PM10', 'NO2', 'CO']].dropna()

X = data[['PM2.5', 'PM10', 'NO2', 'CO']]
y = data['AQI']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestRegressor()
model.fit(X_train, y_train)
import pickle
pickle.dump(model, open("model.pkl","wb"))
print("AI model trained successfully 🚀")