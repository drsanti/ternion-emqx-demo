# 🚀 Quick Start Guide

## Prerequisites

### Required Software

1. **Python 3.8 or higher**

   ```bash
   python --version
   ```

2. **Git** (for cloning)
   ```bash
   git --version
   ```

### MQTT Broker Setup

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

## Installation

### Step 1: Clone Repository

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

## First Run

### Console Application

1. Run `python main.py` from the console directory
2. Choose option 1: "Basic Connection" to test broker connectivity
3. Progress through examples 2-4 to learn MQTT concepts
4. Try example 4: "IoT Sensor Simulator" for advanced features

### GUI Application

1. Run `python main.py` from the gui directory
2. Enter broker details in the connection panel
3. Click "Connect" to establish MQTT connection
4. Run the console sensor simulator to see live data
5. Use the control panel to send commands

## Verification

### Test Connection

- Console: Should show "Connected successfully" message
- GUI: Connection indicator should turn green
- EMQX Dashboard: Check client connections at `localhost:18083`

### Test Data Flow

1. Start GUI application
2. In another terminal, run console sensor simulator
3. Watch real-time sensor data appear in GUI dashboard
4. Check activity logs for message flow

## Next Steps

- Explore [Examples & Demos](examples.md)
- Configure your environment: [Configuration](configuration.md)
- Troubleshoot issues: [Troubleshooting](troubleshooting.md)
