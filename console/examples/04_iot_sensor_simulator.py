"""
IoT Sensor Simulator with PrettyTable
====================================

This example demonstrates how to:
1. Simulate multiple IoT sensors
2. Generate realistic sensor data
3. Publish data continuously
4. Handle sensor failures and recovery
5. Display data in beautiful tables using PrettyTable

This is a more advanced example that shows real-world IoT patterns.
"""

import paho.mqtt.client as mqtt
import json
import time
import random
from datetime import datetime
from prettytable import PrettyTable
import sys
import os

# Add parent directory to path for config import
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import config

class SensorSimulator:
    """Simulates various IoT sensors with realistic data patterns."""
    
    def __init__(self, sensor_id, sensor_type, location):
        self.sensor_id = sensor_id
        self.sensor_type = sensor_type
        self.location = location
        self.is_online = True
        self.last_reading = None
        
        # Sensor-specific parameters
        self.base_values = self._get_base_values()
        self.drift_factor = random.uniform(0.95, 1.05)  # Sensor calibration drift
        
    def _get_base_values(self):
        """Get base values for different sensor types."""
        base_configs = {
            'temperature': {'min': config.TEMPERATURE_MIN, 'max': config.TEMPERATURE_MAX, 'unit': '°C'},
            'humidity': {'min': config.HUMIDITY_MIN, 'max': config.HUMIDITY_MAX, 'unit': '%'},
            'pressure': {'min': 1013.0, 'max': 1025.0, 'unit': 'hPa'},
            'light': {'min': 100, 'max': 1000, 'unit': 'lux'},
            'motion': {'min': 0, 'max': 1, 'unit': 'detected'}
        }
        return base_configs.get(self.sensor_type, {'min': 0, 'max': 100, 'unit': 'units'})
    
    def generate_reading(self):
        """Generate a realistic sensor reading."""
        if not self.is_online:
            return None
            
        base_min = self.base_values['min']
        base_max = self.base_values['max']
        
        if self.sensor_type == 'motion':
            # Motion sensor: binary with realistic patterns
            value = random.choices([0, 1], weights=[0.8, 0.2])[0]
        else:
            # Continuous sensors with some persistence and noise
            if self.last_reading is not None:
                # Add some persistence (sensor values don't change dramatically)
                change = random.uniform(-2, 2)
                value = self.last_reading + change
                value = max(base_min, min(base_max, value))
            else:
                value = random.uniform(base_min, base_max)
            
            # Apply sensor drift
            value *= self.drift_factor
            
            # Round based on sensor type
            if self.sensor_type in ['temperature', 'humidity', 'pressure']:
                value = round(value, 1)
            elif self.sensor_type == 'light':
                value = round(value)
        
        self.last_reading = value
        
        # Simulate occasional sensor failures
        if random.random() < 0.02:  # 2% chance of temporary failure
            self.is_online = False
            print(f"⚠️  Sensor {self.sensor_id} went offline")
            return None
        
        return {
            'sensor_id': self.sensor_id,
            'sensor_type': self.sensor_type,
            'location': self.location,
            'timestamp': datetime.now().isoformat(),
            'value': value,
            'unit': self.base_values['unit'],
            'status': 'online',
            'drift_factor': round(self.drift_factor, 3)
        }
    
    def recover(self):
        """Recover from sensor failure."""
        if not self.is_online:
            self.is_online = True
            print(f"✅ Sensor {self.sensor_id} recovered")

