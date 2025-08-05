import os
import json
import pandas as pd

DATA_DIR = "../data"
cenarios = [d for d in os.listdir(DATA_DIR) if os.path.isdir(os.path.join(DATA_DIR, d))]
registros = []

for nome_cenario in cenarios:
    dir_cenario = os.path.join(DATA_DIR, nome_cenario)
    iperf_path = os.path.join(dir_cenario, "iperf3.json")
    if not os.path.isfile(iperf_path):
        continue
    try:
        with open(iperf_path) as f:
            j = json.load(f)
        # Metadados do cenário
        alg = nome_cenario.split("_")[0]
        flows = int(nome_cenario.split("_f")[1].split("_")[0])
        delay = int(nome_cenario.split("_d")[1].split("ms")[0])
        loss = float(nome_cenario.split("_l")[1].split("%")[0])
        banda = float(nome_cenario.split("_b")[1].replace("mbit", ""))
        # Sumário final
        sum_recv = j["end"]["sum_received"]
        sum_sent = j["end"]["sum_sent"]
        streams = j["end"]["streams"]
        cpu = j["end"].get("cpu_utilization_percent", {})
        sender_tcp = j["end"].get("sender_tcp_congestion", "")
        receiver_tcp = j["end"].get("receiver_tcp_congestion", "")
        timestamp = j["start"]["timestamp"]["time"]
        version = j["start"]["version"]
        system_info = j["start"]["system_info"]
        test_duration = sum_recv.get("seconds", None)
        # Eficiência: throughput real / banda configurada
        eficiencia = (sum_recv["bits_per_second"] / 1e6) / banda if banda else None
        # Fairness: desvio padrão do throughput entre fluxos
        throughputs = [s["sender"].get("bits_per_second", 0) / 1e6 for s in streams]
        fairness = pd.Series(throughputs).std() if len(throughputs) > 1 else 0
        # Diferença sender/receiver
        diff_throughput = (sum_sent["bits_per_second"] - sum_recv["bits_per_second"]) / 1e6
        diff_bytes = sum_sent["bytes"] - sum_recv["bytes"]
        # Estatísticas por stream
        for idx, s in enumerate(streams):
            sender = s.get("sender", {})
            receiver = s.get("receiver", {})
            registros.append({
                "Cenario": nome_cenario,
                "Algoritmo": alg,
                "Fluxos": flows,
                "Delay_ms": delay,
                "Perda_%": loss,
                "Banda_Mbps": banda,
                "Timestamp": timestamp,
                "Versao_iperf": version,
                "Sistema": system_info,
                "Tipo": "stream",
                "Stream_idx": idx,
                "Stream_socket": sender.get("socket", ""),
                "Throughput_Mbps_sender": sender.get("bits_per_second", 0) / 1e6,
                "Throughput_Mbps_receiver": receiver.get("bits_per_second", 0) / 1e6,
                "Bytes_sender": sender.get("bytes", 0),
                "Bytes_receiver": receiver.get("bytes", 0),
                "Retransmissoes": sender.get("retransmits", 0),
                "RTT_max": sender.get("max_rtt", ""),
                "RTT_min": sender.get("min_rtt", ""),
                "RTT_medio": sender.get("mean_rtt", ""),
                "RTT_ultimo": sender.get("rtt", ""),
                "Cwnd_max": sender.get("max_snd_cwnd", ""),
                "Cwnd_ultimo": sender.get("snd_cwnd", ""),
                "TCP_sender": sender_tcp,
                "TCP_receiver": receiver_tcp,
                "CPU_total": cpu.get("host_total", ""),
                "CPU_user": cpu.get("host_user", ""),
                "CPU_system": cpu.get("host_system", ""),
                "Duracao_s": sender.get("seconds", ""),
                "Eficiencia": (sender.get("bits_per_second", 0) / 1e6) / banda if banda else None,
            })
        # Estatísticas por intervalo
        for i, intervalo in enumerate(j.get("intervals", [])):
            for idx, s in enumerate(intervalo["streams"]):
                registros.append({
                    "Cenario": nome_cenario,
                    "Algoritmo": alg,
                    "Fluxos": flows,
                    "Delay_ms": delay,
                    "Perda_%": loss,
                    "Banda_Mbps": banda,
                    "Timestamp": timestamp,
                    "Versao_iperf": version,
                    "Sistema": system_info,
                    "Tipo": "intervalo",
                    "Intervalo": i,
                    "Stream_idx": idx,
                    "Stream_socket": s.get("socket", ""),
                    "Throughput_Mbps": s.get("bits_per_second", 0) / 1e6,
                    "Bytes": s.get("bytes", 0),
                    "Retransmissoes": s.get("retransmits", 0),
                    "RTT_ultimo": s.get("rtt", ""),
                    "Cwnd_ultimo": s.get("snd_cwnd", ""),
                    "TCP_sender": sender_tcp,
                    "TCP_receiver": receiver_tcp,
                    "CPU_total": cpu.get("host_total", ""),
                    "CPU_user": cpu.get("host_user", ""),
                    "CPU_system": cpu.get("host_system", ""),
                    "Duracao_s": s.get("seconds", ""),
                })
        # Sumário geral (linha única)
        registros.append({
            "Cenario": nome_cenario,
            "Algoritmo": alg,
            "Fluxos": flows,
            "Delay_ms": delay,
            "Perda_%": loss,
            "Banda_Mbps": banda,
            "Timestamp": timestamp,
            "Versao_iperf": version,
            "Sistema": system_info,
            "Tipo": "sumario",
            "Throughput_Mbps_sender": sum_sent["bits_per_second"] / 1e6,
            "Throughput_Mbps_receiver": sum_recv["bits_per_second"] / 1e6,
            "Bytes_sender": sum_sent["bytes"],
            "Bytes_receiver": sum_recv["bytes"],
            "Retransmissoes": sum([s["sender"].get("retransmits", 0) for s in streams]),
            "RTT_max": streams[0]["sender"].get("max_rtt", "") if streams else "",
            "RTT_min": streams[0]["sender"].get("min_rtt", "") if streams else "",
            "RTT_medio": streams[0]["sender"].get("mean_rtt", "") if streams else "",
            "TCP_sender": sender_tcp,
            "TCP_receiver": receiver_tcp,
            "CPU_total": cpu.get("host_total", ""),
            "CPU_user": cpu.get("host_user", ""),
            "CPU_system": cpu.get("host_system", ""),
            "Duracao_s": test_duration,
            "Eficiencia": eficiencia,
            "Fairness_std": fairness,
            "Diff_Throughput_Mbps": diff_throughput,
            "Diff_Bytes": diff_bytes,
        })
    except Exception as e:
        print(f"[ERRO] Ignorado: {nome_cenario} – {e}")

df = pd.DataFrame(registros)
df.to_csv("resultados.csv", index=False)
print("[OK] CSV detalhado gerado com sucesso.")
