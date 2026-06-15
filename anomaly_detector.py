import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest

# =========================
# 1. SIMULAÇÃO DE LOGS
# =========================

np.random.seed(42)

# comportamento normal (requisições legítimas)
normal_requests = np.random.normal(loc=50, scale=10, size=200)

# comportamento suspeito (ataques / bots)
attack_requests = np.random.normal(loc=120, scale=15, size=20)

# junta tudo
data = np.concatenate([normal_requests, attack_requests])

df = pd.DataFrame(data, columns=["request_rate"])

# =========================
# 2. MODELO DE IA
# =========================

model = IsolationForest(
    contamination=0.1,   # % estimado de ataques
    random_state=42
)

df["prediction"] = model.fit_predict(df[["request_rate"]])

# -1 = anomalia
#  1 = normal

df["status"] = df["prediction"].apply(
    lambda x: "ANOMALIA (ATAQUE)" if x == -1 else "NORMAL"
)

# =========================
# 3. ALERTA DE SEGURANÇA
# =========================

alerts = df[df["prediction"] == -1]

print("\n=== RELATÓRIO DE SEGURANÇA ===\n")
print(f"Total de eventos: {len(df)}")
print(f"Ameaças detectadas: {len(alerts)}\n")

if len(alerts) > 0:
    print("⚠ ALERTA: Possível ataque detectado!")
    print(alerts.head())
else:
    print("Sistema seguro.")

# =========================
# 4. EXPORTAÇÃO (BIG DATA READY)
# =========================

df.to_csv("logs_classificados.csv", index=False)

print("\nArquivo 'logs_classificados.csv' gerado com sucesso.")
