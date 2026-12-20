import os
import sys
import json
import time
import socket
from datetime import datetime, timezone
from flask import Flask, request, jsonify

app = Flask(__name__)

# Mengambil ID unik container tempat aplikasi berjalan
CONTAINER_ID = socket.gethostname()


def catat_log(level, endpoint, status_code, durasi_ms, pesan):
    log_entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "level": level,
        "container_id": CONTAINER_ID,
        "endpoint": endpoint,
        "status_code": status_code,
        "latency_ms": round(durasi_ms, 2),
        "message": pesan,
    }
    # Mencetak langsung ke stdout sesuai aturan 12-Factor App (Faktor ke-11)
    print(json.dumps(log_entry), file=sys.stdout, flush=True)


@app.route("/")
@app.route("/proses-berat")
def proses_berat():
    mulai = time.time()  # Simulasi beban komputasi CPU selama 0.3 detik
    total = sum(i * i for i in range(1_500_000))
    durasi = (time.time() - mulai) * 1000
    catat_log("INFO", "/proses-berat", 200, durasi, "Komputasi berat selesai")
    return jsonify({
        "hasil": "Komputasi selesai",
        "dilayani_oleh_container": CONTAINER_ID,
        "waktu_proses_ms": round(durasi, 2),
    })

@app.route("/simulasi-error")
def simulasi_error():
    mulai = time.time()
    durasi = (time.time() - mulai) * 1000
    catat_log("ERROR", "/simulasi-error", 500, durasi, "Terjadi kegagalan koneksi internal!")
    return jsonify({"error": "Internal Server Error", "container": CONTAINER_ID}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)