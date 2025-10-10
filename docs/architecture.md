# 🏗️ System Architecture

## Project Structure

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

## GUI Application Architecture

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

## GUI Data Flow

1. **MQTT Service**: Handles broker connection and message processing
2. **Real-time Updates**: Live sensor data flows to dashboard components
3. **Interactive Controls**: User actions trigger MQTT commands
4. **State Management**: Connection status and data persistence
5. **Component Architecture**: Modular UI components for scalability

## Component Breakdown

### Services Layer

- **mqtt_service.py**: Core MQTT functionality (connect, publish, subscribe)
- **settings.py**: Configuration management and environment variables

### UI Components

- **Sensor Cards**: Individual sensor data display widgets
- **Status Indicators**: Connection and system status visualization
- **Real-time Charts**: Live data plotting and trends
- **Message Logger**: Activity tracking and debugging

### Data Management

- **Live Data Store**: In-memory storage for current sensor readings
- **Connection State**: MQTT broker connection status tracking
- **Message Queue**: Buffering for incoming MQTT messages
