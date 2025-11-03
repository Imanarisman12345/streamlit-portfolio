import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
import joblib

# Membaca dataset
df = pd.read_csv('data/XAU_15m_data.csv', delimiter=',')

# Menyiapkan fitur (X) dan target (y)
X = df[['Open', 'High', 'Low', 'Volume']]  # Fitur untuk prediksi
y = df['Close']  # Target yang ingin diprediksi (harga penutupan)

# Membagi data menjadi data latih dan data uji
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Membuat model RandomForestRegressor
model = RandomForestRegressor(n_estimators=100, random_state=42)

# Melatih model
model.fit(X_train, y_train)

# Menyimpan model ke file .pkl
joblib.dump(model, 'models/model.pkl')

print("Model berhasil disimpan sebagai model.pkl")
