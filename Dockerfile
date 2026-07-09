# Menggunakan image base python alpine yang sangat ringan
FROM python:3.10-alpine

# Set direktori kerja di dalam container
WORKDIR /app

# Salin requirement berkas ke container
COPY requirements.txt .

# Install dependensi
RUN pip install --no-cache-dir -r requirements.txt

# Salin seluruh isi direktori proyek ke dalam container
COPY . .

# Ekspos port yang digunakan Flask
EXPOSE 5000

# Jalankan aplikasi Python saat container dimulai
CMD ["python", "app.py"]