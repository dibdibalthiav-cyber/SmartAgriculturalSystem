# Smart Agriculture IoT WebSocket System

## Activity: Designing a Real-Time IoT Monitoring System Using WebSocket

---

## Project Structure

```
iot_websocket_system/
├── run_server.py          ← Start WebSocket server
├── requirements.txt
├── README.md
├── iot_security.log       ← Auto-generated security log
├── iot_server/
│   ├── server.py          ← Part A/B: WebSocket server
│   └── model.py           ← Part C: Plant health AI model
└── sensor_simulator/
│   └── simulator.py       ← Simulates IoT field sensors
└── templates/
    └── dashboard.html     ← Real-time browser dashboard
```

---

## Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Start the WebSocket server
```bash
python run_server.py
```

### 3. Run the sensor simulator (new terminal)
```bash
python sensor_simulator/simulator.py
```

### 4. Open the dashboard
Open `templates/dashboard.html` in your browser.

---

## How It Works

| Component | Description |
|---|---|
| `server.py` | WebSocket server that receives sensor data, runs AI health check, broadcasts to dashboards |
| `model.py` | Plant health scoring engine — rates crop health 0-100 based on sensor readings |
| `simulator.py` | Simulates 4 IoT sensors sending soil/temp/humidity/pH readings every 5 seconds |
| `dashboard.html` | Live browser dashboard — connects via WebSocket, updates cards in real time |
| `iot_security.log` | Auto-generated log of all connections and data received |

---

## Sensor Data Format

```json
{
  "sensor_id": "FIELD-A-01",
  "zone": "North Field",
  "crop": "Tomatoes",
  "soil_moisture": 45.2,
  "temperature": 24.5,
  "humidity": 62.1,
  "ph": 6.5
}
```

## Server Response Format

```json
{
  "timestamp": "2026-05-31T10:00:00",
  "sensor_id": "FIELD-A-01",
  "readings": { "..." },
  "plant_health": {
    "status": "Healthy",
    "score": 92,
    "issues": [],
    "recommendations": []
  },
  "alerts": []
}
```

---

## Optimal Sensor Ranges

| Sensor | Optimal Range |
|---|---|
| Soil Moisture | 40 – 70 % |
| Temperature | 18 – 28 °C |
| Humidity | 50 – 80 % |
| Soil pH | 6.0 – 7.0 |

---

## GitHub Setup

```bash
git init
git add .
git commit -m "Initial commit: Smart Agriculture IoT WebSocket System"
git remote add origin https://github.com/YOUR_USERNAME/WebSocket.git
git push -u origin main
```
