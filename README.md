# TERNION MQTT Demo

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![MQTT](https://img.shields.io/badge/MQTT-3.1.1-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)

🚀 **A beginner-friendly MQTT client project for learning IoT concepts and digital twin development.**

This project provides simple, well-documented examples to help you understand MQTT communication patterns, IoT sensor simulation, and digital twin concepts through two complementary applications:

- **Console Application**: Command-line MQTT client with interactive examples
- **GUI Application**: Modern graphical interface for real-time MQTT monitoring

## 🎯 What You'll Learn

- ✅ **MQTT Protocol Fundamentals** - Connection, publish/subscribe patterns
- ✅ **IoT Sensor Simulation** - Realistic sensor data generation and transmission
- ✅ **Real-time Data Visualization** - Live monitoring of sensor data streams
- ✅ **Digital Twin Concepts** - Virtual representation of physical IoT devices
- ✅ **Professional GUI Development** - Modern desktop application design

## 🚀 Quick Start

### Prerequisites

- Python 3.8+ installed
- Docker (for EMQX broker) or access to MQTT broker

### Installation

```bash
# Clone the repository
git clone https://github.com/drsanti/ternion-emqx-demo.git
cd ternion-emqx-demo
```

### Start MQTT broker (Docker)

```bash
docker run -d --name ternion-emqx -p 1883:1883 -p 18083:18083 drsanti/emqx:latest
```

### Run console application

```bash
cd console
# Create and activate virtual environment
python -m venv console_env
# Windows:
console_env\Scripts\activate
# Linux/macOS:
# source console_env/bin/activate

# Copy and configure environment variables
copy .env.example .env
# Linux/macOS: cp .env.example .env
# Edit .env file with your MQTT broker settings

pip install -r requirements.txt
python main.py
```

### Run GUI application (separate terminal)

```bash
cd gui
# Create and activate virtual environment (if not already created)
python -m venv flet_env
# Windows:
flet_env\Scripts\activate
# Linux/macOS:
# source flet_env/bin/activate

# Copy and configure environment variables
copy .env.example .env
# Linux/macOS: cp .env.example .env
# Edit .env file with your MQTT broker settings

pip install -r requirements.txt
python main.py
```

## 📁 Applications

### 🖥️ Console Application

**Perfect for learning MQTT basics**

- 📚 4 progressive learning examples
- 🤖 Advanced IoT sensor simulator (8 sensor types)
- 📊 Real-time data with beautiful terminal tables
- ⚡ Quick setup and easy to understand

### 🖼️ GUI Application

**Professional real-time monitoring interface**

- 🎨 Modern Material Design 3 interface
- 📊 Live sensor data visualization
- 📈 Real-time charts and dashboards
- 🔔 Connection status monitoring
- 📝 Activity logging and control panels

## 📚 Documentation

| Document                                      | Description                         |
| --------------------------------------------- | ----------------------------------- |
| [🚀 Quick Start Guide](docs/quick-start.md)   | Get up and running in minutes       |
| [🏗️ Architecture](docs/architecture.md)       | System design and data flow         |
| [🎮 Examples & Demos](docs/examples.md)       | Step-by-step tutorials and examples |
| [⚙️ Configuration](docs/configuration.md)     | Environment setup and customization |
| [🔧 Troubleshooting](docs/troubleshooting.md) | Common issues and solutions         |
| [🤝 Contributing](docs/contributing.md)       | How to contribute to the project    |

## 🛠️ Project Structure

```
ternion-emqx-demo/
├── 📁 console/          # Command-line MQTT client
│   ├── main.py         # Interactive menu application
│   ├── examples/       # 4 learning examples
│   └── config/         # Configuration management
├── 📁 gui/             # Modern desktop GUI
│   ├── main.py         # GUI application entry
│   ├── services/       # MQTT service layer
│   └── components/     # UI components
├── 📁 docs/            # Comprehensive documentation
└── README.md           # This file
```

## 🎮 Key Features

### Console Examples

1. **Basic Connection** - Learn MQTT fundamentals
2. **Simple Publisher** - Send messages and commands
3. **Simple Subscriber** - Receive and process data
4. **IoT Sensor Simulator** - Advanced simulation with 8 sensor types

### GUI Features

- **Real-time Dashboard** - Live sensor monitoring
- **Interactive Controls** - Send commands and configure settings
- **Data Visualization** - Charts, graphs, and metrics
- **Connection Management** - Visual broker status and controls

## 🌟 Getting Started

1. **[📖 Read Quick Start Guide](docs/quick-start.md)** - Essential setup steps
2. **[🎮 Try Examples](docs/examples.md)** - Start with console examples
3. **[🖼️ Launch GUI](docs/quick-start.md#gui-application)** - Experience real-time monitoring
4. **[⚙️ Customize](docs/configuration.md)** - Configure for your needs

## 📋 Requirements

- **Python 3.8+**
- **MQTT Broker** (EMQX recommended)
- **Dependencies**: Listed in `requirements.txt` files

## 🎯 Use Cases

- **Learning MQTT** - Educational examples and tutorials
- **IoT Prototyping** - Rapid sensor simulation and testing
- **Digital Twin Development** - Virtual device representation
- **Real-time Monitoring** - Live data dashboards
- **MQTT Testing** - Broker and client validation

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](docs/contributing.md) for:

- Development setup
- Code style guidelines
- Pull request process
- Community guidelines

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **EMQX Team** - Excellent MQTT broker
- **Flet Team** - Amazing Python GUI framework
- **Eclipse Paho** - Robust MQTT client library
- **Community Contributors** - Thank you for your support!

---

**Built with ❤️ by the TERNION AI Team**

For questions or support, please [open an issue](../../issues) or contact us at [support@ternion.ai](mailto:support@ternion.ai)

---

**🎉 Happy Learning!**

_Start your IoT journey today - explore, experiment, and build amazing connected applications!_
