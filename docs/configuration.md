# ⚙️ Configuration Guide

## Environment Variables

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

## MQTT Broker Configuration

### Local EMQX Setup

#### Using Docker (Recommended)

```bash
docker run -d \
  --name ternion-emqx \
  -p 1883:1883 \
  -p 8083:8083 \
  -p 8084:8084 \
  -p 8883:8883 \
  -p 18083:18083 \
  -e EMQX_LOADED_PLUGINS="emqx_recon,emqx_retainer,emqx_management,emqx_dashboard" \
  drsanti/emqx:latest
```

#### Manual Installation

1. Download EMQX from [official website](https://www.emqx.io/downloads)
2. Install following platform-specific instructions
3. Configure `emqx.conf` for your needs
4. Start service: `sudo systemctl start emqx` (Linux)

### Cloud MQTT Brokers

#### EMQX Cloud

```env
MQTT_BROKER=your-cluster.emqx.cloud
MQTT_PORT=1883
MQTT_USERNAME=your_username
MQTT_PASSWORD=your_password
```

#### AWS IoT Core

```env
MQTT_BROKER=your-endpoint.iot.region.amazonaws.com
MQTT_PORT=8883
# Requires certificate-based authentication
```

#### Azure IoT Hub

```env
MQTT_BROKER=your-hub.azure-devices.net
MQTT_PORT=8883
# Requires SAS token or certificate
```

## Topic Structure Configuration

### Default Hierarchy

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

### Custom Topic Patterns

#### Location-based

```
building/floor1/room101/temperature
building/floor1/room102/humidity
building/floor2/room201/motion
```

#### Device-type based

```
sensors/environmental/temperature/device001
sensors/environmental/humidity/device002
sensors/security/motion/device003
```

#### Time-series optimized

```
data/2025/10/10/temperature/hourly
data/2025/10/10/humidity/hourly
alerts/critical/temperature/threshold
```

## Application Configuration

### Console Application

#### config/settings.py

```python
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # MQTT Settings
    MQTT_BROKER = os.getenv('MQTT_BROKER', 'localhost')
    MQTT_PORT = int(os.getenv('MQTT_PORT', 1883))
    MQTT_USERNAME = os.getenv('MQTT_USERNAME', '')
    MQTT_PASSWORD = os.getenv('MQTT_PASSWORD', '')

    # Client Settings
    CLIENT_ID = os.getenv('CLIENT_ID', 'ternion_client')
    KEEP_ALIVE = int(os.getenv('KEEP_ALIVE', 60))

    # Simulation Settings
    SIMULATION_INTERVAL = float(os.getenv('SIMULATION_INTERVAL', 5.0))
    TEMPERATURE_MIN = float(os.getenv('TEMPERATURE_MIN', 18.0))
    TEMPERATURE_MAX = float(os.getenv('TEMPERATURE_MAX', 25.0))

config = Config()
```

### GUI Application

#### Additional GUI Settings

```env
# Window Configuration
WINDOW_WIDTH=1600
WINDOW_HEIGHT=1000
WINDOW_RESIZABLE=true

# Theme Settings
THEME_MODE=light  # light, dark, system
PRIMARY_COLOR=#1976d2
SECONDARY_COLOR=#388e3c

# Chart Configuration
CHART_UPDATE_INTERVAL=1000  # milliseconds
MAX_DATA_POINTS=100
CHART_ANIMATION=true

# Logging Configuration
LOG_LEVEL=INFO  # DEBUG, INFO, WARNING, ERROR
LOG_FILE=app.log
MAX_LOG_ENTRIES=1000
```

## Security Configuration

### TLS/SSL Setup

#### Enable Encryption

```env
MQTT_USE_TLS=true
MQTT_CA_CERT_PATH=certs/ca.crt
MQTT_CERT_PATH=certs/client.crt
MQTT_KEY_PATH=certs/client.key
```

#### Certificate Management

```bash
# Generate CA certificate
openssl genrsa -out ca.key 2048
openssl req -new -x509 -days 365 -key ca.key -out ca.crt

# Generate client certificate
openssl genrsa -out client.key 2048
openssl req -new -key client.key -out client.csr
openssl x509 -req -days 365 -in client.csr -CA ca.crt -CAkey ca.key -out client.crt
```

### Authentication

#### Username/Password

```env
MQTT_USERNAME=sensor_client
MQTT_PASSWORD=secure_password_123
```

#### Token-based (Custom)

```env
MQTT_AUTH_TOKEN=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
AUTH_ENDPOINT=https://your-auth-server.com/validate
```

## Performance Tuning

### High-Frequency Data

```env
# Reduce simulation interval for faster updates
SIMULATION_INTERVAL=0.5

# Increase keep-alive for stable connections
KEEP_ALIVE=300

# Enable QoS for reliable delivery
DEFAULT_QOS=1
```

### Large Scale Deployment

```env
# Connection pooling
MAX_CONNECTIONS=100
CONNECTION_POOL_SIZE=10

# Message batching
BATCH_SIZE=10
BATCH_TIMEOUT=1000

# Memory optimization
MAX_MEMORY_USAGE=500MB
CLEANUP_INTERVAL=3600
```

## Development Configuration

### Debug Mode

```env
DEBUG=true
LOG_LEVEL=DEBUG
MQTT_LOG_LEVEL=DEBUG
ENABLE_PROFILING=true
```

### Testing Configuration

```env
# Use test broker for development
MQTT_BROKER=test.mosquitto.org
MQTT_PORT=1883

# Fast simulation for testing
SIMULATION_INTERVAL=0.1

# Small data sets
MAX_SENSORS=5
TEST_DATA_SIZE=100
```

## Configuration Validation

### Startup Checks

The applications automatically validate:

- MQTT broker connectivity
- Required environment variables
- File permissions
- Port availability

### Health Monitoring

- Connection status tracking
- Message rate monitoring
- Error rate analysis
- Performance metrics

## Environment-specific Configs

### Development (.env.dev)

```env
MQTT_BROKER=localhost
DEBUG=true
LOG_LEVEL=DEBUG
```

### Production (.env.prod)

```env
MQTT_BROKER=production-broker.company.com
MQTT_USE_TLS=true
LOG_LEVEL=WARNING
```

### Testing (.env.test)

```env
MQTT_BROKER=test.mosquitto.org
SIMULATION_INTERVAL=0.1
MAX_SENSORS=3
```
