# TERNION AI Digital Twins - MQTT Client for Beginners

🚀 **A beginner-friendly MQTT client project for learning IoT concepts and digital twin development.**

This project provides simple, well-documented examples to help you understand MQTT communication patterns, IoT sensor simulation, and digital twin concepts.

![Python](https://img.shields.io/badge/python-3.7+-blue.svg)
![MQTT](https://img.shields.io/badge/MQTT-3.1.1-green.svg)
![Beginner Friendly](https://img.shields.io/badge/level-beginner-brightgreen.svg)

## 📋 Table of Contents

- [🎯 What You'll Learn](#-what-youll-learn)
- [📁 Project Structure](#-project-structure)
- [🛠️ Prerequisites](#️-prerequisites)
- [⚡ Quick Start](#-quick-start)
- [📚 Examples](#-examples)
- [⚙️ Configuration](#️-configuration)
- [🔧 Troubleshooting](#-troubleshooting)
- [📖 Next Steps](#-next-steps)

## 🎯 What You'll Learn

After completing these examples, you'll understand:

- ✅ How to connect to an MQTT broker
- ✅ Publishing and subscribing to MQTT topics
- ✅ Handling JSON data in IoT applications
- ✅ Simulating IoT sensors for digital twins
- ✅ Managing configuration with environment variables
- ✅ Error handling and connection management
- ✅ Real-world IoT communication patterns

## 📁 Project Structure

```
ternion-emqx-client/
├── 📂 venv/                    # Python virtual environment
├── 📂 config/                  # Configuration files
│   ├── __init__.py
│   └── settings.py             # Settings management
├── 📂 examples/                # Learning examples
│   ├── 01_basic_connection.py  # Basic MQTT connection
│   ├── 02_simple_publisher.py  # Publishing messages
│   ├── 03_simple_subscriber.py # Receiving messages
│   └── 04_iot_sensor_simulator.py # Advanced IoT simulation
├── 📄 .env.example            # Environment template
├── 📄 requirements.txt        # Python dependencies
├── 📄 main.py                 # Main menu application
└── 📄 README.md              # This file
```

## 🛠️ Prerequisites

### Required Software

1. **Python 3.7 or higher**

   ```bash
   python --version
   ```

2. **pip (Python package manager)**
   ```bash
   pip --version
   ```

### MQTT Broker

You need access to an MQTT broker. Choose one:

#### Option 1: Local EMQX Broker (Recommended for beginners)

**Using Docker (Recommended):**

```bash
docker run -d \
  --name ternion.emqx \
  -p 1883:1883 \
  -p 8083:8083 \
  -p 8084:8084 \
  -p 8883:8883 \
  -p 18083:18083 \
  drsanti/emqx:latest
```

**Alternative - Manual Installation:**

- Install EMQX locally: [EMQX Installation Guide](https://www.emqx.io/docs/en/v5.0/deploy/install.html)
- Default connection: `localhost:1883`

**Access EMQX Dashboard:**

- Open browser: `http://localhost:18083`
- Default login: admin/public

#### Option 2: Public Test Broker

- Broker: `test.mosquitto.org`
- Port: `1883`
- **Note**: Public brokers are for testing only, not production use

#### Option 3: Cloud MQTT Service

- EMQX Cloud: [https://www.emqx.com/en/cloud](https://www.emqx.com/en/cloud)
- AWS IoT Core, Azure IoT Hub, or Google Cloud IoT

## ⚡ Quick Start

### Step 1: Clone and Setup

```bash
# Navigate to the project directory
cd ternion-emqx-client
```

### Step 2: Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# For Mac/Linux:
# source venv/bin/activate
```

You should see `(venv)` in your command prompt, indicating the virtual environment is active.

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment

```bash
# Copy the example environment file
copy .env.example .env

# Edit .env file with your MQTT broker settings
notepad .env
```

**Example .env configuration:**

```env
# For local EMQX broker
MQTT_BROKER=localhost
MQTT_PORT=1883
MQTT_USERNAME=
MQTT_PASSWORD=

# For public test broker
# MQTT_BROKER=test.mosquitto.org
# MQTT_PORT=1883
```

### Step 5: Run Your First Example

```bash
# Run the main menu application
python main.py
```

Or run examples directly:

```bash
# Test basic connection
python examples/01_basic_connection.py
```

## 📚 Examples

### 1️⃣ Basic Connection (`01_basic_connection.py`)

**What it does:**

- Connects to the MQTT broker
- Shows connection status
- Demonstrates proper cleanup

**Perfect for:**

- First-time MQTT users
- Testing broker connectivity
- Understanding connection callbacks

**Run it:**

```bash
python examples/01_basic_connection.py
```

### 2️⃣ Simple Publisher (`02_simple_publisher.py`)

**What it does:**

- Publishes text and JSON messages
- Shows different data formats
- Demonstrates topic organization

**Perfect for:**

- Learning message publishing
- Understanding JSON data
- Topic naming patterns

**Run it:**

```bash
python examples/02_simple_publisher.py
```

### 3️⃣ Simple Subscriber (`03_simple_subscriber.py`)

**What it does:**

- Subscribes to multiple topics
- Receives and parses messages
- Shows wildcard subscriptions

**Perfect for:**

- Learning message receiving
- Understanding topic filters
- Data processing patterns

**Run it:**

```bash
# Start subscriber first
python examples/03_simple_subscriber.py

# In another terminal, run publisher
python examples/02_simple_publisher.py
```

### 4️⃣ IoT Sensor Simulator (`04_iot_sensor_simulator.py`)

**What it does:**

- Simulates multiple IoT sensors
- Generates realistic sensor data
- Handles sensor failures and recovery
- Demonstrates production patterns

**Perfect for:**

- Understanding IoT applications
- Digital twin concepts
- Real-world data patterns

**Run it:**

```bash
python examples/04_iot_sensor_simulator.py
```

## ⚙️ Configuration

### Environment Variables

Create a `.env` file (copy from `.env.example`) and customize:

```env
# MQTT Broker Settings
MQTT_BROKER=localhost          # Broker hostname/IP
MQTT_PORT=1883                # Broker port
MQTT_USERNAME=                # Username (if required)
MQTT_PASSWORD=                # Password (if required)

# Client Settings
CLIENT_ID=ternion_client      # Unique client identifier
KEEP_ALIVE=60                 # Connection keep-alive (seconds)

# Topic Settings
BASE_TOPIC=ternion/sensors    # Base topic for messages
SENSOR_TOPIC=ternion/sensors/data  # Sensor data topic
CONTROL_TOPIC=ternion/control # Control messages topic
STATUS_TOPIC=ternion/status   # Status messages topic

# Sensor Simulation Settings
SIMULATION_INTERVAL=5         # Data generation interval (seconds)
TEMPERATURE_MIN=18.0          # Minimum temperature (°C)
TEMPERATURE_MAX=25.0          # Maximum temperature (°C)
HUMIDITY_MIN=40.0            # Minimum humidity (%)
HUMIDITY_MAX=80.0            # Maximum humidity (%)
```

### Configuration in Code

The `config/settings.py` file automatically loads these variables:

```python
from config import config

# Use configuration values
print(f"Broker: {config.MQTT_BROKER}:{config.MQTT_PORT}")
print(f"Client ID: {config.CLIENT_ID}")
```

## 🔧 Troubleshooting

### Common Issues

#### 1. "Connection refused" error

**Problem:** Cannot connect to MQTT broker
**Solutions:**

- Check if MQTT broker is running
- Verify `MQTT_BROKER` and `MQTT_PORT` in `.env`
- Test with public broker: `test.mosquitto.org:1883`
- Check firewall settings

#### 2. "Module not found" error

**Problem:** Python can't find required modules
**Solutions:**

- Ensure virtual environment is activated: `venv\Scripts\activate`
- Install dependencies: `pip install -r requirements.txt`
- Check Python path

#### 3. "Permission denied" error

**Problem:** Cannot create virtual environment or install packages
**Solutions:**

- Run command prompt as administrator (Windows)
- Check folder permissions
- Use `python -m pip` instead of `pip`

#### 4. Messages not received

**Problem:** Publisher sends but subscriber doesn't receive
**Solutions:**

- Ensure both use same broker settings
- Check topic names match exactly
- Verify subscriber is running when publisher sends
- Check QoS settings

### Debug Mode

Enable detailed logging by modifying examples:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Test Connectivity

Quick broker test:

```bash
# Install mosquitto clients (optional)
# Windows: Download from https://mosquitto.org/download/
# Mac: brew install mosquitto
# Linux: sudo apt-get install mosquitto-clients

# Test publish
mosquitto_pub -h localhost -t test/topic -m "Hello MQTT"

# Test subscribe
mosquitto_sub -h localhost -t test/topic
```

## 📖 Next Steps

### Beginner Path

1. ✅ Complete all 4 examples
2. ✅ Modify sensor parameters in the simulator
3. ✅ Create your own sensor types
4. ✅ Experiment with different topics

### Intermediate Path

1. 🔄 Add data persistence (SQLite database)
2. 🔄 Create a web dashboard for sensor data
3. 🔄 Implement sensor alerting system
4. 🔄 Add MQTT security (TLS/SSL)

### Advanced Path

1. 🚀 Build a complete digital twin system
2. 🚀 Integrate with cloud services (AWS IoT, Azure IoT)
3. 🚀 Add machine learning for predictive analytics
4. 🚀 Create mobile app integration

### Recommended Resources

- **MQTT Specification:** [https://mqtt.org/](https://mqtt.org/)
- **Paho MQTT Documentation:** [https://www.eclipse.org/paho/index.php?page=clients/python/index.php](https://www.eclipse.org/paho/index.php?page=clients/python/index.php)
- **EMQX Documentation:** [https://www.emqx.io/docs/](https://www.emqx.io/docs/)
- **IoT Concepts:** [https://www.ibm.com/cloud/learn/iot-explained](https://www.ibm.com/cloud/learn/iot-explained)

## 🤝 Contributing

Found an issue or want to improve the examples?

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 License

This project is part of the TERNION AI Digital Twins initiative and is provided for educational purposes.

---

**Happy Learning! 🎉**

_This project is designed to be your stepping stone into the exciting world of IoT and digital twins. Take your time with each example, experiment with the code, and don't hesitate to break things – that's how we learn best!_
