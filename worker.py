import json
import time
import pika

def proses_invoice(ch, method, properties, body):
    pesanan = json.loads(body)
    print(f"\n[WORKER] Menerima tugas baru: Membuat & mengirim invoice ke {pesanan.get('email')}...")
    # Simulasi proses berat (misal: generate PDF & kirim email butuh 5 detik)
    time.sleep(5)
    print(f"[WORKER] SELESAI! Invoice untuk produk '{pesanan.get('produk')}' terkirim.")
    # Memberi tahu RabbitMQ bahwa tugas sudah beres sehingga boleh dihapus dari antrean
    ch.basic_ack(delivery_tag=method.delivery_tag)

def jalankan_worker():
    connection = pika.BlockingConnection(pika.ConnectionParameters(host='localhost'))
    channel = connection.channel()
    channel.queue_declare(queue='antrean_invoice', durable=True)
    # Membatasi agar worker hanya mengambil 1 pesan dalam satu waktu (Fair Dispatch)
    channel.basic_qos(prefetch_count=1)
    channel.basic_consume(queue='antrean_invoice', on_message_callback=proses_invoice)
    print("[WORKER] Menunggu pesan masuk di 'antrean_invoice'. Tekan CTRL+C untuk berhenti.")
    channel.start_consuming()

if __name__ == '__main__':
    jalankan_worker()