import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

sns.set(style="whitegrid")
df = pd.read_csv("resultados.csv")

os.makedirs("graficos", exist_ok=True)

# Gráfico 1: Throughput por algoritmo
plt.figure(figsize=(10,6))
sns.boxplot(data=df, x="Algoritmo", y="Throughput_Mbps")
plt.title("Throughput por Algoritmo de Controle de Congestionamento")
plt.savefig("graficos/throughput_algoritmo.png")

# Gráfico 2: Impacto do Delay
plt.figure(figsize=(10,6))
sns.lineplot(data=df, x="Delay_ms", y="Throughput_Mbps", hue="Algoritmo", marker="o")
plt.title("Impacto do Atraso Artificial no Throughput")
plt.savefig("graficos/impacto_delay.png")

# Gráfico 3: Throughput vs Banda para cada Algoritmo
plt.figure(figsize=(10,6))
sns.lineplot(data=df, x="Banda_Mbps", y="Throughput_Mbps", hue="Algoritmo", marker="o")
plt.title("Throughput vs Banda por Algoritmo")
plt.savefig("graficos/throughput_vs_banda.png")

# Gráfico 4: Retransmissões por Algoritmo
plt.figure(figsize=(10,6))
sns.boxplot(data=df, x="Algoritmo", y="Retransmissoes")
plt.title("Retransmissões por Algoritmo")
plt.savefig("graficos/retransmissoes_algoritmo.png")

# Gráfico 5: RTT médio por Algoritmo e Delay
plt.figure(figsize=(10,6))
sns.barplot(data=df, x="Delay_ms", y="RTT_medio", hue="Algoritmo")
plt.title("RTT Médio por Algoritmo e Delay")
plt.savefig("graficos/rtt_medio_algoritmo_delay.png")

# Gráfico 6: Throughput por Fluxos (streams)
plt.figure(figsize=(10,6))
sns.boxplot(data=df, x="Fluxos", y="Throughput_Mbps", hue="Algoritmo")
plt.title("Throughput por Número de Fluxos e Algoritmo")
plt.savefig("graficos/throughput_fluxos_algoritmo.png")

# Gráfico 7: Relação Perda (%) x Throughput por Algoritmo
plt.figure(figsize=(10,6))
sns.lineplot(data=df, x="Perda_%", y="Throughput_Mbps", hue="Algoritmo", marker="o")
plt.title("Impacto da Perda de Pacotes no Throughput por Algoritmo")
plt.savefig("graficos/throughput_perda_algoritmo.png")

# Gráfico 8: CPU total utilizada por Algoritmo
plt.figure(figsize=(10,6))
sns.boxplot(data=df, x="Algoritmo", y="CPU_total")
plt.title("Uso de CPU Total por Algoritmo")
plt.savefig("graficos/cpu_total_algoritmo.png")

# Gráfico 9: Cwnd máximo por Algoritmo
plt.figure(figsize=(10,6))
sns.boxplot(data=df, x="Algoritmo", y="Cwnd_max")
plt.title("Janela de Congestionamento Máxima por Algoritmo")
plt.savefig("graficos/cwnd_max_algoritmo.png")

# Gráfico 10: Throughput ao longo do tempo (intervalos) para um cenário específico
cenario_exemplo = df["Cenario"].unique()[0]
df_cenario = df[(df["Cenario"] == cenario_exemplo) & (df["Tipo"] == "intervalo")]
plt.figure(figsize=(10,6))
sns.lineplot(data=df_cenario, x="Intervalo", y="Throughput_Mbps", hue="Stream_socket", marker="o")
plt.title(f"Throughput ao longo do tempo - {cenario_exemplo}")
plt.savefig(f"graficos/throughput_tempo_{cenario_exemplo}.png")

# Gráfico 11: Eficiência por Algoritmo
plt.figure(figsize=(10,6))
sns.boxplot(data=df[df["Tipo"]=="sumario"], x="Algoritmo", y="Eficiencia")
plt.title("Eficiência (Throughput/Banda) por Algoritmo")
plt.savefig("graficos/eficiencia_algoritmo.png")

# Gráfico 12: Fairness (desvio padrão do throughput entre fluxos) por Algoritmo
plt.figure(figsize=(10,6))
sns.boxplot(data=df[df["Tipo"]=="sumario"], x="Algoritmo", y="Fairness_std")
plt.title("Fairness (STD do Throughput entre Fluxos) por Algoritmo")
plt.savefig("graficos/fairness_algoritmo.png")

# Gráfico 13: Diferença de Throughput Sender-Receiver por Algoritmo
plt.figure(figsize=(10,6))
sns.boxplot(data=df[df["Tipo"]=="sumario"], x="Algoritmo", y="Diff_Throughput_Mbps")
plt.title("Diferença de Throughput Sender-Receiver por Algoritmo")
plt.savefig("graficos/diff_throughput_algoritmo.png")

# Gráfico 14: Diferença de Bytes Sender-Receiver por Algoritmo
plt.figure(figsize=(10,6))
sns.boxplot(data=df[df["Tipo"]=="sumario"], x="Algoritmo", y="Diff_Bytes")
plt.title("Diferença de Bytes Sender-Receiver por Algoritmo")
plt.savefig("graficos/diff_bytes_algoritmo.png")

# Gráfico 15: Relação RTT médio x Throughput por Algoritmo
plt.figure(figsize=(10,6))
sns.scatterplot(data=df[df["Tipo"]=="sumario"], x="RTT_medio", y="Throughput_Mbps_receiver", hue="Algoritmo")
plt.title("Relação RTT Médio x Throughput por Algoritmo")
plt.savefig("graficos/rtt_vs_throughput_algoritmo.png")

# Gráfico 16: Retransmissões x Throughput por Algoritmo
plt.figure(figsize=(10,6))
sns.scatterplot(data=df[df["Tipo"]=="sumario"], x="Retransmissoes", y="Throughput_Mbps_receiver", hue="Algoritmo")
plt.title("Retransmissões x Throughput por Algoritmo")
plt.savefig("graficos/retransmissoes_vs_throughput_algoritmo.png")

# Gráfico 17: Histograma de Throughput por Algoritmo
plt.figure(figsize=(10,6))
sns.histplot(data=df[df["Tipo"]=="sumario"], x="Throughput_Mbps_receiver", hue="Algoritmo", kde=True, element="step")
plt.title("Distribuição do Throughput por Algoritmo")
plt.savefig("graficos/hist_throughput_algoritmo.png")

# Gráfico 18: Histograma de RTT médio por Algoritmo
plt.figure(figsize=(10,6))
sns.histplot(data=df[df["Tipo"]=="sumario"], x="RTT_medio", hue="Algoritmo", kde=True, element="step")
plt.title("Distribuição do RTT Médio por Algoritmo")
plt.savefig("graficos/hist_rtt_algoritmo.png")
