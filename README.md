# TERNION MQTT Demo

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![MQTT](https://img.shields.io/badge/MQTT-3.1.1-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)

🚀 **A beginner-friendly MQTT client project for learning IoT concepts and digital twin development.**

This project provides simple, well-documented examples to help you understand MQTT communication patterns, IoT sensor simulation, and digital twin concepts through two applications:

- **Console Application**: Command-line MQTT client with interactive examples
- **GUI Application**: Modern graphical interface for real-time MQTT monitoring

## 📋 Table of Contents

- [🎯 What You'll Learn](#-what-youll-learn)
- [🏗️ Project Structure](#️-project-structure)
- [🔧 Prerequisites](#-prerequisites)
- [⚡ Quick Start](#-quick-start)
- [📱 Applications](#-applications)
- [🎮 Examples & Demos](#-examples--demos)
- [⚙️ Configuration](#️-configuration)
- [🔧 Troubleshooting](#-troubleshooting)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)

## 🎯 What You'll Learn

After exploring this project, you'll understand:

- ✅ **MQTT Protocol Fundamentals** - Connection, publish/subscribe patterns
- ✅ **IoT Sensor Simulation** - Realistic sensor data generation and transmission
- ✅ **Real-time Data Visualization** - Live monitoring of sensor data streams
- ✅ **Digital Twin Concepts** - Virtual representation of physical IoT devices
- ✅ **MQTT Topic Management** - Hierarchical topic structures and wildcards
- ✅ **Error Handling & Resilience** - Connection management and recovery
- ✅ **Professional GUI Development** - Modern desktop application design
- ✅ **Configuration Management** - Environment-based settings and deployment

## 🏗️ Project Structure

```
ternion-emqx-demo/
├── console/                    # Command-line MQTT client
│   ├── main.py                # Interactive menu application
│   ├── requirements.txt       # Console dependencies
│   ├── .env.example          # Environment configuration template
│   ├── config/               # Configuration management
│   ├── examples/             # Learning examples (1-4)
│   └── utils/                # Utility functions
├── gui/                       # Graphical MQTT client
│   ├── main.py               # GUI application entry point
│   ├── requirements.txt      # GUI dependencies
│   ├── flet_env/            # Virtual environment
│   ├── config/              # Configuration management
│   ├── services/            # MQTT service layer
│   ├── components/          # UI components
│   └── utils/               # Utility functions
└── README.md                 # This documentation
```

## 🏗️ GUI Application Architecture

```mermaid
graph TB
    subgraph "MQTT Broker"
        B[EMQX Broker<br/>localhost:1883]
        D[Web Dashboard<br/>localhost:18083]
    end

    subgraph "GUI Application (main.py)"
        subgraph "User Interface Layer"
            UI1[Connection Panel]
            UI2[Sensor Dashboard]
            UI3[Activity Log]
            UI4[Control Panel]
        end

        subgraph "Services Layer"
            S1[MQTT Service<br/>mqtt_service.py]
            S2[Configuration<br/>settings.py]
        end

        subgraph "Components"
            C1[Sensor Cards]
            C2[Status Indicators]
            C3[Real-time Charts]
            C4[Message Logger]
        end

        subgraph "Data Management"
            M1[Live Data Store]
            M2[Connection State]
            M3[Message Queue]
        end
    end

    subgraph "MQTT Topics"
        T1[📊 ternion/sensors/data/+/+<br/>Sensor Data]
        T2[⚙️ ternion/control<br/>Commands]
        T3[📋 ternion/status<br/>System Status]
    end

    subgraph "External Sensor Sources"
        E1[🌡️ Temperature Sensors]
        E2[💧 Humidity Sensors]
        E3[🔆 Light Sensors]
        E4[🚶 Motion Sensors]
    end

    %% Data Flow
    E1 --> T1
    E2 --> T1
    E3 --> T1
    E4 --> T1

    T1 --> B
    T2 --> B
    T3 --> B

    B <--> S1
    S1 --> M1
    S1 --> M2
    S1 --> M3

    S2 --> S1

    M1 --> C1
    M1 --> C3
    M2 --> C2
    M3 --> C4

    C1 --> UI2
    C2 --> UI1
    C3 --> UI2
    C4 --> UI3

    UI4 --> S1
    UI1 --> S1

    S1 --> T2

    %% Styling
    classDef broker fill:#e3f2fd,stroke:#1976d2
    classDef ui fill:#e8f5e8,stroke:#388e3c
    classDef service fill:#fff3e0,stroke:#f57c00
    classDef component fill:#f3e5f5,stroke:#7b1fa2
    classDef data fill:#fce4ec,stroke:#c2185b
    classDef topic fill:#e0f2f1,stroke:#00796b
    classDef external fill:#fff8e1,stroke:#fbc02d

    class B,D broker
    class UI1,UI2,UI3,UI4 ui
    class S1,S2 service
    class C1,C2,C3,C4 component
    class M1,M2,M3 data
    class T1,T2,T3 topic
    class E1,E2,E3,E4 external
```

### GUI Data Flow

1. **MQTT Service**: Handles broker connection and message processing
2. **Real-time Updates**: Live sensor data flows to dashboard components
3. **Interactive Controls**: User actions trigger MQTT commands
4. **State Management**: Connection status and data persistence
5. **Component Architecture**: Modular UI components for scalability## 🔧 Prerequisites

### Required Software

1. **Python 3.8 or higher**

   ```bash
   python --version
   ```

2. **Git** (for cloning)
   ```bash
   git --version
   ```

### MQTT Broker

You need access to an MQTT broker. Choose one:

#### Option A: Local EMQX Broker (Recommended)

```bash
docker run -d \
  --name ternion-emqx \
  -p 1883:1883 \
  -p 8083:8083 \
  -p 8084:8084 \
  -p 8883:8883 \
  -p 18083:18083 \
  drsanti/emqx:latest
```

**Access EMQX Dashboard:**

- Open browser: `http://localhost:18083`
- Default login: admin/public

#### Option B: Public Test Broker

- Broker: `test.mosquitto.org`
- Port: `1883`
- **Note**: Public brokers are for testing only

## ⚡ Quick Start

### Step 1: Clone and Setup

```bash
git clone https://github.com/drsanti/ternion-emqx-demo.git
cd ternion-emqx-demo
```

### Step 2: Choose Your Application

#### 🖥️ Console Application (Beginner-Friendly)

```bash
cd console
pip install -r requirements.txt
python main.py
```

#### 🖼️ GUI Application (Advanced)

```bash
cd gui
# Activate virtual environment
.\flet_env\Scripts\activate    # Windows
source ./flet_env/bin/activate # Linux/macOS

pip install -r requirements.txt
python main.py
```

## 📱 Applications

### 🖥️ Console Application

**Perfect for learning MQTT basics and running sensor simulations.**

**Features:**

- 📚 Interactive learning examples (4 progressive lessons)
- 🤖 Advanced IoT sensor simulator with 8 different sensor types
- 📊 Beautiful terminal tables using PrettyTable
- 🔄 Real-time sensor data generation and publishing
- ⚡ Quick setup and easy to understand

**Usage:**

```bash
cd console
python main.py
```

### 🖼️ GUI Application

**Professional desktop interface for real-time MQTT monitoring.**

**Features:**

- 🎨 Modern Material Design 3 interface
- 📱 Responsive layout for different screen sizes
- 📊 Real-time sensor data visualization with live updates
- 📈 System metrics and statistics dashboard
- 🔔 Connection status monitoring with visual indicators
- 📝 Comprehensive activity logging with color-coded messages
- ⚙️ Advanced configuration management

**Usage:**

```bash
cd gui
python main.py
```

## 🎮 Examples & Demos

### Console Examples (Progressive Learning)

1. **🔌 Basic Connection** (`01_basic_connection.py`)

   - Learn MQTT broker connection
   - Handle connection callbacks
   - Basic error handling

2. **📤 Simple Publisher** (`02_simple_publisher.py`)

   - Publish messages to topics
   - JSON payload formatting
   - Topic naming conventions

3. **📥 Simple Subscriber** (`03_simple_subscriber.py`)

   - Subscribe to topics and wildcards
   - Message processing
   - Real-time data handling

4. **🏭 IoT Sensor Simulator** (`04_iot_sensor_simulator.py`)
   - **8 sensor types**: Temperature, Humidity, Pressure, Light, Motion
   - **Realistic data patterns** with persistence and drift
   - **Failure simulation** with automatic recovery
   - **Professional tables** with real-time updates

### GUI Features Demonstration

- **Connection Management**: Visual broker connection with status indicators
- **Topic Subscription**: Subscribe to sensor data topics with wildcards
- **Live Data Display**: Real-time sensor cards with status icons
- **Message Publishing**: Send control commands to IoT devices
- **Activity Logging**: Complete audit trail of all MQTT operations

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in either application directory:

```env
# MQTT Broker Settings
MQTT_BROKER=localhost
MQTT_PORT=1883
MQTT_USERNAME=
MQTT_PASSWORD=

# Client Settings
CLIENT_ID=ternion_client
KEEP_ALIVE=60

# Topic Configuration
BASE_TOPIC=ternion/sensors
SENSOR_TOPIC=ternion/sensors/data
CONTROL_TOPIC=ternion/control
STATUS_TOPIC=ternion/status

# Sensor Simulation
SIMULATION_INTERVAL=5.0
TEMPERATURE_MIN=18.0
TEMPERATURE_MAX=25.0
HUMIDITY_MIN=40.0
HUMIDITY_MAX=80.0

# GUI Specific
WINDOW_WIDTH=1600
WINDOW_HEIGHT=1000
THEME_MODE=light
```

### MQTT Topic Structure

```
ternion/
├── sensors/
│   └── data/
│       ├── temperature/
│       │   ├── TEMP_001
│       │   └── TEMP_002
│       ├── humidity/
│       │   ├── HUM_001
│       │   └── HUM_002
│       ├── pressure/PRES_001
│       ├── light/LIGHT_001
│       └── motion/
│           ├── MOTION_001
│           └── MOTION_002
├── control/           # Command topics
└── status/           # System status topics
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

### Performance Tips

- **For high-frequency data**: Adjust `SIMULATION_INTERVAL` to balance performance
- **For many sensors**: Consider using separate topic subscriptions
- **For GUI responsiveness**: Monitor system resources with many concurrent sensors

## 🚀 Advanced Usage

### Running Multiple Clients

1. **Start the sensor simulator** (console):

```bash
cd console
python main.py
# Choose option 4: IoT Sensor Simulator
```

2. **Monitor with GUI** (separate terminal):

```bash
cd gui
python main.py
# Connect and subscribe to "ternion/sensors/data/+/+"
```

3. **Control via console** (third terminal):

```bash
cd console
python main.py
# Choose option 2: Simple Publisher
# Send control commands
```

### Docker Deployment

For production deployment, you can containerize the applications:

```dockerfile
# Dockerfile example for console app
FROM python:3.9-slim
WORKDIR /app
COPY console/ .
RUN pip install -r requirements.txt
CMD ["python", "main.py"]
```

## 🤝 Contributing

We welcome contributions! Please follow these guidelines:

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature/amazing-feature`
3. **Commit changes**: `git commit -m 'Add amazing feature'`
4. **Push to branch**: `git push origin feature/amazing-feature`
5. **Open a Pull Request**

### Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/ternion-emqx-demo.git
cd ternion-emqx-demo

# Create development environment
python -m venv dev_env
source dev_env/bin/activate  # Linux/macOS
# or
dev_env\Scripts\activate  # Windows

# Install development dependencies
pip install -r console/requirements.txt
pip install -r gui/requirements.txt
```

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

## 📚 Learning Resources

- **MQTT Protocol**: [MQTT.org](https://mqtt.org/)
- **EMQX Documentation**: [EMQX Docs](https://www.emqx.io/docs/)
- **Flet Framework**: [Flet.dev](https://flet.dev/)
- **IoT Best Practices**: [IoT Security Foundation](https://www.iotsecurityfoundation.org/)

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

## � License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## � Acknowledgments

- **EMQX Team** for the excellent MQTT broker
- **Flet Team** for the amazing Python GUI framework
- **Eclipse Paho** for the robust MQTT client library
- **PrettyTable** for beautiful console output formatting

---

**Built with ❤️ by the TERNION AI Team**

For questions or support, please open an issue on GitHub or contact us at [support@ternion.ai](mailto:support@ternion.ai)

---

**Happy Learning! 🎉**

_This project is designed to be your stepping stone into the exciting world of IoT and digital twins. Take your time with each example, experiment with the code, and don't hesitate to break things – that's how we learn best!_
