"""
Configuration management for MQTT client
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Configuration class for MQTT client settings"""
    
    # MQTT Broker Settings
    MQTT_BROKER = os.getenv('MQTT_BROKER', 'localhost')
    MQTT_PORT = int(os.getenv('MQTT_PORT', 1883))
    MQTT_USERNAME = os.getenv('MQTT_USERNAME', '')
    MQTT_PASSWORD = os.getenv('MQTT_PASSWORD', '')
    
    # Client Settings
    CLIENT_ID = os.getenv('CLIENT_ID', 'ternion_client')
    KEEP_ALIVE = int(os.getenv('KEEP_ALIVE', 60))
    
    # Topic Settings
    BASE_TOPIC = os.getenv('BASE_TOPIC', 'ternion/sensors')
    SENSOR_TOPIC = os.getenv('SENSOR_TOPIC', 'ternion/sensors/data')
    CONTROL_TOPIC = os.getenv('CONTROL_TOPIC', 'ternion/control')
    STATUS_TOPIC = os.getenv('STATUS_TOPIC', 'ternion/status')
    
    # Sensor Simulation Settings
    SIMULATION_INTERVAL = float(os.getenv('SIMULATION_INTERVAL', 5.0))
    TEMPERATURE_MIN = float(os.getenv('TEMPERATURE_MIN', 18.0))
    TEMPERATURE_MAX = float(os.getenv('TEMPERATURE_MAX', 25.0))
    HUMIDITY_MIN = float(os.getenv('HUMIDITY_MIN', 40.0))
    HUMIDITY_MAX = float(os.getenv('HUMIDITY_MAX', 80.0))

# Create a global config instance
config = Config()