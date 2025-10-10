# 🔧 Troubleshooting Guide

## Common Issues

### 1. Connection Refused Error

**Problem:** Cannot connect to MQTT broker

**Symptoms:**

- `Connection refused` error message
- `ConnectionRefusedError` exception
- Timeout during connection attempt

**Solutions:**

#### Check Broker Status

```bash
# Test if EMQX is running
docker ps | grep emqx

# Check port availability
netstat -an | grep 1883
# or
telnet localhost 1883
```

#### Verify Configuration

```bash
# Check .env file
cat .env | grep MQTT_BROKER
cat .env | grep MQTT_PORT

# Test with public broker
MQTT_BROKER=test.mosquitto.org python examples/01_basic_connection.py
```

#### Firewall Settings

```bash
# Windows: Allow port 1883
netsh advfirewall firewall add rule name="MQTT" dir=in action=allow protocol=TCP localport=1883

# Linux: Open port
sudo ufw allow 1883
```

---

### 2. Module Not Found Error

**Problem:** Python can't find required modules

**Symptoms:**

- `ModuleNotFoundError: No module named 'paho'`
- `ImportError` for project modules

**Solutions:**

#### Virtual Environment

```bash
# Check if virtual environment is activated
which python  # Should point to venv/bin/python

# Activate virtual environment
# Windows:
.\flet_env\Scripts\activate
# Linux/macOS:
source ./flet_env/bin/activate

# Verify activation
pip list | grep paho
```

#### Install Dependencies

```bash
# Install missing packages
pip install -r requirements.txt

# Install specific package
pip install paho-mqtt

# Check Python path
python -c "import sys; print(sys.path)"
```

#### Path Issues

```bash
# Add current directory to Python path
export PYTHONPATH="${PYTHONPATH}:$(pwd)"

# Or modify sys.path in code
import sys
sys.path.append('.')
```

---

### 3. Permission Denied Error

**Problem:** Cannot create virtual environment or install packages

**Symptoms:**

- `Permission denied` when creating venv
- `Access denied` during pip install

**Solutions:**

#### Windows

```bash
# Run as administrator
# Right-click Command Prompt → "Run as administrator"

# Or use PowerShell with execution policy
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### Linux/macOS

```bash
# Check directory permissions
ls -la

# Fix permissions
chmod 755 .
chmod -R 755 gui/

# Use user-local install
pip install --user -r requirements.txt
```

#### Alternative Package Manager

```bash
# Use python -m pip instead of pip
python -m pip install -r requirements.txt

# Use conda if available
conda install paho-mqtt
```

---

### 4. Messages Not Received

**Problem:** Publisher sends but subscriber doesn't receive

**Symptoms:**

- Publisher reports success
- Subscriber shows no incoming messages
- GUI shows no data updates

**Solutions:**

#### Topic Matching

```bash
# Check exact topic names
# Publisher:
mosquitto_pub -h localhost -t "ternion/sensors/data/temp/001" -m "test"

# Subscriber:
mosquitto_sub -h localhost -t "ternion/sensors/data/temp/001"

# Use wildcards for debugging
mosquitto_sub -h localhost -t "ternion/+/+/+/+"
```

#### QoS Settings

```python
# Ensure matching QoS levels
client.publish("topic", "message", qos=1)
client.subscribe("topic", qos=1)
```

#### Timing Issues

```bash
# Start subscriber first, then publisher
# Terminal 1:
python examples/03_simple_subscriber.py

# Terminal 2 (after subscriber is ready):
python examples/02_simple_publisher.py
```

---

### 5. GUI Not Starting

**Problem:** Flet GUI application fails to launch

**Symptoms:**

- Black screen or no window
- `flet` module errors
- Window opens but content missing

**Solutions:**

#### Flet Installation

```bash
# Reinstall flet
pip uninstall flet
pip install flet

# Check flet version
pip show flet
```

#### Display Issues

```bash
# Linux: Check display
echo $DISPLAY

# Set display if needed
export DISPLAY=:0

# For WSL/Remote systems
export DISPLAY=host.docker.internal:0
```

#### Dependencies

```bash
# Install system dependencies (Linux)
sudo apt-get install python3-tk

