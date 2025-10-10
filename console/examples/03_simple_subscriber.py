"""
Simple MQTT Subscriber Example
==============================

This example demonstrates how to:
1. Connect to an MQTT broker
2. Subscribe to topics
3. Receive and process messages
4. Handle different message formats (text, JSON)
5. Display received messages in a summary table

Run the publisher example first to generate messages, then run this to receive them.
"""

import paho.mqtt.client as mqtt
import json
import time
from datetime import datetime
from prettytable import PrettyTable
from config import config

# Global list to track received messages
received_messages = []

def on_connect(client, userdata, flags, rc):
    """Callback for when the client receives a CONNACK response from the server."""
    if rc == 0:
        print("✅ Subscriber connected successfully!")
        
        # Subscribe to multiple topics
        topics_to_subscribe = [
            (config.BASE_TOPIC + "/text", 0),
            (config.SENSOR_TOPIC, 0),
            (config.STATUS_TOPIC, 0),
            (config.BASE_TOPIC + "/#", 0)  # Wildcard subscription
        ]
        
        for topic, qos in topics_to_subscribe:
            client.subscribe(topic, qos)
            print(f"📥 Subscribed to: {topic}")
            
    else:
        print(f"❌ Failed to connect. Return code: {rc}")

def on_message(client, userdata, msg):
    """Callback for when a message is received."""
    topic = msg.topic
    payload = msg.payload.decode('utf-8')
    timestamp = datetime.now().strftime('%H:%M:%S')
    
    print(f"\n📨 Message received!")
    print(f"📍 Topic: {topic}")
    print(f"📄 Payload length: {len(payload)} bytes")
    
    # Try to parse as JSON first
    message_type = "Text"
    content_summary = payload[:50] + "..." if len(payload) > 50 else payload
    
    try:
        json_data = json.loads(payload)
        message_type = "JSON"
        print("📊 JSON Message:")
        print(json.dumps(json_data, indent=2))
        
        # Create content summary for JSON
        if "sensor_id" in json_data:
            content_summary = f"Sensor: {json_data['sensor_id']}"
        elif "client_id" in json_data:
            content_summary = f"Status: {json_data.get('status', 'Unknown')}"
        else:
            content_summary = "JSON Data"
        
        # Special handling for sensor data
        if "temperature" in json_data and "humidity" in json_data:
            print(f"🌡️  Temperature: {json_data['temperature']}°C")
            print(f"💧 Humidity: {json_data['humidity']}%")
            
    except json.JSONDecodeError:
        # If not JSON, treat as plain text
        print(f"📝 Text Message: {payload}")
    
    # Track the received message
    received_messages.append({
        'timestamp': timestamp,
        'type': message_type,
        'topic': topic,
        'content': content_summary,
        'size': f"{len(payload)} bytes"
    })
    
    print("-" * 50)

def display_received_messages_summary():
    """Display a summary table of all received messages."""
    if not received_messages:
        print("📭 No messages were received")
        return
    
    print("\n" + "=" * 80)
    print("📊 RECEIVED MESSAGES SUMMARY")
    print("=" * 80)
    
    # Create summary table
    table = PrettyTable()
    table.field_names = ["🕐 Time", "📋 Type", "📍 Topic", "📄 Content", "📏 Size"]
    table.align = "l"
    table.padding_width = 1
    
    for msg in received_messages:
        table.add_row([
            msg['timestamp'],
            msg['type'],
            msg['topic'][:25] + "..." if len(msg['topic']) > 25 else msg['topic'],
            msg['content'],
            msg['size']
        ])
    
    print(table)
    
    # Summary statistics
    total_messages = len(received_messages)
    text_messages = len([m for m in received_messages if m['type'] == 'Text'])
    json_messages = len([m for m in received_messages if m['type'] == 'JSON'])
    unique_topics = len(set([m['topic'] for m in received_messages]))
    
    stats_table = PrettyTable()
    stats_table.field_names = ["📊 Statistic", "📈 Value"]
    stats_table.align = "l"
    
    stats_table.add_row(["Total Messages Received", total_messages])
    stats_table.add_row(["Text Messages", text_messages])
    stats_table.add_row(["JSON Messages", json_messages])
    stats_table.add_row(["Unique Topics", unique_topics])
    
    print("\n📈 STATISTICS")
    print("-" * 40)
    print(stats_table)

def on_subscribe(client, userdata, mid, granted_qos):
    """Callback for when subscription is acknowledged."""
    print(f"✅ Subscription acknowledged (Message ID: {mid}, QoS: {granted_qos})")

def on_disconnect(client, userdata, rc):
    """Callback for when the client disconnects from the broker."""
    if rc == 0:
        print("👋 Subscriber disconnected gracefully")
    else:
        print(f"⚠️ Unexpected disconnection. Return code: {rc}")

def main():
    """Main function to demonstrate MQTT subscribing."""
    print("📡 Starting MQTT Subscriber Example")
    print("=" * 50)
    print("💡 This subscriber will listen for messages on multiple topics.")
    print("🚀 Run the publisher example in another terminal to see messages!")
    print("⏹️  Press Ctrl+C to stop the subscriber")
    print("=" * 50)
    
    # Create MQTT client instance
    client = mqtt.Client(client_id=f"{config.CLIENT_ID}_subscriber")
    
    # Set up callbacks
    client.on_connect = on_connect
    client.on_message = on_message
    client.on_subscribe = on_subscribe
    client.on_disconnect = on_disconnect
    
    # Set username and password if provided
    if config.MQTT_USERNAME and config.MQTT_PASSWORD:
        client.username_pw_set(config.MQTT_USERNAME, config.MQTT_PASSWORD)
    
    try:
        # Connect to the broker
        print(f"🔌 Connecting to broker {config.MQTT_BROKER}:{config.MQTT_PORT}...")
        client.connect(config.MQTT_BROKER, config.MQTT_PORT, config.KEEP_ALIVE)
        
        # Start the network loop (blocking)
        print("🔄 Starting message loop...")
        print("⏳ Waiting for messages... (Press Ctrl+C to stop)")
        client.loop_forever()
        
    except KeyboardInterrupt:
        print("\n⏹️  Stopping subscriber...")
        client.disconnect()
        
        # Display summary of received messages
        display_received_messages_summary()
        
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("✨ Subscriber example completed!")

if __name__ == "__main__":
    main()