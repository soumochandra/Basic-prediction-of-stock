import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

def predict_price(close_series, window=5):

    # 🔥 FIX: flatten to avoid 3D error
    data = close_series.values.flatten()

    X = []
    y = []

    # Create dataset (last 'window' days → next day)
    for i in range(window, len(data)):
        X.append(data[i-window:i])
        y.append(data[i])

    X = np.array(X)
    y = np.array(y)

    # Safety check
    if len(X) < 5:
        return float(data[-1]), 0.0

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, shuffle=False
    )

    # Random Forest model
    model = RandomForestRegressor(n_estimators=100)
    model.fit(X_train, y_train)

    # Accuracy
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)

    # Predict next day
    last_days = data[-window:]
    next_price = model.predict([last_days])[0]

    return float(next_price), float(mse)