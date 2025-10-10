# 🎮 Examples & Demos

## Console Examples (Progressive Learning)

### 1. 🔌 Basic Connection (`01_basic_connection.py`)

**What you'll learn:**

- MQTT broker connection
- Connection callbacks and error handling
- Proper client cleanup

**Run it:**

```bash
cd console
python examples/01_basic_connection.py
```

**Expected output:**

- Connection status messages
- Successful broker connection
- Clean disconnection

---

### 2. 📤 Simple Publisher (`02_simple_publisher.py`)

**What you'll learn:**

- Publishing messages to MQTT topics
- JSON payload formatting
- Topic naming conventions

**Run it:**

```bash
cd console
python examples/02_simple_publisher.py
```

**Features:**

- Send text and JSON messages
- Multiple topic examples
- Message confirmation

---

### 3. 📥 Simple Subscriber (`03_simple_subscriber.py`)

**What you'll learn:**

- Subscribing to topics and wildcards
- Message processing and parsing
- Real-time data handling

**Run it:**

```bash
# Terminal 1: Start subscriber
cd console
python examples/03_simple_subscriber.py

# Terminal 2: Send messages
python examples/02_simple_publisher.py
```

**Features:**

- Wildcard topic subscriptions
- Message filtering
- Live data processing

---

### 4. 🏭 IoT Sensor Simulator (`04_iot_sensor_simulator.py`)

**What you'll learn:**

- Advanced IoT sensor simulation
- Realistic data patterns
- Production-ready patterns

**Run it:**

```bash
cd console
python examples/04_iot_sensor_simulator.py
```

**Features:**

- **8 sensor types**: Temperature, Humidity, Pressure, Light, Motion, Air Quality, Sound, Vibration
- **Realistic data patterns** with persistence and drift
- **Failure simulation** with automatic recovery
- **Professional tables** with real-time updates
- **System metrics** and monitoring

**Sensor Details:**

- 🌡️ **Temperature**: 18-25°C with seasonal drift
- 💧 **Humidity**: 40-80% with weather patterns
- 📊 **Pressure**: 980-1020 hPa with atmospheric changes
- 🔆 **Light**: 0-1000 lux with day/night cycles
- 🚶 **Motion**: Binary detection with activity patterns
- 🌬️ **Air Quality**: AQI 0-500 with pollution events
- 🔊 **Sound**: 30-90 dB with environment noise
- 📳 **Vibration**: 0-10 amplitude with machine patterns

## GUI Features Demonstration

### Connection Management

- Visual broker connection with status indicators
- Connection health monitoring
- Automatic reconnection handling

### Real-time Dashboard

- Live sensor data visualization
- Color-coded status indicators
- Interactive sensor cards

### Topic Subscription

- Subscribe to sensor data topics with wildcards
- Dynamic topic filtering
- Message rate monitoring

### Control Panel

- Send control commands to IoT devices
- Custom message publishing
- Command history tracking

### Activity Logging

- Complete audit trail of all MQTT operations
- Color-coded message types
- Filtering and search capabilities

## Running Multiple Applications

### Scenario 1: Complete Monitoring Setup

1. **Start EMQX Broker**:

```bash
docker run -d --name ternion-emqx -p 1883:1883 -p 18083:18083 drsanti/emqx:latest
```

2. **Start Sensor Simulator** (Terminal 1):

```bash
cd console
python main.py
# Choose option 4: IoT Sensor Simulator
```

3. **Launch GUI Monitor** (Terminal 2):

```bash
cd gui
python main.py
# Connect and subscribe to "ternion/sensors/data/+/+"
```

4. **Optional: Control Interface** (Terminal 3):

```bash
cd console
python main.py
# Choose option 2: Simple Publisher for control commands
```

### Scenario 2: Learning Path

**Beginner**: Start with examples 1-3 to understand MQTT basics
**Intermediate**: Run example 4 with GUI monitoring
**Advanced**: Customize sensor parameters and add new sensor types

## Expected Data Flow

### Message Format

```json
{
	"sensor_id": "TEMP_001",
	"sensor_type": "temperature",
	"value": 23.5,
	"unit": "°C",
	"timestamp": "2025-10-10T10:30:00Z",
	"status": "online",
	"location": "Room A",
	"metadata": {
		"drift": 0.1,
		"noise": 0.05
	}
}
```

### Topic Structure

```
ternion/sensors/data/temperature/TEMP_001
ternion/sensors/data/humidity/HUM_001
ternion/sensors/data/pressure/PRES_001
ternion/control/commands
ternion/status/system
```

## Customization Ideas

### Add New Sensors

1. Modify `04_iot_sensor_simulator.py`
2. Add sensor logic in the sensor generation function
3. Update topic structure
4. Test with GUI monitoring

### Modify Data Patterns

- Adjust temperature ranges for different climates
- Add seasonal variations
- Implement custom failure scenarios
- Create location-based sensor groups

### Integration Examples

- Add database logging
- Implement alerting thresholds
- Create REST API endpoints
- Build mobile notifications
