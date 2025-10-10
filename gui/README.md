# MQTT Client GUI Application

A modern graphical user interface for MQTT client operations built with Flet framework.

## 🌟 Features

- **Real-time MQTT Connection**: Connect to any MQTT broker with authentication support
- **Topic Subscription**: Subscribe to multiple topics and monitor incoming messages
- **Message Publishing**: Publish JSON messages to any topic
- **Sensor Data Visualization**: Real-time display of sensor data
- **Connection Status Monitoring**: Visual indicators for connection status
- **Message Logging**: Complete log of all MQTT operations with timestamps
- **Configurable Settings**: Environment-based configuration system
- **Cross-platform Support**: Works on Windows, macOS, and Linux

## 📁 Project Structure

```
gui/
├── main.py                 # Main application entry point
├── requirements.txt        # Python dependencies
├── .env.example           # Environment configuration template
├── README.md              # This documentation
├── flet_env/              # Virtual environment (auto-created)
├── config/
│   ├── __init__.py
│   └── settings.py        # Configuration management
├── services/
│   ├── __init__.py
│   └── mqtt_service.py    # MQTT connection service
├── components/
│   └── __init__.py        # UI components (extensible)
└── utils/
    └── __init__.py        # Utility functions
```

## 🚀 Quick Start Guide

### Prerequisites

- Python 3.8 or higher installed on your system
- Git (optional, for cloning the repository)
- Access to an MQTT broker (local or remote)

### Step-by-Step Setup

#### 1. Navigate to the GUI Directory

Open your terminal/command prompt and navigate to the GUI application directory:

```cmd
cd "D:\CODE\2025\TERNION_AI_DigitalTwins\python\ternion-emqx-demo\gui"
```

#### 2. Activate the Virtual Environment

**For Windows Command Prompt:**

```cmd
.\flet_env\Scripts\Activate
```

**For Windows PowerShell:**

```powershell
.\flet_env\Scripts\Activate.ps1
```

**For Linux/macOS:**

```bash
source ./flet_env/bin/activate
```

✅ **Success indicator:** You should see `(flet_env)` at the beginning of your command prompt.

#### 3. Verify Dependencies (Optional)

Check if all required packages are installed:

```cmd
pip list
```

You should see packages like: `flet`, `paho-mqtt`, `python-dotenv`, `colorama`

#### 4. Run the Application

```cmd
python .\main.py
```

🎉 **The GUI application should now launch in a new window!**

## ⚙️ Configuration

### Environment Variables (Optional)

1. **Create a configuration file** (optional - the app works with defaults):

   ```cmd
   copy .env.example .env
   ```

2. **Edit the `.env` file** with your MQTT broker settings:

   ```env
   # MQTT Broker Configuration
   MQTT_BROKER=localhost
   MQTT_PORT=1883
   MQTT_USERNAME=your-username
   MQTT_PASSWORD=your-password

   # GUI Configuration
   WINDOW_WIDTH=1200
   WINDOW_HEIGHT=800
   THEME_MODE=light
   ```

### Default Settings

If no `.env` file is present, the application uses these defaults:

- **Broker:** localhost
- **Port:** 1883
- **Theme:** Light mode
- **Window Size:** 1200x800

## 📖 How to Use the Application

### 1. Connection Setup

1. **Enter MQTT Broker Details:**

   - Broker address (e.g., `localhost`, `test.mosquitto.org`, `broker.emqx.io`)
   - Port (usually `1883` for non-secure, `8883` for secure)
   - Username and password (if required)

2. **Click "Connect":**
   - 🟢 Green indicator = Connected successfully
   - 🔴 Red indicator = Connection failed

### 2. Subscribing to Topics

1. **Enter topic name** in the subscription field:
   - Examples: `sensor/temperature`, `iot/+/data`, `home/living-room/#`
2. **Click "Subscribe"**

3. **View incoming messages** in the "Sensor Data" section

### 3. Publishing Messages

1. **Enter target topic** (e.g., `control/led`, `sensor/command`)

2. **Write JSON message:**

   ```json
   {
   	"command": "turn_on",
   	"brightness": 80
   }
   ```

3. **Click "Publish"**

### 4. Monitoring

