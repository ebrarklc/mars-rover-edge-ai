import socket
import psycopg2
import json
import requests

host = "0.0.0.0"
port = 12345

API_URL = "http://127.0.0.1:8080/api/sensor-data"

conn = psycopg2.connect(
    host="localhost",
    database="rover_db",
    user="postgres",
    password="1234"
)
cursor = conn.cursor()

try:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    print("socket oluşturuldu")

    s.bind((host, port))
    print("socket {} nolu porta bağlandı".format(port))

    s.listen(5)
    print("socket dinleniyor")

except socket.error as msg:
    print("Hata:", msg)

while True:
    c, addr = s.accept()
    print('Gelen bağlantı:', addr)

    mesaj = 'Bağlantı sağlandı'
    c.send(mesaj.encode('utf-8'))

    try:
        yanit = c.recv(2048)
        data = yanit.decode("utf-8")
        print("Gelen JSON:", data)

        json_data = json.loads(data)

        timestamp = json_data["timestamp"]
        voltage = json_data["voltage"]
        curent = json_data["current"]
        sound = json_data["sound"]
        gas = json_data["gas"]
        tempp = json_data["temp"]
        hum = json_data["hum"]
        heading = json_data["heading"]

        cursor.execute("""
            INSERT INTO sensor_data (timestamp, voltage, curent, sound, gas, tempp, hum, heading)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            timestamp,
            voltage,
            curent,
            sound,
            gas,
            tempp,
            hum,
            heading
        ))

        conn.commit()
        print("PostgreSQL'e kaydedildi")


        response = requests.post(API_URL, data)

        print("API'ye gönderildi | Status:", response.status_code)

    except Exception as e:
        conn.rollback()
        print("PostgreSQL / API Hatası:", e)

    c.close()