# macOS
brew install python-tk
```

---

### 6. High CPU Usage

**Problem:** Application consuming excessive CPU

**Symptoms:**

- High CPU usage in Task Manager
- Slow system performance
- Application freezing

**Solutions:**

#### Adjust Simulation Interval

```env
# Increase interval to reduce frequency
SIMULATION_INTERVAL=10.0  # Instead of 1.0
```

#### Optimize Loops

```python
# Add sleep in tight loops
import time
while True:
    # Process data
    time.sleep(0.1)  # Prevent 100% CPU usage
```

#### Message Rate Limiting

```python
# Limit message publishing rate
import time
last_publish = 0
min_interval = 1.0  # 1 second minimum

if time.time() - last_publish >= min_interval:
    client.publish(topic, message)
    last_publish = time.time()
```

---

### 7. Memory Leaks

**Problem:** Application memory usage keeps increasing

**Symptoms:**

- RAM usage grows over time
- Eventually causes system slowdown
- Application crashes with memory errors

**Solutions:**

#### Message History Limits

```python
# Limit stored messages
MAX_MESSAGES = 1000
message_history = collections.deque(maxlen=MAX_MESSAGES)
```

#### GUI Updates

```python
# Clear old chart data
if len(chart_data) > MAX_POINTS:
    chart_data = chart_data[-MAX_POINTS:]
```

#### Connection Management

```python
# Properly disconnect
try:
    client.disconnect()
    client.loop_stop()
except:
    pass
```

## Performance Optimization

### For High-Frequency Data

```env
# Configuration adjustments
SIMULATION_INTERVAL=0.1
MAX_DATA_POINTS=50
CHART_UPDATE_INTERVAL=500
```

### For Many Sensors

```python
# Use separate subscriptions
for sensor_type in ['temperature', 'humidity', 'pressure']:
    client.subscribe(f"ternion/sensors/data/{sensor_type}/+")
```

### For GUI Responsiveness

```python
# Use threading for MQTT operations
import threading

def mqtt_loop():
    client.loop_forever()

mqtt_thread = threading.Thread(target=mqtt_loop)
mqtt_thread.daemon = True
mqtt_thread.start()
```

## Debug Tools

### MQTT Debug Clients

```bash
# Mosquitto clients
mosquitto_pub -h localhost -t test/topic -m "debug message"
mosquitto_sub -h localhost -t "#" -v  # Subscribe to all topics

# MQTT Explorer (GUI tool)
# Download from: http://mqtt-explorer.com/
```

### Python Debugging

```python
# Enable MQTT client logging
import logging
logging.basicConfig(level=logging.DEBUG)

# Paho MQTT debug
client.enable_logger(logging.getLogger())

# Application debug
import pdb
pdb.set_trace()  # Breakpoint
```

### Network Debugging

```bash
# Check network connectivity
ping localhost
telnet localhost 1883

# Monitor network traffic
# Windows:
netstat -an | findstr 1883
# Linux:
ss -tulpn | grep 1883

# Packet capture
tcpdump -i lo port 1883
```

## Log Analysis

### Application Logs

```python
# Configure detailed logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)
```

### EMQX Logs

```bash
# Docker logs
docker logs ternion-emqx

# Follow logs
docker logs -f ternion-emqx

# Log file locations (if installed locally)
# Linux: /var/log/emqx/
# Windows: C:\Program Files\emqx\log\
```

## Getting Help

### Diagnostic Information

When reporting issues, include:

```bash
# System information
python --version
pip list | grep -E "(paho|flet|dotenv)"

# Environment
cat .env | head -10

# Error messages
tail -50 app.log

# Network status
netstat -an | grep 1883
```

### Useful Resources

- **MQTT Protocol**: [MQTT.org Specification](https://mqtt.org/)
- **Paho MQTT**: [Eclipse Paho Documentation](https://www.eclipse.org/paho/index.php?page=clients/python/index.php)
- **Flet Framework**: [Flet Documentation](https://flet.dev/)
- **EMQX Broker**: [EMQX Documentation](https://www.emqx.io/docs/)

### Community Support

- GitHub Issues: Report bugs and feature requests
- MQTT Community: [HiveMQ Community](https://community.hivemq.com/)
- Flet Discord: [Flet Community](https://discord.gg/dzWXP8D)
- Stack Overflow: Tag questions with `mqtt`, `python`, `flet`