class IoTSensorSimulator:
    """Main simulator that manages multiple sensors with PrettyTable display."""
    
    def __init__(self):
        self.client = None
        self.sensors = []
        self.running = False
        self.current_readings = []  # Store current cycle readings for table display
        
        # Create multiple sensors
        self._create_sensors()
    
    def _create_sensors(self):
        """Create a variety of sensors."""
        sensor_configs = [
            ('TEMP_001', 'temperature', 'Building A - Lobby'),
            ('TEMP_002', 'temperature', 'Building A - Office 1'),
            ('HUM_001', 'humidity', 'Building A - Lobby'),
            ('HUM_002', 'humidity', 'Building A - Server Room'),
            ('PRES_001', 'pressure', 'Building A - Rooftop'),
            ('LIGHT_001', 'light', 'Building A - Parking Lot'),
            ('MOTION_001', 'motion', 'Building A - Entrance'),
            ('MOTION_002', 'motion', 'Building A - Hallway')
        ]
        
        for sensor_id, sensor_type, location in sensor_configs:
            sensor = SensorSimulator(sensor_id, sensor_type, location)
            self.sensors.append(sensor)
            print(f"🔧 Created {sensor_type} sensor: {sensor_id} at {location}")
    
    def on_connect(self, client, userdata, flags, rc):
        """Callback for when the client connects to the broker."""
        if rc == 0:
            print("✅ IoT Simulator connected successfully!")
            print(f"📊 Managing {len(self.sensors)} sensors")
        else:
            print(f"❌ Failed to connect. Return code: {rc}")
    
    def on_publish(self, client, userdata, mid):
        """Callback for when a message is published."""
        # Uncomment for detailed publish logging
        # print(f"📤 Message {mid} published")
        pass
    
    def publish_sensor_data(self, sensor_data):
        """Publish sensor data to MQTT."""
        topic = f"{config.SENSOR_TOPIC}/{sensor_data['sensor_type']}/{sensor_data['sensor_id']}"
        
        try:
            result = self.client.publish(topic, json.dumps(sensor_data))
            if result.rc == mqtt.MQTT_ERR_SUCCESS:
                # Store reading for table display
                self.current_readings.append(sensor_data)
            else:
                print(f"❌ Failed to publish data for {sensor_data['sensor_id']}")
        except Exception as e:
            print(f"❌ Error publishing sensor data: {e}")
    
    def display_sensor_table(self, cycle_num):
        """Display sensor readings in a beautiful table using PrettyTable."""
        if not self.current_readings:
            print("📭 No sensor data available")
            return
        
        # Create header with cycle and timestamp
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"\n🔄 Cycle {cycle_num} | {timestamp} | Reading sensors...")
        
        # Create PrettyTable
        table = PrettyTable()
        table.field_names = ["🔧 Sensor ID", "📊 Value", "📍 Location", "✅ Status"]
        
        # Set table style and alignment
        table.align = "l"  # Left align all columns
        table.padding_width = 1
        table.border = True
        table.header = True
        table.hrules = 1  # Show horizontal rules
        
        # Add rows
        for data in self.current_readings:
            sensor_id = data['sensor_id']
            value = data['value']
            unit = data['unit']
            location = data['location']
            status = data['status']
            
            # Format value based on sensor type
            if data['sensor_type'] == 'motion':
                value_str = "🚶 DETECTED" if value == 1 else "🔇 NO MOTION"
            else:
                value_str = f"{value} {unit}"
            
            # Truncate location if too long
            location_str = location[:23] + ".." if len(location) > 25 else location
            
            # Add status emoji
            status_str = "🟢 Online" if status == 'online' else "🔴 Offline"
            
            table.add_row([sensor_id, value_str, location_str, status_str])
        
        # Print the table
        print(table)
        
        # Clear readings for next cycle
        self.current_readings = []
    
    def publish_system_status(self):
        """Publish overall system status."""
        online_sensors = sum(1 for sensor in self.sensors if sensor.is_online)
        uptime_seconds = time.time() - self.start_time
        
        status_data = {
            'timestamp': datetime.now().isoformat(),
            'system': 'IoT Sensor Simulator',
            'total_sensors': len(self.sensors),
            'online_sensors': online_sensors,
            'offline_sensors': len(self.sensors) - online_sensors,
            'uptime_seconds': uptime_seconds,
            'status': 'healthy' if online_sensors > 0 else 'degraded'
        }
        
        self.client.publish(config.STATUS_TOPIC + "/system", json.dumps(status_data))
        
        # Display system status table
        self.display_system_status_table(online_sensors, len(self.sensors), uptime_seconds)
    
    def display_system_status_table(self, online_sensors, total_sensors, uptime_seconds):
        """Display system status in a beautiful table using PrettyTable."""
        # Convert uptime to readable format
        minutes, seconds = divmod(uptime_seconds, 60)
        hours, minutes = divmod(minutes, 60)
        
        if hours > 0:
            uptime_str = f"{int(hours)}h {int(minutes)}m {int(seconds)}s"
        elif minutes > 0:
            uptime_str = f"{int(minutes)}m {int(seconds)}s"
        else:
            uptime_str = f"{int(seconds)}s"
        
        # Calculate percentage
        percentage = (online_sensors / total_sensors) * 100 if total_sensors > 0 else 0
        
        print("\n" + "═" * 70)
        print("📊 SYSTEM STATUS")
        print("═" * 70)
        
        # Create status table
        status_table = PrettyTable()
        status_table.field_names = ["📊 Metric", "📈 Value", "💹 Details"]
        status_table.align = "l"
        status_table.padding_width = 1
        status_table.border = True
        
        status_table.add_row(["📡 Sensors Online", f"{online_sensors}/{total_sensors}", f"({percentage:.1f}%)"])
        status_table.add_row(["⏱️ System Uptime", uptime_str, ""])
        
        status_text = "🟢 Running" if percentage > 50 else "🟡 Degraded"
        status_table.add_row(["🔋 System Status", status_text, ""])
        
        print(status_table)
        print("═" * 70)
    
    def run_simulation(self):
        """Run the sensor simulation."""
        print("🚀 Starting IoT Sensor Simulation with PrettyTable")
        print("=" * 60)
        
        # Create MQTT client
        self.client = mqtt.Client(client_id=f"{config.CLIENT_ID}_iot_simulator")
        self.client.on_connect = self.on_connect
        self.client.on_publish = self.on_publish
        
        # Set credentials if provided
        if config.MQTT_USERNAME and config.MQTT_PASSWORD:
            self.client.username_pw_set(config.MQTT_USERNAME, config.MQTT_PASSWORD)
        
        try:
            # Connect to broker
            print(f"🔌 Connecting to broker {config.MQTT_BROKER}:{config.MQTT_PORT}...")
            self.client.connect(config.MQTT_BROKER, config.MQTT_PORT, config.KEEP_ALIVE)
            self.client.loop_start()
            
            # Wait for connection
            time.sleep(1)
            
            self.running = True
            self.start_time = time.time()
            iteration = 0
            
            print(f"🔄 Starting data generation (interval: {config.SIMULATION_INTERVAL}s)")
            print("⏹️  Press Ctrl+C to stop simulation")
            print("-" * 60)
            
            while self.running:
                iteration += 1
                
                # Generate and publish sensor data
                for sensor in self.sensors:
                    # Try to recover offline sensors
                    if not sensor.is_online and random.random() < 0.1:  # 10% chance to recover
                        sensor.recover()
                    
                    # Generate reading
                    reading = sensor.generate_reading()
                    if reading:
                        self.publish_sensor_data(reading)
                
                # Display the sensor data table
                self.display_sensor_table(iteration)
                
                # Publish system status every 10 cycles
                if iteration % 10 == 0:
                    self.publish_system_status()
                
                # Wait for next cycle
                time.sleep(config.SIMULATION_INTERVAL)
                
        except KeyboardInterrupt:
            print("\n⏹️  Stopping simulation...")
            self.running = False
            
        except Exception as e:
            print(f"❌ Error in simulation: {e}")
            
        finally:
            # Cleanup
            if self.client:
                # Send final status
                final_status = {
                    'timestamp': datetime.now().isoformat(),
                    'system': 'IoT Sensor Simulator',
                    'status': 'shutdown',
                    'message': 'Simulation stopped gracefully'
                }
                self.client.publish(config.STATUS_TOPIC + "/system", json.dumps(final_status))
                
                time.sleep(1)  # Allow final message to be sent
                self.client.disconnect()
                self.client.loop_stop()
                
            print("✨ Simulation completed!")

def main():
    """Main function to run the IoT sensor simulator."""
    simulator = IoTSensorSimulator()
    simulator.run_simulation()

if __name__ == "__main__":
    main()