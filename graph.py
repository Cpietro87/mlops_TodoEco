import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results.csv")

plt.figure(figsize=(10, 6))

for anomaly_value, label in [(1, "Normal"), (-1, "Anomalía")]:
    subset = df[df["anomaly"] == anomaly_value]

    plt.scatter(
        subset["failed_logins"],
        subset["bytes_transferred"],
        alpha=0.7,
        label=label
    )

plt.xlabel("Failed Logins")
plt.ylabel("Bytes Transferred")
plt.title("Eventos de Red Detectados por Isolation Forest")
plt.legend()
plt.grid(True)

plt.savefig("network_anomalies.png")
plt.show()