import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

# Cargar datos
data = pd.read_csv('network_events.csv')

# Features para el modelo
X = data[['failed_logins', 'bytes_transferred', 
          'duration_seconds', 'is_internal']].values

# Entrenar Isolation Forest
model = IsolationForest(contamination=0.02, random_state=42)
predictions = model.fit_predict(X)

# Guardar resultados
data['anomaly'] = predictions
data['anomaly_score'] = model.decision_function(X)
data.to_csv('results.csv', index=False)

# Guardar modelo
joblib.dump(model, 'anomaly_detector.pkl')

# Resumen
anomaly_count = (predictions == -1).sum()
print(f"✓ Modelo entrenado")
print(f"  Normales: {(predictions == 1).sum()}")
print(f"  Anomalías: {anomaly_count}")
print(f"✓ Archivos:")
print(f"  - anomaly_detector.pkl")
print(f"  - results.csv")