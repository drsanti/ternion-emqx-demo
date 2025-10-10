# TERNION MQTT Demo# TERNION AI Digital Twins - MQTT Client for Beginners

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)🚀 **A beginner-friendly MQTT client project for learning IoT concepts and digital twin development.**

![MQTT](https://img.shields.io/badge/MQTT-3.1.1-green.svg)

![License](https://img.shields.io/badge/license-MIT-blue.svg)This project provides simple, well-documented examples to help you understand MQTT communication patterns, IoT sensor simulation, and digital twin concepts.

![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)

![Python](https://img.shields.io/badge/python-3.7+-blue.svg)

🚀 **A comprehensive MQTT demonstration project featuring both console and GUI applications for IoT sensor simulation and monitoring.**![MQTT](https://img.shields.io/badge/MQTT-3.1.1-green.svg)

![Beginner Friendly](https://img.shields.io/badge/level-beginner-brightgreen.svg)

This project showcases real-world MQTT communication patterns, IoT sensor simulation, and digital twin concepts through two complementary applications:

- **Console Application**: Command-line MQTT client with interactive examples## 📋 Table of Contents

- **GUI Application**: Modern graphical interface for real-time MQTT monitoring

- [🎯 What You'll Learn](#-what-youll-learn)

## 📋 Table of Contents- [📁 Project Structure](#-project-structure)

- [🛠️ Prerequisites](#️-prerequisites)

- [🎯 What You'll Learn](#-what-youll-learn)- [⚡ Quick Start](#-quick-start)

- [🏗️ Project Architecture](#️-project-architecture)- [📚 Examples](#-examples)

- [🔧 Prerequisites](#-prerequisites)- [⚙️ Configuration](#️-configuration)

- [⚡ Quick Start](#-quick-start)- [🔧 Troubleshooting](#-troubleshooting)

- [📱 Applications](#-applications)- [📖 Next Steps](#-next-steps)

- [🎮 Examples & Demos](#-examples--demos)

- [⚙️ Configuration](#️-configuration)## 🎯 What You'll Learn

- [🔧 Troubleshooting](#-troubleshooting)

- [🤝 Contributing](#-contributing)After completing these examples, you'll understand:

- [📄 License](#-license)

- ✅ How to connect to an MQTT broker

## 🎯 What You'll Learn- ✅ Publishing and subscribing to MQTT topics

- ✅ Handling JSON data in IoT applications

After exploring this project, you'll understand:- ✅ Simulating IoT sensors for digital twins

- ✅ Managing configuration with environment variables

- ✅ **MQTT Protocol Fundamentals** - Connection, publish/subscribe patterns- ✅ Error handling and connection management

- ✅ **IoT Sensor Simulation** - Realistic sensor data generation and transmission- ✅ Real-world IoT communication patterns

- ✅ **Real-time Data Visualization** - Live monitoring of sensor data streams

- ✅ **Digital Twin Concepts** - Virtual representation of physical IoT devices## 📁 Project Structure

- ✅ **MQTT Topic Management** - Hierarchical topic structures and wildcards

- ✅ **Error Handling & Resilience** - Connection management and recovery```

- ✅ **Professional GUI Development** - Modern desktop application designternion-emqx-client/

- ✅ **Configuration Management** - Environment-based settings and deployment├── 📂 venv/ # Python virtual environment

├── 📂 config/ # Configuration files

## 🏗️ Project Architecture│ ├── **init**.py

│ └── settings.py # Settings management

````├── 📂 examples/                # Learning examples

ternion-emqx-demo/│   ├── 01_basic_connection.py  # Basic MQTT connection

├── 📂 console/                    # Command-line MQTT client│   ├── 02_simple_publisher.py  # Publishing messages

│   ├── main.py                    # Interactive menu application│   ├── 03_simple_subscriber.py # Receiving messages

│   ├── requirements.txt           # Console dependencies│   └── 04_iot_sensor_simulator.py # Advanced IoT simulation

│   ├── .env / .env.example       # Environment configuration├── 📄 .env.example            # Environment template

│   ├── 📂 config/                # Configuration management├── 📄 requirements.txt        # Python dependencies

│   ├── 📂 examples/               # Learning examples (1-4)├── 📄 mqtt-client-1.py        # Main menu application

│   └── 📂 utils/                  # Utility functions└── 📄 README.md              # This file

├── 📂 gui/                        # Graphical MQTT client```

│   ├── main.py                    # GUI application entry point

│   ├── requirements.txt           # GUI dependencies## 🛠️ Prerequisites

│   ├── flet_env/                  # Virtual environment

│   ├── 📂 config/                 # Configuration management### Required Software

│   ├── 📂 services/               # MQTT service layer

│   ├── 📂 components/             # UI components1. **Python 3.7 or higher**

│   └── 📂 utils/                  # Utility functions

└── 📄 README.md                   # This documentation   ```bash

```   python --version

````

## 🔧 Prerequisites

2. **pip (Python package manager)**

### Required Software ```bash

pip --version

1. **Python 3.8 or higher** ```

   ```bash

   python --version### MQTT Broker

   ```

You need access to an MQTT broker. Choose one:

2. **Git** (for cloning)

   ````bash#### Option 1: Local EMQX Broker (Recommended for beginners)

   git --version

   ```**Using Docker (Recommended):**

   ````

3. **MQTT Broker** (choose one option):```bash

docker run -d \

#### Option A: Docker EMQX (Recommended) --name ternion.emqx \

````bash -p 1883:1883 \

docker run -d \  -p 8083:8083 \

  --name ternion-emqx \  -p 8084:8084 \

  -p 1883:1883 \  -p 8883:8883 \

  -p 8083:8083 \  -p 18083:18083 \

  -p 8084:8084 \  drsanti/emqx:latest

  -p 8883:8883 \```

  -p 18083:18083 \

  drsanti/emqx:latest**Alternative - Manual Installation:**

````

- Install EMQX locally: [EMQX Installation Guide](https://www.emqx.io/docs/en/v5.0/deploy/install.html)

**Dashboard Access:** http://localhost:18083 (admin/public)- Default connection: `localhost:1883`

#### Option B: Public Test Broker**Access EMQX Dashboard:**

- **Broker:** `test.mosquitto.org`

- **Port:** `1883`- Open browser: `http://localhost:18083`

- **No authentication required**- Default login: admin/public

## ⚡ Quick Start#### Option 2: Public Test Broker

### 1. Clone the Repository- Broker: `test.mosquitto.org`

- Port: `1883`

```bash- **Note**: Public brokers are for testing only, not production use

git clone https://github.com/drsanti/ternion-mqtt-demo.git

cd ternion-mqtt-demo#### Option 3: Cloud MQTT Service

```

- EMQX Cloud: [https://www.emqx.com/en/cloud](https://www.emqx.com/en/cloud)

### 2. Choose Your Application- AWS IoT Core, Azure IoT Hub, or Google Cloud IoT

#### 🖥️ Console Application (Beginner-Friendly)## ⚡ Quick Start

```````bash### Step 1: Clone and Setup

# Navigate to console directory

cd console```bash

# Navigate to the project directory

# Install dependenciescd ternion-emqx-client

pip install -r requirements.txt```



# Run the interactive menu### Step 2: Create Virtual Environment

python main.py

``````bash

# Create virtual environment

#### 🖼️ GUI Application (Advanced)python -m venv venv



```bash# Activate virtual environment (Windows)

# Navigate to GUI directoryvenv\Scripts\activate

cd gui

# For Mac/Linux:

# Activate virtual environment# source venv/bin/activate

# Windows:```

.\flet_env\Scripts\activate

# Linux/macOS:You should see `(venv)` in your command prompt, indicating the virtual environment is active.

source ./flet_env/bin/activate

### Step 3: Install Dependencies

# Install dependencies (if needed)

pip install -r requirements.txt```bash

pip install -r requirements.txt

# Run the GUI application```

python main.py

```### Step 4: Configure Environment



## 📱 Applications```bash

# Copy the example environment file

### 🖥️ Console Applicationcopy .env.example .env



**Perfect for learning MQTT basics and running sensor simulations.**# Edit .env file with your MQTT broker settings

notepad .env

**Features:**```

- 📚 Interactive learning examples (4 progressive lessons)

- 🤖 Advanced IoT sensor simulator with 8 different sensor types**Example .env configuration:**

- 📊 Beautiful terminal tables using PrettyTable

- 🔄 Real-time sensor data generation and publishing```env

- ⚡ Quick setup and easy to understand# For local EMQX broker

MQTT_BROKER=localhost

**Usage:**MQTT_PORT=1883

```bashMQTT_USERNAME=

cd consoleMQTT_PASSWORD=

python main.py

```# For public test broker

# MQTT_BROKER=test.mosquitto.org

### 🖼️ GUI Application# MQTT_PORT=1883

```````

**Professional desktop interface for real-time MQTT monitoring.**

### Step 5: Run Your First Example

**Features:**

- 🎨 Modern Material Design 3 interface```bash

- 📱 Responsive layout for different screen sizes# Run the main menu application

- 📊 Real-time sensor data visualization with live updatespython mqtt-client-1.py

- 📈 System metrics and statistics dashboard```

- 🔔 Connection status monitoring with visual indicators

- 📝 Comprehensive activity logging with color-coded messagesOr run examples directly:

- ⚙️ Advanced configuration management

````bash

**Usage:**# Test basic connection

```bashpython examples/01_basic_connection.py

cd gui```

# Activate virtual environment first

python main.py## 📚 Examples

````

### 1️⃣ Basic Connection (`01_basic_connection.py`)

## 🎮 Examples & Demos

**What it does:**

### Console Examples (Progressive Learning)

- Connects to the MQTT broker

1. **🔌 Basic Connection** (`01_basic_connection.py`)- Shows connection status

   - Learn MQTT broker connection- Demonstrates proper cleanup

   - Handle connection callbacks

   - Basic error handling**Perfect for:**

2. **📤 Simple Publisher** (`02_simple_publisher.py`)- First-time MQTT users

   - Publish messages to topics- Testing broker connectivity

   - JSON payload formatting- Understanding connection callbacks

   - Topic naming conventions

**Run it:**

3. **📥 Simple Subscriber** (`03_simple_subscriber.py`)

   - Subscribe to topics and wildcards```bash

   - Message processingpython examples/01_basic_connection.py

   - Real-time data handling```

4. **🏭 IoT Sensor Simulator** (`04_iot_sensor_simulator.py`)### 2️⃣ Simple Publisher (`02_simple_publisher.py`)

   - **8 sensor types**: Temperature, Humidity, Pressure, Light, Motion

   - **Realistic data patterns** with persistence and drift**What it does:**

   - **Failure simulation** with automatic recovery

   - **Professional tables** with real-time updates- Publishes text and JSON messages

   - **System metrics** and monitoring- Shows different data formats

- Demonstrates topic organization

### GUI Features Demonstration

**Perfect for:**

- **Connection Management**: Visual broker connection with status indicators

- **Topic Subscription**: Subscribe to sensor data topics with wildcards- Learning message publishing

- **Live Data Display**: Real-time sensor cards with status icons- Understanding JSON data

- **Message Publishing**: Send control commands to IoT devices- Topic naming patterns

- **Activity Logging**: Complete audit trail of all MQTT operations

**Run it:**

## ⚙️ Configuration

```bash

### Environment Variablespython examples/02_simple_publisher.py

```

Create a `.env` file in either application directory:

### 3️⃣ Simple Subscriber (`03_simple_subscriber.py`)

````env

# MQTT Broker Settings**What it does:**

MQTT_BROKER=localhost

MQTT_PORT=1883- Subscribes to multiple topics

MQTT_USERNAME=- Receives and parses messages

MQTT_PASSWORD=- Shows wildcard subscriptions



# Client Settings**Perfect for:**

CLIENT_ID=ternion_client

KEEP_ALIVE=60- Learning message receiving

- Understanding topic filters

# Topic Configuration- Data processing patterns

BASE_TOPIC=ternion/sensors

SENSOR_TOPIC=ternion/sensors/data**Run it:**

CONTROL_TOPIC=ternion/control

STATUS_TOPIC=ternion/status```bash

# Start subscriber first

# Sensor Simulationpython examples/03_simple_subscriber.py

SIMULATION_INTERVAL=5.0

TEMPERATURE_MIN=18.0# In another terminal, run publisher

TEMPERATURE_MAX=25.0python examples/02_simple_publisher.py

HUMIDITY_MIN=40.0```

HUMIDITY_MAX=80.0

### 4️⃣ IoT Sensor Simulator (`04_iot_sensor_simulator.py`)

# GUI Specific

WINDOW_WIDTH=1600**What it does:**

WINDOW_HEIGHT=1000

THEME_MODE=light- Simulates multiple IoT sensors

```- Generates realistic sensor data

- Handles sensor failures and recovery

### MQTT Topic Structure- Demonstrates production patterns



```**Perfect for:**

ternion/

├── sensors/- Understanding IoT applications

│   └── data/- Digital twin concepts

│       ├── temperature/- Real-world data patterns

│       │   ├── TEMP_001

│       │   └── TEMP_002**Run it:**

│       ├── humidity/

│       │   ├── HUM_001```bash

│       │   └── HUM_002python examples/04_iot_sensor_simulator.py

│       ├── pressure/PRES_001```

│       ├── light/LIGHT_001

│       └── motion/## ⚙️ Configuration

│           ├── MOTION_001

│           └── MOTION_002### Environment Variables

├── control/           # Command topics

└── status/           # System status topicsCreate a `.env` file (copy from `.env.example`) and customize:

````

````env

## 🔧 Troubleshooting# MQTT Broker Settings

MQTT_BROKER=localhost          # Broker hostname/IP

### Common IssuesMQTT_PORT=1883                # Broker port

MQTT_USERNAME=                # Username (if required)

#### 1. **ModuleNotFoundError: No module named 'paho'**MQTT_PASSWORD=                # Password (if required)

```bash

pip install paho-mqtt# Client Settings

```CLIENT_ID=ternion_client      # Unique client identifier

KEEP_ALIVE=60                 # Connection keep-alive (seconds)

#### 2. **Connection Refused (Broker not running)**

- Start your MQTT broker (Docker EMQX or local installation)# Topic Settings

- Check broker address and port in configurationBASE_TOPIC=ternion/sensors    # Base topic for messages

- Verify firewall settingsSENSOR_TOPIC=ternion/sensors/data  # Sensor data topic

CONTROL_TOPIC=ternion/control # Control messages topic

#### 3. **GUI Icons showing as question marks**STATUS_TOPIC=ternion/status   # Status messages topic

- This is now fixed - the application uses proper Flet icons

- Ensure you're running the latest version# Sensor Simulation Settings

SIMULATION_INTERVAL=5         # Data generation interval (seconds)

#### 4. **Virtual Environment Issues (GUI)**TEMPERATURE_MIN=18.0          # Minimum temperature (°C)

```bashTEMPERATURE_MAX=25.0          # Maximum temperature (°C)

# Recreate virtual environmentHUMIDITY_MIN=40.0            # Minimum humidity (%)

cd guiHUMIDITY_MAX=80.0            # Maximum humidity (%)

python -m venv flet_env```

# Activate and reinstall

.\flet_env\Scripts\activate  # Windows### Configuration in Code

source ./flet_env/bin/activate  # Linux/macOS

pip install -r requirements.txtThe `config/settings.py` file automatically loads these variables:

````

```python

### Performance Tipsfrom config import config



- **For high-frequency data**: Adjust `SIMULATION_INTERVAL` to balance performance# Use configuration values

- **For many sensors**: Consider using separate topic subscriptionsprint(f"Broker: {config.MQTT_BROKER}:{config.MQTT_PORT}")

- **For GUI responsiveness**: Monitor system resources with many concurrent sensorsprint(f"Client ID: {config.CLIENT_ID}")

```

## 🚀 Advanced Usage

## 🔧 Troubleshooting

### Running Multiple Clients

### Common Issues

1. **Start the sensor simulator** (console):

```bash#### 1. "Connection refused" error

cd console

python main.py**Problem:** Cannot connect to MQTT broker

# Choose option 4: IoT Sensor Simulator**Solutions:**

```

- Check if MQTT broker is running

2. **Monitor with GUI** (separate terminal):- Verify `MQTT_BROKER` and `MQTT_PORT` in `.env`

```bash- Test with public broker: `test.mosquitto.org:1883`

cd gui- Check firewall settings

python main.py

# Connect and subscribe to "ternion/sensors/data/+/+"#### 2. "Module not found" error

````

**Problem:** Python can't find required modules

3. **Control via console** (third terminal):**Solutions:**

```bash

cd console- Ensure virtual environment is activated: `venv\Scripts\activate`

python main.py- Install dependencies: `pip install -r requirements.txt`

# Choose option 2: Simple Publisher- Check Python path

# Send control commands

```#### 3. "Permission denied" error



### Docker Deployment**Problem:** Cannot create virtual environment or install packages

**Solutions:**

For production deployment, you can containerize the applications:

- Run command prompt as administrator (Windows)

```dockerfile- Check folder permissions

# Dockerfile example for console app- Use `python -m pip` instead of `pip`

FROM python:3.9-slim

WORKDIR /app#### 4. Messages not received

COPY console/ .

RUN pip install -r requirements.txt**Problem:** Publisher sends but subscriber doesn't receive

CMD ["python", "main.py"]**Solutions:**

````

- Ensure both use same broker settings

## 🤝 Contributing- Check topic names match exactly

- Verify subscriber is running when publisher sends

We welcome contributions! Please follow these guidelines:- Check QoS settings

1. **Fork the repository**### Debug Mode

2. **Create a feature branch**: `git checkout -b feature/amazing-feature`

3. **Commit changes**: `git commit -m 'Add amazing feature'`Enable detailed logging by modifying examples:

4. **Push to branch**: `git push origin feature/amazing-feature`

5. **Open a Pull Request**```python

import logging

### Development Setuplogging.basicConfig(level=logging.DEBUG)

````

```bash

# Clone your fork### Test Connectivity

git clone https://github.com/yourusername/ternion-mqtt-demo.git

cd ternion-mqtt-demoQuick broker test:



# Create development environment```bash

python -m venv dev_env# Install mosquitto clients (optional)

source dev_env/bin/activate  # Linux/macOS# Windows: Download from https://mosquitto.org/download/

# or# Mac: brew install mosquitto

dev_env\Scripts\activate  # Windows# Linux: sudo apt-get install mosquitto-clients



# Install development dependencies# Test publish

pip install -r console/requirements.txtmosquitto_pub -h localhost -t test/topic -m "Hello MQTT"

pip install -r gui/requirements.txt

```# Test subscribe

mosquitto_sub -h localhost -t test/topic

## 📚 Learning Resources```



- **MQTT Protocol**: [MQTT.org](https://mqtt.org/)## 📖 Next Steps

- **EMQX Documentation**: [EMQX Docs](https://www.emqx.io/docs/)

- **Flet Framework**: [Flet.dev](https://flet.dev/)### Beginner Path

- **IoT Best Practices**: [IoT Security Foundation](https://www.iotsecurityfoundation.org/)

1. ✅ Complete all 4 examples

## 📄 License2. ✅ Modify sensor parameters in the simulator

3. ✅ Create your own sensor types

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.4. ✅ Experiment with different topics



## 🙏 Acknowledgments### Intermediate Path



- **EMQX Team** for the excellent MQTT broker1. 🔄 Add data persistence (SQLite database)

- **Flet Team** for the amazing Python GUI framework2. 🔄 Create a web dashboard for sensor data

- **Eclipse Paho** for the robust MQTT client library3. 🔄 Implement sensor alerting system

- **PrettyTable** for beautiful console output formatting4. 🔄 Add MQTT security (TLS/SSL)



---### Advanced Path



**Built with ❤️ by the TERNION AI Team**1. 🚀 Build a complete digital twin system

2. 🚀 Integrate with cloud services (AWS IoT, Azure IoT)

For questions or support, please open an issue on GitHub or contact us at [support@ternion.ai](mailto:support@ternion.ai)3. 🚀 Add machine learning for predictive analytics

4. 🚀 Create mobile app integration

---

### Recommended Resources

### 🔗 Quick Links

- **MQTT Specification:** [https://mqtt.org/](https://mqtt.org/)

- 🌐 **Live Demo**: [Coming Soon]- **Paho MQTT Documentation:** [https://www.eclipse.org/paho/index.php?page=clients/python/index.php](https://www.eclipse.org/paho/index.php?page=clients/python/index.php)

- 📖 **Documentation**: [Wiki](../../wiki)- **EMQX Documentation:** [https://www.emqx.io/docs/](https://www.emqx.io/docs/)

- 🐛 **Report Bug**: [Issues](../../issues)- **IoT Concepts:** [https://www.ibm.com/cloud/learn/iot-explained](https://www.ibm.com/cloud/learn/iot-explained)

- 💡 **Request Feature**: [Issues](../../issues)

- 💬 **Discussions**: [Discussions](../../discussions)## 🤝 Contributing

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
````
