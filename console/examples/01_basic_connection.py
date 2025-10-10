"""
Basic MQTT Connection Example
=============================

This example demonstrates how to:
1. Connect to an MQTT broker
2. Handle connection callbacks
3. Disconnect gracefully
4. Display connection summary

Perfect for beginners to understand MQTT basics.
"""

import paho.mqtt.client as mqtt
import time
from datetime import datetime
from prettytable import PrettyTable
from config import config

# Connection tracking
connection_info = {}

def on_connect(client, userdata, flags, rc):
    """Callback for when the client receives a CONNACK response from the server."""
    connection_info['connect_time'] = datetime.now()
    connection_info['return_code'] = rc
    connection_info['flags'] = flags
    
    if rc == 0:
        print("✅ Connected successfully to MQTT broker!")
        print(f"📡 Broker: {config.MQTT_BROKER}:{config.MQTT_PORT}")
        print(f"🔑 Client ID: {config.CLIENT_ID}")
        connection_info['status'] = 'Success'
    else:
        print(f"❌ Failed to connect. Return code: {rc}")
        connection_info['status'] = 'Failed'

def on_disconnect(client, userdata, rc):
    """Callback for when the client disconnects from the broker."""
    connection_info['disconnect_time'] = datetime.now()
    connection_info['disconnect_code'] = rc
    
    if rc == 0:
        print("👋 Disconnected gracefully from MQTT broker")
        connection_info['disconnect_status'] = 'Graceful'
    else:
        print(f"⚠️ Unexpected disconnection. Return code: {rc}")
        connection_info['disconnect_status'] = 'Unexpected'

def display_connection_summary():
    """Display a summary of the connection session."""
    if not connection_info:
        print("📭 No connection information available")
        return
    
    print("\n" + "=" * 60)
    print("📊 CONNECTION SUMMARY")
    print("=" * 60)
    
    # Create connection details table
    table = PrettyTable()
    table.field_names = ["🔧 Parameter", "📊 Value"]
    table.align = "l"
    table.padding_width = 1
    
    table.add_row(["🏠 Broker", f"{config.MQTT_BROKER}:{config.MQTT_PORT}"])
    table.add_row(["🔑 Client ID", config.CLIENT_ID])
    table.add_row(["📅 Connect Time", connection_info.get('connect_time', 'N/A').strftime('%H:%M:%S') if connection_info.get('connect_time') else 'N/A'])
    table.add_row(["📅 Disconnect Time", connection_info.get('disconnect_time', 'N/A').strftime('%H:%M:%S') if connection_info.get('disconnect_time') else 'N/A'])
    table.add_row(["✅ Connection Status", connection_info.get('status', 'Unknown')])
    table.add_row(["🔌 Disconnect Status", connection_info.get('disconnect_status', 'Unknown')])
    table.add_row(["🔢 Return Code", connection_info.get('return_code', 'N/A')])
    
    # Calculate session duration
    if connection_info.get('connect_time') and connection_info.get('disconnect_time'):
        duration = connection_info['disconnect_time'] - connection_info['connect_time']
        duration_str = f"{duration.total_seconds():.2f} seconds"
    else:
        duration_str = "Unknown"
    
    table.add_row(["⏱️ Session Duration", duration_str])
    
    print(table)
    
    # Authentication info
    if config.MQTT_USERNAME:
        print(f"\n🔐 Authentication: Enabled (User: {config.MQTT_USERNAME})")
    else:
        print("\n🔓 Authentication: Disabled")
    
    print("=" * 60)

def main():
    """Main function to demonstrate basic MQTT connection."""
    print("🚀 Starting Basic MQTT Connection Example")
    print("=" * 50)
    
    # Create MQTT client instance
    client = mqtt.Client(client_id=config.CLIENT_ID)
    
    # Set up callbacks
    client.on_connect = on_connect
    client.on_disconnect = on_disconnect
    
    # Set username and password if provided
    if config.MQTT_USERNAME and config.MQTT_PASSWORD:
        client.username_pw_set(config.MQTT_USERNAME, config.MQTT_PASSWORD)
        print(f"🔐 Using authentication for user: {config.MQTT_USERNAME}")
    
    try:
        # Connect to the broker
        print(f"🔌 Connecting to broker {config.MQTT_BROKER}:{config.MQTT_PORT}...")
        client.connect(config.MQTT_BROKER, config.MQTT_PORT, config.KEEP_ALIVE)
        
        # Start the network loop
        client.loop_start()
        
        # Keep the connection alive for 10 seconds
        print("⏰ Keeping connection alive for 10 seconds...")
        time.sleep(10)
        
        # Disconnect
        print("🔌 Disconnecting...")
        client.disconnect()
        
        # Stop the network loop
        client.loop_stop()
        
        # Wait a moment for disconnect callback
        time.sleep(1)
        
        # Display connection summary
        display_connection_summary()
        
    except Exception as e:
        print(f"❌ Error: {e}")
        connection_info['status'] = 'Error'
        connection_info['error'] = str(e)
    
    print("✨ Example completed!")

if __name__ == "__main__":
    main()