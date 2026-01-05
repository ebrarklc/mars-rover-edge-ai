# 🚀 Mars Rover Üzerinde Edge Computing Destekli Kestirimci Bakım Sistemi

**Edge AI · IoT · Gömülü Sistemler · Predictive Maintenance**

Bu proje, **Mars Rover benzeri otonom kara araçları** için geliştirilmiş,  
**uç bilişim (Edge Computing)** mimarisi üzerinde çalışan **kestirimci bakım ve yerel telemetri sistemi** sunar.

Amaç; **yüksek gecikmeli, bağlantısı kesintili ortamlarda** (uzay görevleri, madenler, endüstriyel sahalar)  
robotun **buluttan bağımsız**, **gerçek zamanlı** ve **otonom** karar verebilmesini sağlamaktır.

---

## 🧠 Problemin Tanımı

- Mars–Dünya arası iletişim gecikmesi: **4–24 dakika**
- Arıza sonrası müdahale → **çok geç**
- Bulut bağımlılığı → **bağlantı koparsa sistem kör**
- Etiketli arıza verisi → **yetersiz / dengesiz**

---

## 💡 Çözüm Yaklaşımı

- ✅ **Edge AI (Uçta Yapay Zeka)**
- ✅ **Kestirimci Bakım (Predictive Maintenance)**
- ✅ **Offline-First Mimari**
- ✅ **Gerçek Zamanlı Anomali Tespiti (<20ms)**

Sensör verileri **doğrudan robot üzerinde** işlenir,  
anormallikler **buluta gönderilmeden** tespit edilir ve  
sistem **otonom olarak** güvenli moda geçer.

---

## 🏗️ Sistem Mimarisi
Sensörler
│
▼
Arduino Nano (ADC Köprüsü)
│ USB Serial
▼
Raspberry Pi 4 (Edge Device)
├─ FastAPI (REST + WebSocket)
├─ PostgreSQL (Local DB)
├─ Isolation Forest (Edge AI)
▼
React Dashboard (Web UI)


---

## 🔧 Donanım Bileşenleri

### İşlemciler
- **Raspberry Pi 4 (4GB)** – Edge AI + Sunucu
- **Arduino Nano** – Analog sensör okuma

### Güç & Sürüş
- **BTS7960 (43A)** – Yüksek akım motor sürücü
- **XL4015 DC-DC Buck Converter**
- **3S LiPo Batarya**

### Sensörler
- **INA219** – Akım / Güç ölçümü  
- **MPU6050** – Titreşim & Eğim  
- **DHT11** – Sıcaklık & Nem  
- **Ses Sensörü** – Akustik anomali  
- **MQ Gaz Sensörü** – Batarya güvenliği  

---

## 🧪 Yapay Zeka & Kestirimci Bakım

### Kullanılan Algoritma
- **Isolation Forest (Unsupervised Learning)**

### Neden Isolation Forest?
- Etiketli arıza verisine ihtiyaç duymaz
- Dengesiz veri setleri için idealdir
- Düşük işlemci gücüyle çalışır (Edge uyumlu)

### Kullanılan Özellikler (Features)
- Akım (mA)
- Titreşim (G)
- Sıcaklık (°C)
- Ses (dB)
- Eğim (°)

### Model Performansı

| Metrik | Değer |
|------|------|
| Accuracy | %98.1 |
| Recall | %92.4 |
| False Positive Rate | %3.2 |
| Inference Time | 10–20 ms |

---

## 🖥️ Kullanıcı Arayüzü (Dashboard)

- **React.js** tabanlı web arayüzü
- **WebSocket** ile canlı telemetri
- **Kayan pencere grafikler**
- **Renk kodlu akıllı göstergeler**
- **WASD + Buton kontrol**
- **Acil Stop (Kill Switch)**
- **Online / Offline durum takibi**

---

## 🗄️ Veritabanı

- **PostgreSQL (Local / Offline)**
- Zaman serisi (Time-Series) sensör verileri
- İnternet olmasa bile veri kaybı yok

---

## ⚙️ Kullanılan Teknolojiler

### Backend & Embedded
- Python 3
- FastAPI
- AsyncIO
- PostgreSQL

### Frontend
- React.js
- Recharts
- Socket.io-client

### Yapay Zeka & Veri
- Scikit-learn
- Pandas
- NumPy

---

## 👥 Ekip & Roller

| İsim | Rol |
|----|----|
| **Ebrar Kılıç** | Proje Yöneticisi & Gömülü Sistemler Lideri |
| Mehmet Yener | Gömülü Yazılım & Entegrasyon |
| Onur Meşe | Backend & Sunucu Mimari |
| Elif Su Perişan | Ağ & İletişim |
| Gizem Özbek | Frontend & UI/UX |
| Beyza Demirtaş | Veri Görselleştirme |
| Beyda Tura | Kontrol Sistemleri |
| Fatma Merve Kılıçarslan | Yapay Zeka Model Geliştirici |
| Tuğba Ertengi | Veri Analizi & Raporlama |

---

## ⭐ Öne Çıkan Özellikler

- 🚫 Bulut bağımlılığı yok  
- ⚡ Milisaniyelik karar süresi  
- 🤖 Otonom güvenlik mekanizması  
- 📡 Offline çalışabilme  
- 🧠 Edge AI entegrasyonu  
- 🔐 Endüstriyel güvenlik yaklaşımı  

---

## 📚 Kaynaklar

- Liu et al. (2008) – *Isolation Forest*  
- Shi et al. (2016) – *Edge Computing*  
- Mobley (2002) – *Predictive Maintenance*  
- FastAPI · React · Scikit-learn · PostgreSQL Dokümantasyonları  

---
<img width="600" height="382" alt="Ekran görüntüsü 2026-01-05 204415" src="https://github.com/user-attachments/assets/1d0c2471-9a6c-4dff-900b-83022e254d53" />


