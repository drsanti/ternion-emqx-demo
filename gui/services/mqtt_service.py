"""
MQTT Service for GUI Application
"""
import paho.mqtt.client as mqtt
import json
import threading
import time
from datetime import datetime
from typing import Callable, Dict, Any, Optional
from config.settings import config


class MQTTService:
    """MQTT service for handling broker connections and message handling"""
    
    def __init__(self):
        self.client = None
        self.is_connected = False
        self.connection_status_callback: Optional[Callable[[bool]]] = None
        self.message_callback: Optional[Callable[[str, Dict[str, Any]]]] = None
        self.log_callback: Optional[Callable[[str]]] = None
        self.subscribed_topics = set()
        
    def set_connection_status_callback(self, callback: Callable[[bool]]):
        """Set callback for connection status changes"""
        self.connection_status_callback = callback
        
    def set_message_callback(self, callback: Callable[[str, Dict[str, Any]]]):
        """Set callback for incoming messages"""
        self.message_callback = callback
        
    def set_log_callback(self, callback: Callable[[str]]):
        """Set callback for logging messages"""
        self.log_callback = callback
    
    def _log(self, message: str):
        """Log message with timestamp"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_msg = f"[{timestamp}] {message}"
        if self.log_callback:
            self.log_callback(log_msg)
        print(log_msg)
    
    def _on_connect(self, client, userdata, flags, reason_code, properties=None):
        """Callback for when client connects to broker"""
        if reason_code == 0:
            self.is_connected = True
            self._log("✅ Connected to MQTT broker")
            if self.connection_status_callback:
                self.connection_status_callback(True)
                
            # Re-subscribe to all topics
            for topic in self.subscribed_topics:
                client.subscribe(topic)
                self._log(f"🔄 Re-subscribed to {topic}")
        else:
            self.is_connected = False
            self._log(f"❌ Failed to connect to MQTT broker (code: {reason_code})")
            if self.connection_status_callback:
                self.connection_status_callback(False)
    
    def _on_disconnect(self, client, userdata, disconnect_flags, reason_code, properties=None):
        """Callback for when client disconnects from broker"""
        self.is_connected = False
        self._log("⚠️ Disconnected from MQTT broker")
        if self.connection_status_callback:
            self.connection_status_callback(False)
    
    def _on_message(self, client, userdata, msg):
        """Callback for when a message is received"""
        try:
            topic = msg.topic
            payload = json.loads(msg.payload.decode())
            self._log(f"📥 Received: {topic}")
            
            if self.message_callback:
                self.message_callback(topic, payload)
                
        except json.JSONDecodeError:
            self._log(f"❌ Invalid JSON in message from {msg.topic}")
        except Exception as e:
            self._log(f"❌ Error processing message: {str(e)}")
    
    def connect(self) -> bool:
        """Connect to MQTT broker"""
        try:
            # Use callback API version 2.0
            self.client = mqtt.Client(
                client_id=config.CLIENT_ID,
                callback_api_version=mqtt.CallbackAPIVersion.VERSION2
            )
            self.client.on_connect = self._on_connect
            self.client.on_disconnect = self._on_disconnect
            self.client.on_message = self._on_message
            
            if config.MQTT_USERNAME and config.MQTT_PASSWORD:
                self.client.username_pw_set(config.MQTT_USERNAME, config.MQTT_PASSWORD)
            
            self._log(f"🔄 Connecting to {config.MQTT_BROKER}:{config.MQTT_PORT}")
            self.client.connect(config.MQTT_BROKER, config.MQTT_PORT, config.KEEP_ALIVE)
            self.client.loop_start()
            return True
            
        except Exception as e:
            self._log(f"❌ Connection error: {str(e)}")
            return False
    
    def disconnect(self):
        """Disconnect from MQTT broker"""
        if self.client:
            self.client.loop_stop()
            self.client.disconnect()
            self.is_connected = False
            self._log("🔌 Disconnected from MQTT broker")
    
    def subscribe(self, topic: str) -> bool:
        """Subscribe to a topic"""
        if not self.is_connected:
            self._log("❌ Cannot subscribe: Not connected to broker")
            return False
            
        try:
            self.client.subscribe(topic)
            self.subscribed_topics.add(topic)
            self._log(f"📋 Subscribed to {topic}")
            return True
        except Exception as e:
            self._log(f"❌ Subscription error: {str(e)}")
            return False
    
    def unsubscribe(self, topic: str) -> bool:
        """Unsubscribe from a topic"""
        if not self.is_connected:
            return False
            
        try:
            self.client.unsubscribe(topic)
            self.subscribed_topics.discard(topic)
            self._log(f"📋❌ Unsubscribed from {topic}")
            return True
        except Exception as e:
            self._log(f"❌ Unsubscription error: {str(e)}")
            return False
    
    def publish(self, topic: str, payload: Dict[str, Any]) -> bool:
        """Publish a message to a topic"""
        if not self.is_connected:
            self._log("❌ Cannot publish: Not connected to broker")
            return False
            
        try:
            json_payload = json.dumps(payload)
            self.client.publish(topic, json_payload)
            self._log(f"📤 Published to {topic}")
            return True
        except Exception as e:
            self._log(f"❌ Publish error: {str(e)}")
            return False