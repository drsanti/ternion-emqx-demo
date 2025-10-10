"""
MQTT Client GUI using Flet
"""
import flet as ft
import json
import threading
import time
from datetime import datetime
from typing import Dict, Any, List
from collections import deque

from config.settings import config
from services.mqtt_service import MQTTService


class MQTTClientGUI:
    """Main GUI application for MQTT client"""
    
    def __init__(self, page: ft.Page):
        self.page = page
        self.mqtt_service = MQTTService()
        
        # Data storage
        self.messages: deque = deque(maxlen=config.MAX_LOG_ENTRIES)
        self.sensor_data: Dict[str, Any] = {}
        self.logs: deque = deque(maxlen=config.MAX_LOG_ENTRIES)
        
        # UI Components
        self.connection_status = ft.Text(
            "🔴 Disconnected", 
            color=ft.Colors.RED_400,
            size=16,
            weight=ft.FontWeight.W_500
        )
        self.broker_input = ft.TextField(
            label="Broker Address",
            value=config.MQTT_BROKER,
            width=200,
            text_size=14,
            label_style=ft.TextStyle(size=12),
            border_radius=8,
            filled=True,
            bgcolor=ft.Colors.WHITE
        )
        self.port_input = ft.TextField(
            label="Port",
            value=str(config.MQTT_PORT),
            width=100,
            text_size=14,
            label_style=ft.TextStyle(size=12),
            border_radius=8,
            filled=True,
            bgcolor=ft.Colors.WHITE
        )
        self.username_input = ft.TextField(
            label="Username",
            value=config.MQTT_USERNAME,
            width=150,
            text_size=14,
            label_style=ft.TextStyle(size=12),
            border_radius=8,
            filled=True,
            bgcolor=ft.Colors.WHITE
        )
        self.password_input = ft.TextField(
            label="Password",
            value=config.MQTT_PASSWORD,
            password=True,
            width=150,
            text_size=14,
            label_style=ft.TextStyle(size=12),
            border_radius=8,
            filled=True,
            bgcolor=ft.Colors.WHITE
        )
        
        self.connect_button = ft.ElevatedButton(
            "Connect",
            on_click=self.toggle_connection,
            style=ft.ButtonStyle(
                bgcolor=ft.Colors.INDIGO_600,
                color=ft.Colors.WHITE,
                text_style=ft.TextStyle(size=14, weight=ft.FontWeight.W_600),
                shape=ft.RoundedRectangleBorder(radius=8),
                elevation=2,
                padding=ft.padding.symmetric(horizontal=24, vertical=12)
            ),
            height=45,
            width=120
        )
        
        # Topic subscription
        self.topic_input = ft.TextField(
            label="MQTT Topic Pattern",
            value=config.SENSOR_TOPIC + "/+/+",  # Subscribe to all sensor types and IDs: ternion/sensors/data/+/+
            expand=True,
            text_size=14,
            label_style=ft.TextStyle(size=12),
            border_radius=8,
            filled=True,
            bgcolor=ft.Colors.GREY_50
        )
        self.subscribe_button = ft.ElevatedButton(
            "Subscribe",
            on_click=self.subscribe_topic,
            disabled=True,
            style=ft.ButtonStyle(
                bgcolor=ft.Colors.INDIGO_600,
                color=ft.Colors.WHITE,
                text_style=ft.TextStyle(size=14, weight=ft.FontWeight.W_600),
                shape=ft.RoundedRectangleBorder(radius=8),
                elevation=2,
                padding=ft.padding.symmetric(horizontal=24, vertical=12)
            ),
            height=45,
            width=120
        )
        
        # Publishing
        self.publish_topic_input = ft.TextField(
            label="Target Topic",
            value=config.CONTROL_TOPIC,
            expand=True,
            text_size=14,
            label_style=ft.TextStyle(size=12),
            border_radius=8,
            filled=True,
            bgcolor=ft.Colors.GREY_50
        )
        self.publish_message_input = ft.TextField(
            label="JSON Message Payload",
            value='{"command": "status"}',
            expand=True,
            multiline=True,
            max_lines=3,
            text_size=14,
            label_style=ft.TextStyle(size=12),
            border_radius=8,
            filled=True,
            bgcolor=ft.Colors.GREY_50
        )
        self.publish_button = ft.ElevatedButton(
            "Publish",
            on_click=self.publish_message,
            disabled=True,
            style=ft.ButtonStyle(
                bgcolor=ft.Colors.ORANGE_600,
                color=ft.Colors.WHITE,
                text_style=ft.TextStyle(size=14, weight=ft.FontWeight.W_600),
                shape=ft.RoundedRectangleBorder(radius=8),
                elevation=2,
                padding=ft.padding.symmetric(horizontal=24, vertical=12)
            ),
            height=45,
            width=120
        )
        
        # Data display
        self.sensor_data_list = ft.ListView(
            height=400,
            spacing=12,
            padding=ft.padding.all(0)
        )
        
        # Sensor statistics - Professional metrics card
        self.total_sensors_text = ft.Text("Total Sensors: 0", size=16, weight=ft.FontWeight.W_500)
        self.online_sensors_text = ft.Text("Online: 0", size=14, color=ft.Colors.GREY_600)
        self.last_update_text = ft.Text("Last Update: Never", size=14, color=ft.Colors.GREY_600)
        
        self.sensor_stats = ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Icon(ft.Icons.ANALYTICS, color=ft.Colors.BLUE_600, size=24),
                    ft.Text("System Metrics", size=18, weight=ft.FontWeight.W_600, color=ft.Colors.GREY_800)
                ], spacing=12),
                ft.Container(height=15),
                ft.Row([
                    ft.Column([
                        self.total_sensors_text,
                        self.online_sensors_text,
                    ], spacing=5),
                    ft.Container(expand=True),
                    ft.Column([
                        self.last_update_text,
                    ], spacing=5, horizontal_alignment=ft.CrossAxisAlignment.END)
                ])
            ]),
            padding=ft.padding.all(25),
            bgcolor=ft.Colors.WHITE,
            border_radius=12,
            border=ft.border.all(1, ft.Colors.GREY_200),
            shadow=ft.BoxShadow(
                spread_radius=0,
                blur_radius=4,
                color=ft.Colors.BLACK12,
                offset=ft.Offset(0, 2)
            )
        )
        
        self.logs_list = ft.ListView(
            height=150,
            spacing=2,
            padding=ft.padding.all(10)
        )
        
        # Set up callbacks
        self.mqtt_service.set_connection_status_callback(self.on_connection_status_changed)
        self.mqtt_service.set_message_callback(self.on_message_received)
        self.mqtt_service.set_log_callback(self.on_log_message)
        
        self.setup_ui()
    
    def setup_ui(self):
        """Set up the user interface"""
        self.page.title = "TERNION MQTT Client"
        self.page.window_width = 1600
        self.page.window_height = 1000
        self.page.theme_mode = ft.ThemeMode.LIGHT
        
        # Professional theme configuration
        self.page.theme = ft.Theme(
            color_scheme_seed=ft.Colors.INDIGO,
            use_material3=True,
            visual_density=ft.VisualDensity.STANDARD
        )
        
        # Professional spacing and padding
        self.page.padding = 30
        self.page.spacing = 0  # We'll control spacing manually
        self.page.scroll = ft.ScrollMode.ADAPTIVE
        
        # Connection section - Professional settings bar
        connection_section = ft.Container(
            content=ft.Row([
                ft.Text("Connection Settings", size=16, weight=ft.FontWeight.W_500, color=ft.Colors.GREY_700),
                ft.Container(width=30),  # Spacer
                self.broker_input,
                self.port_input,
                self.username_input,
                self.password_input
            ], spacing=20, alignment=ft.MainAxisAlignment.START),
            padding=ft.padding.symmetric(horizontal=25, vertical=20),
            bgcolor=ft.Colors.GREY_50,
            border_radius=12,
            border=ft.border.all(1, ft.Colors.GREY_200),
            margin=ft.margin.only(bottom=30)
        )
        
        # Subscription section - Professional card
        subscription_section = ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Icon(ft.Icons.SUBSCRIPTIONS, color=ft.Colors.INDIGO_600, size=24),
                    ft.Text("Topic Subscription", size=18, weight=ft.FontWeight.W_600, color=ft.Colors.GREY_800)
                ], spacing=12),
                ft.Container(height=15),
                ft.Column([
                    self.topic_input,
                    ft.Container(height=15),
                    ft.Row([
                        ft.Container(expand=True),
                        self.subscribe_button
                    ])
                ])
            ]),
            padding=ft.padding.all(25),
            bgcolor=ft.Colors.WHITE,
            border_radius=12,
            border=ft.border.all(1, ft.Colors.GREY_200),
            shadow=ft.BoxShadow(
                spread_radius=0,
                blur_radius=4,
                color=ft.Colors.BLACK12,
                offset=ft.Offset(0, 2)
            )
        )
        
        # Publishing section - Professional card
        publishing_section = ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Icon(ft.Icons.PUBLISH, color=ft.Colors.ORANGE_600, size=24),
                    ft.Text("Message Publishing", size=18, weight=ft.FontWeight.W_600, color=ft.Colors.GREY_800)
                ], spacing=12),
                ft.Container(height=15),
                ft.Column([
                    self.publish_topic_input,
                    ft.Container(height=15),
                    self.publish_message_input,
                    ft.Container(height=15),
                    ft.Row([
                        ft.Container(expand=True),
                        self.publish_button
                    ])
                ])
            ]),
            padding=ft.padding.all(25),
            bgcolor=ft.Colors.WHITE,
            border_radius=12,
            border=ft.border.all(1, ft.Colors.GREY_200),
            shadow=ft.BoxShadow(
                spread_radius=0,
                blur_radius=4,
                color=ft.Colors.BLACK12,
                offset=ft.Offset(0, 2)
            )
        )
        
        # Data display section - Professional dashboard
        data_section = ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Icon(ft.Icons.SENSORS, color=ft.Colors.GREEN_600, size=24),
                    ft.Text("Live Sensor Data", size=18, weight=ft.FontWeight.W_600, color=ft.Colors.GREY_800),
                    ft.Container(expand=True),
                    ft.Container(
                        content=ft.Text("🟢 LIVE", size=12, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                        padding=ft.padding.symmetric(horizontal=8, vertical=4),
                        bgcolor=ft.Colors.GREEN_500,
                        border_radius=12
                    )
                ], spacing=12),
                ft.Container(height=15),
                self.sensor_data_list
            ]),
            padding=ft.padding.all(25),
            bgcolor=ft.Colors.WHITE,
            border_radius=12,
            border=ft.border.all(1, ft.Colors.GREY_200),
            shadow=ft.BoxShadow(
                spread_radius=0,
                blur_radius=4,
                color=ft.Colors.BLACK12,
                offset=ft.Offset(0, 2)
            )
        )
        
        # Statistics section
        stats_section = self.sensor_stats
        
        # Logs section - Professional activity log
        logs_section = ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Icon(ft.Icons.HISTORY, color=ft.Colors.PURPLE_600, size=24),
                    ft.Text("System Activity", size=18, weight=ft.FontWeight.W_600, color=ft.Colors.GREY_800),
                    ft.Container(expand=True),
                    ft.IconButton(
                        icon=ft.Icons.CLEAR_ALL,
                        tooltip="Clear logs",
                        icon_size=20,
                        on_click=lambda _: self.clear_logs()
                    )
                ], spacing=12),
                ft.Container(height=15),
                self.logs_list
            ]),
            padding=ft.padding.all(25),
            bgcolor=ft.Colors.WHITE,
            border_radius=12,
            border=ft.border.all(1, ft.Colors.GREY_200),
            shadow=ft.BoxShadow(
                spread_radius=0,
                blur_radius=4,
                color=ft.Colors.BLACK12,
                offset=ft.Offset(0, 2)
            )
        )
        
        # Layout - Professional responsive design
        self.page.add(
            ft.Column([
                # Header section with title and connection
                ft.Container(
                    content=ft.Row([
                        ft.Text(
                            "TERNION MQTT Client",
                            size=28,
                            weight=ft.FontWeight.BOLD,
                            color=ft.Colors.INDIGO_800
                        ),
                        ft.Container(expand=True),  # Spacer
                        ft.Row([
                            self.connection_status,
                            self.connect_button
                        ], spacing=20)
                    ]),
                    padding=ft.padding.all(25),
                    margin=ft.margin.only(bottom=30)
                ),
                
                # Connection settings bar
                connection_section,
                
                # Main content area - responsive grid
                ft.Container(
                    content=ft.ResponsiveRow([
                        # Left panel - Controls (responsive)
                        ft.Column([
                            subscription_section,
                            ft.Container(height=20),  # Spacer
                            publishing_section
                        ], col={"sm": 12, "md": 5, "lg": 4}),
                        
                        # Right panel - Data display (responsive)
                        ft.Column([
                            data_section,
                            ft.Container(height=20),  # Spacer
                            stats_section
                        ], col={"sm": 12, "md": 7, "lg": 8})
                    ], spacing=30),
                    margin=ft.margin.only(bottom=30)
                ),
                
                # Bottom section - Logs (full width)
                logs_section
                
            ], spacing=0, scroll=ft.ScrollMode.ADAPTIVE)
        )
    
    def toggle_connection(self, e):
        """Toggle MQTT connection"""
        if not self.mqtt_service.is_connected:
            # Update config with current values
            config.MQTT_BROKER = self.broker_input.value
            config.MQTT_PORT = int(self.port_input.value)
            config.MQTT_USERNAME = self.username_input.value
            config.MQTT_PASSWORD = self.password_input.value
            
            success = self.mqtt_service.connect()
            if success:
                self.connect_button.text = "Disconnect"
                self.connect_button.style.bgcolor = ft.Colors.RED_600
        else:
            self.mqtt_service.disconnect()
            self.connect_button.text = "Connect"
            self.connect_button.style.bgcolor = ft.Colors.INDIGO_600
        
        self.page.update()
    
    def subscribe_topic(self, e):
        """Subscribe to a topic"""
        topic = self.topic_input.value.strip()
        if topic:
            self.mqtt_service.subscribe(topic)
    
    def publish_message(self, e):
        """Publish a message"""
        topic = self.publish_topic_input.value.strip()
        message_text = self.publish_message_input.value.strip()
        
        if not topic or not message_text:
            self.on_log_message("❌ Topic and message are required")
            return
        
        try:
            message = json.loads(message_text)
            self.mqtt_service.publish(topic, message)
        except json.JSONDecodeError:
            self.on_log_message("❌ Invalid JSON message format")
    
    def on_connection_status_changed(self, connected: bool):
        """Handle connection status change"""
        def update_ui():
            if connected:
                self.connection_status.value = "🟢 Connected"
                self.connection_status.color = ft.Colors.GREEN_400
                self.subscribe_button.disabled = False
                self.publish_button.disabled = False
                self.connect_button.text = "Disconnect"
                self.connect_button.style.bgcolor = ft.Colors.RED_600
            else:
                self.connection_status.value = "🔴 Disconnected"
                self.connection_status.color = ft.Colors.RED_400
                self.subscribe_button.disabled = True
                self.publish_button.disabled = True
                self.connect_button.text = "Connect"
                self.connect_button.style.bgcolor = ft.Colors.INDIGO_600
            
            self.page.update()
        
        # Schedule UI update on main thread
        self.page.run_thread(update_ui)
    
    def on_message_received(self, topic: str, payload: Dict[str, Any]):
        """Handle received MQTT message"""
        def update_ui():
            # Parse sensor data from topic structure: ternion/sensors/data/temperature/TEMP_001
            topic_parts = topic.split('/')
            
            if len(topic_parts) >= 5 and topic_parts[0] == 'ternion' and topic_parts[1] == 'sensors' and topic_parts[2] == 'data':
                sensor_type = topic_parts[3]
                sensor_id = topic_parts[4]
                
                # Store sensor data with unique key
                sensor_key = f"{sensor_type}_{sensor_id}"
                self.sensor_data[sensor_key] = {
                    'topic': topic,
                    'sensor_id': sensor_id,
                    'sensor_type': sensor_type,
                    'timestamp': payload.get('timestamp', ''),
                    'value': payload.get('value', ''),
                    'unit': payload.get('unit', ''),
                    'location': payload.get('location', ''),
                    'status': payload.get('status', 'unknown')
                }
                self.update_sensor_display()
            
            # Add to messages log
            timestamp = datetime.now().strftime("%H:%M:%S")
            message_display = f"[{timestamp}] {topic}: {json.dumps(payload, indent=2)}"
            self.messages.append(message_display)
        
        self.page.run_thread(update_ui)
    
    def on_log_message(self, message: str):
        """Handle log message"""
        def update_ui():
            self.logs.append(message)
            self.update_logs_display()
        
        self.page.run_thread(update_ui)
    
    def update_sensor_display(self):
        """Update sensor data display"""
        self.sensor_data_list.controls.clear()
        
        if not self.sensor_data:
            self.sensor_data_list.controls.append(
                ft.Container(
                    content=ft.Row([
                        ft.Icon(ft.Icons.INBOX, color=ft.Colors.GREY_400, size=20),
                        ft.Text(" No sensor data received yet", size=16, color=ft.Colors.ON_SURFACE_VARIANT)
                    ]),
                    alignment=ft.alignment.center,
                    padding=20
                )
            )
        else:
            # Add header
            header = ft.Row([
                ft.Icon(ft.Icons.SENSORS, color=ft.Colors.PRIMARY, size=20),
                ft.Text(" Active Sensors", size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.PRIMARY)
            ])
            self.sensor_data_list.controls.append(header)
            self.sensor_data_list.controls.append(ft.Divider(height=2))
            
            # Sort sensors by type and ID
            sorted_sensors = sorted(self.sensor_data.items(), key=lambda x: (x[1]['sensor_type'], x[1]['sensor_id']))
            
            for sensor_key, sensor_info in sorted_sensors:
                # Format timestamp
                timestamp = sensor_info.get('timestamp', '')
                if timestamp:
                    try:
                        dt = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
                        time_str = dt.strftime("%H:%M:%S")
                    except:
                        time_str = timestamp[:8]  # fallback
                else:
                    time_str = "N/A"
                
                # Format value based on sensor type
                value = sensor_info.get('value', 'N/A')
                unit = sensor_info.get('unit', '')
                sensor_type = sensor_info.get('sensor_type', '')
                
                if sensor_type == 'motion':
                    value_str = "DETECTED" if value == 1 else "NO MOTION"
                    value_color = ft.Colors.GREEN_400 if value == 1 else ft.Colors.GREY_400
                    value_icon = ft.Icons.DIRECTIONS_WALK if value == 1 else ft.Icons.DO_NOT_DISTURB_ON
                else:
                    value_str = f"{value} {unit}" if unit else str(value)
                    value_color = ft.Colors.BLUE_400
                    value_icon = ft.Icons.ANALYTICS
                
                # Status indicator
                status = sensor_info.get('status', 'unknown')
                status_icon = ft.Icons.CIRCLE if status == 'online' else ft.Icons.ERROR
                status_color = ft.Colors.GREEN_400 if status == 'online' else ft.Colors.RED_400
                
                # Create modern sensor card
                sensor_card = ft.Card(
                    content=ft.Container(
                        content=ft.Row([
                            # Left side - sensor info
                            ft.Column([
                                ft.Row([
                                    ft.Icon(status_icon, color=status_color, size=16),
                                    ft.Text(f"{sensor_info.get('sensor_id', 'Unknown')}", 
                                            size=16, weight=ft.FontWeight.BOLD, color=ft.Colors.ON_SURFACE),
                                    ft.Text(f"[{time_str}]", size=12, color=ft.Colors.ON_SURFACE_VARIANT)
                                ], spacing=8),
                                ft.Row([
                                    ft.Icon(ft.Icons.LOCATION_ON, color=ft.Colors.GREY_400, size=16),
                                    ft.Text(f"{sensor_info.get('location', 'Unknown location')}", 
                                           size=13, color=ft.Colors.ON_SURFACE_VARIANT)
                                ], spacing=4)
                            ], expand=True),
                            # Right side - value
                            ft.Container(
                                content=ft.Row([
                                    ft.Icon(value_icon, color=value_color, size=16),
                                    ft.Text(f" {value_str}", size=15, weight=ft.FontWeight.W_500, color=value_color)
                                ]),
                                alignment=ft.alignment.center_right,
                                padding=ft.padding.only(right=10)
                            )
                        ]),
                        padding=15,
                        bgcolor=ft.Colors.SURFACE,
                        border_radius=10,
                        border=ft.border.all(1, ft.Colors.OUTLINE_VARIANT)
                    ),
                    elevation=2,
                    margin=ft.margin.only(bottom=8)
                )
                
                self.sensor_data_list.controls.append(sensor_card)
        
        # Update statistics
        self.update_sensor_statistics()
        
        self.page.update()
    
    def update_sensor_statistics(self):
        """Update sensor statistics display"""
        total_sensors = len(self.sensor_data)
        online_sensors = sum(1 for sensor in self.sensor_data.values() 
                           if sensor.get('status') == 'online')
        
        # Get latest timestamp
        latest_time = "Never"
        if self.sensor_data:
            timestamps = [sensor.get('timestamp', '') for sensor in self.sensor_data.values()]
            valid_timestamps = [ts for ts in timestamps if ts]
            if valid_timestamps:
                try:
                    latest_dt = max(datetime.fromisoformat(ts.replace('Z', '+00:00')) 
                                  for ts in valid_timestamps)
                    latest_time = latest_dt.strftime("%H:%M:%S")
                except:
                    latest_time = "Unknown"
        
        # Update statistics using direct references
        self.total_sensors_text.value = f"Total Sensors: {total_sensors}"
        self.online_sensors_text.value = f"Online: {online_sensors} | Offline: {total_sensors - online_sensors}"
        self.last_update_text.value = f"Last Update: {latest_time}"
    
    def update_logs_display(self):
        """Update logs display"""
        self.logs_list.controls.clear()
        
        # Show most recent logs at the top
        for log in reversed(list(self.logs)):
            # Color code different types of logs
            if "✅" in log:
                color = ft.Colors.GREEN_400
            elif "❌" in log:
                color = ft.Colors.RED_400
            elif "⚠️" in log:
                color = ft.Colors.ORANGE_400
            elif "📥" in log:
                color = ft.Colors.BLUE_400
            else:
                color = ft.Colors.ON_SURFACE_VARIANT
            
            self.logs_list.controls.append(
                ft.Text(log, size=13, color=color, font_family="monospace")
            )
        
        self.page.update()
    
    def clear_logs(self):
        """Clear all log messages"""
        self.logs.clear()
        self.update_logs_display()


def main(page: ft.Page):
    """Main application entry point"""
    app = MQTTClientGUI(page)


if __name__ == "__main__":
    ft.app(target=main)