# Gunakan base image resmi Python
FROM python:3.10-slim

# Tentukan direktori kerja di dalam kontainer
WORKDIR /app

# Salin file requirements dan kode aplikasi
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .

EXPOSE 5000 

# Jalankan aplikasi Flask saat kontainer menyala
CMD ["python", "app.py"]