- **Sensor Data Panel:** Shows real-time data from subscribed topics
- **Logs Panel:** Displays all MQTT operations with timestamps

## 🔧 Troubleshooting

### Common Issues and Solutions

#### ❌ "ModuleNotFoundError: No module named 'flet'"

**Problem:** Virtual environment not activated or dependencies not installed.

**Solution:**

```cmd
# Make sure you're in the GUI directory
cd "D:\CODE\2025\TERNION_AI_DigitalTwins\python\ternion-emqx-demo\gui"

# Activate virtual environment
.\flet_env\Scripts\Activate

# Verify activation (should show (flet_env) in prompt)
# Then run the application
python .\main.py
```

#### ❌ "Connection error: Unsupported callback API version"

**Problem:** MQTT client compatibility issue (already fixed in the code).

**Solution:** The code has been updated to use the correct callback API version. If you still see this error, ensure you have the latest version of the files.

#### ❌ Cannot connect to MQTT broker

**Solutions:**

1. **Check broker address and port**
2. **Test with a public broker first:**

   - Broker: `test.mosquitto.org`
   - Port: `1883`
   - No username/password needed

3. **Verify network connectivity**
4. **Check firewall settings**

#### ❌ Application window doesn't appear

**Solutions:**

1. **Check terminal for error messages**
2. **Try running with verbose output:**
   ```cmd
   python -v .\main.py
   ```
3. **Restart the application**

### Test with Public MQTT Broker

To quickly test the application, use these public broker settings:

| Setting    | Value                |
| ---------- | -------------------- |
| Broker     | `test.mosquitto.org` |
| Port       | `1883`               |
| Username   | _(leave empty)_      |
| Password   | _(leave empty)_      |
| Test Topic | `test/topic`         |

## 🧪 Testing the Application

### Basic Functionality Test

1. **Connect to a broker** (use public broker for testing)
2. **Subscribe to topic:** `test/mqtt-gui`
3. **Publish message to same topic:**
   ```json
   {
   	"test": "Hello from MQTT GUI!",
   	"timestamp": "2025-10-10 14:30:00"
   }
   ```
4. **Verify:** You should see the message appear in the sensor data section

### Advanced Testing

1. **Subscribe to wildcard topics:** `test/+` or `sensors/#`
2. **Test with multiple topics**
3. **Verify connection status changes**
4. **Check log messages for all operations**

## 🔄 Integration with Console Application

This GUI application is fully compatible with the console application in `../console/`. They share:

- Same configuration system
- Same topic structure
- Same message formats
- Compatible MQTT settings

You can run both applications simultaneously for comprehensive MQTT monitoring and control.

## 🛠️ Development

### Adding Features

The application is designed to be modular and extensible:

#### Adding UI Components

Create new components in `components/`:

```python
# components/chart_component.py
import flet as ft

class SensorChart(ft.UserControl):
    def build(self):
        return ft.Container(
            content=ft.Text("Custom Chart Component"),
            padding=10
        )
```

#### Adding Services

Create new services in `services/`:

```python
# services/data_logger.py
class DataLogger:
    def __init__(self):
        self.log_file = "mqtt_data.log"

    def log_sensor_data(self, topic, data):
        # Your logging implementation
        pass
```

### Code Style

The project follows PEP 8 guidelines. For development:

```cmd
# Install development dependencies
pip install black flake8

# Format code
black .

# Check code style
flake8 .
```

## 📚 Additional Resources

- [Flet Documentation](https://flet.dev/docs/)
- [Paho MQTT Python Documentation](https://www.eclipse.org/paho/index.php?page=clients/python/index.php)
- [MQTT Protocol Specification](https://mqtt.org/)
- [EMQX Broker Documentation](https://www.emqx.io/docs/)

## 🆘 Support

If you encounter issues:

1. **Check this README** for common solutions
2. **Review the logs** in the application for error details
3. **Test with a public MQTT broker** to isolate connection issues
4. **Verify all steps** in the setup process

## 📝 Version History

- **v1.0** - Initial release with basic MQTT GUI functionality
- **v1.1** - Fixed callback API compatibility issues
- **v1.2** - Enhanced error handling and user experience

---

**🎯 Ready to start?** Follow the [Quick Start Guide](#-quick-start-guide) above!
