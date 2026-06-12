import pandas as pd
import numpy as np

np.random.seed(42)

# Eventos NORMALES
normal_events = pd.DataFrame({
    'src_ip': np.random.choice(
        ['192.168.10.20', '192.168.10.30', '192.168.10.40'],
        900
    ),
    'failed_logins': np.random.randint(0, 5, 900),
    'bytes_transferred': np.random.randint(100, 10000, 900),
    'duration_seconds': np.random.randint(1, 600, 900),
    'is_internal': [1] * 900
})

# Eventos ANOMALÍA (brute force)
anomaly_events = pd.DataFrame({
    'src_ip': ['203.0.113.45'] * 20,
    'failed_logins': np.random.randint(50, 200, 20),
    'bytes_transferred': np.random.randint(100, 10000, 20),
    'duration_seconds': np.random.randint(1, 600, 20),
    'is_internal': [0] * 20
})

# Mezclar
all_events = pd.concat([normal_events, anomaly_events], 
                       ignore_index=True)
all_events = all_events.sample(frac=1, 
                               random_state=42).reset_index(drop=True)

# Guardar
all_events.to_csv('network_events.csv', index=False)

print(f"✓ Dataset: {len(all_events)} eventos")
print(f"  - {len(normal_events)} normales")
print(f"  - {len(anomaly_events)} anomalías")