"""
Simple MQTT Publisher Example
=============================

This example demonstrates how to:
1. Connect to an MQTT broker
2. Publish messages to a topic
3. Send different types of data (text, JSON)
4. Display published messages in a summary table

Run this first, then run the subscriber example to see the messages.
"""

import paho.mqtt.client as mqtt
import json
import time
from datetime import datetime
from prettytable import PrettyTable
from config import config

def on_connect(client, userdata, flags, rc):
    """Callback for when the client receives a CONNACK response from the server."""
    if rc == 0:
        print("✅ Publisher connected successfully!")
    else:
        print(f"❌ Failed to connect. Return code: {rc}")

def on_publish(client, userdata, mid):
    """Callback for when a message is published."""
    print(f"📤 Message {mid} published successfully")

# Global list to track published messages for summary
published_messages = []

def publish_text_message(client, topic, message):
    """Publish a simple text message."""
    print(f"📝 Publishing text message to '{topic}': {message}")
    result = client.publish(topic, message)
    
    # Track the message
    published_messages.append({
        'timestamp': datetime.now().strftime('%H:%M:%S'),
        'type': 'Text',
        'topic': topic,
        'content': message[:30] + "..." if len(message) > 30 else message,
        'size': f"{len(message)} bytes"
    })
    
    return result

def publish_json_message(client, topic, data):
    """Publish a JSON message."""
    json_message = json.dumps(data, indent=2)
    print(f"📊 Publishing JSON message to '{topic}':")
    print(json_message)
    result = client.publish(topic, json_message)
    
    # Track the message
    published_messages.append({
        'timestamp': datetime.now().strftime('%H:%M:%S'),
        'type': 'JSON',
        'topic': topic,
        'content': f"Sensor data: {data.get('sensor_id', 'Unknown')}",
        'size': f"{len(json_message)} bytes"
    })
    
    return result

def display_publishing_summary():
    """Display a summary table of all published messages."""
    if not published_messages:
        print("📭 No messages were published")
        return
    
    print("\n" + "=" * 80)
    print("📊 PUBLISHING SUMMARY")
    print("=" * 80)
    
    # Create summary table
    table = PrettyTable()
    table.field_names = ["🕐 Time", "📋 Type", "📍 Topic", "📄 Content", "📏 Size"]
    table.align = "l"
    table.padding_width = 1
    
    for msg in published_messages:
        table.add_row([
            msg['timestamp'],
            msg['type'],
            msg['topic'][:25] + "..." if len(msg['topic']) > 25 else msg['topic'],
            msg['content'],
            msg['size']
        ])
    
    print(table)
    
    # Summary statistics
    total_messages = len(published_messages)
    text_messages = len([m for m in published_messages if m['type'] == 'Text'])
    json_messages = len([m for m in published_messages if m['type'] == 'JSON'])
    
    stats_table = PrettyTable()
    stats_table.field_names = ["📊 Statistic", "📈 Value"]
    stats_table.align = "l"
    
    stats_table.add_row(["Total Messages Published", total_messages])
    stats_table.add_row(["Text Messages", text_messages])
    stats_table.add_row(["JSON Messages", json_messages])
    
    print("\n📈 STATISTICS")
    print("-" * 40)
    print(stats_table)

def main():
    """Main function to demonstrate MQTT publishing."""
    print("📡 Starting MQTT Publisher Example")
    print("=" * 50)
    
    # Create MQTT client instance
    client = mqtt.Client(client_id=f"{config.CLIENT_ID}_publisher")
    
    # Set up callbacks
    client.on_connect = on_connect
    client.on_publish = on_publish
    
    # Set username and password if provided
    if config.MQTT_USERNAME and config.MQTT_PASSWORD:
        client.username_pw_set(config.MQTT_USERNAME, config.MQTT_PASSWORD)
    
    try:
        # Connect to the broker
        print(f"🔌 Connecting to broker {config.MQTT_BROKER}:{config.MQTT_PORT}...")
        client.connect(config.MQTT_BROKER, config.MQTT_PORT, config.KEEP_ALIVE)
        
        # Start the network loop
        client.loop_start()
        
        # Wait a moment for connection
        time.sleep(1)
        
        # Example 1: Publish simple text messages
        print("\n📝 Example 1: Publishing text messages")
        for i in range(3):
            message = f"Hello MQTT! Message {i+1} at {datetime.now().strftime('%H:%M:%S')}"
            publish_text_message(client, config.BASE_TOPIC + "/text", message)
            time.sleep(2)
        
        # Example 2: Publish JSON sensor data
        print("\n📊 Example 2: Publishing JSON sensor data")
        for i in range(3):
            sensor_data = {
                "timestamp": datetime.now().isoformat(),
                "sensor_id": f"sensor_{i+1}",
                "temperature": 20.5 + i,
                "humidity": 65.0 + i * 2,
                "location": "Building A, Floor 1"
            }
            publish_json_message(client, config.SENSOR_TOPIC, sensor_data)
            time.sleep(2)
        
        # Example 3: Publish status message
        print("\n📢 Example 3: Publishing status message")
        status_data = {
            "timestamp": datetime.now().isoformat(),
            "client_id": config.CLIENT_ID,
            "status": "online",
            "message": "Publisher example completed successfully"
        }
        publish_json_message(client, config.STATUS_TOPIC, status_data)
        
        # Wait a moment for all messages to be sent
        time.sleep(2)
        
        # Display publishing summary
        display_publishing_summary()
        
        # Disconnect
        print("\n🔌 Disconnecting...")
        client.disconnect()
        client.loop_stop()
        
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("✨ Publisher example completed!")

if __name__ == "__main__":
    main()