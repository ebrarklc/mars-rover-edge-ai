import json
import random
import socket
import time
from datetime import datetime

while True:
    s = socket.socket()
    host = "192.168.1.187"
    port = 12345

    try:
        s.connect((host, port))
        yanit = s.recv(1024)
        print("Server:", yanit.decode("utf-8"))

        data = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "sensors": {
                "sensor1": round(random.uniform(20, 30), 2),
                "sensor2": round(random.uniform(1000, 1020), 2),
                "sensor3": round(random.uniform(40, 60), 2),
                "sensor4": round(random.uniform(3, 5), 2),
                "sensor5": round(random.uniform(70, 90), 2)
            }
        }

        json_data = json.dumps(data)
        s.send(json_data.encode("utf-8"))

        time.sleep(5)

        s.close()
    except socket.error as msg:
        print("[Server aktif değil.] Mesaj:", msg)

    time.sleep(1)
