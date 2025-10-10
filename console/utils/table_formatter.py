"""
Table Formatting Utilities
==========================

Provides functions for formatting and displaying tabular data in a clean,
readable format using the prettytable library.
"""

from prettytable import PrettyTable
from datetime import datetime


def format_sensor_table(sensor_data_list, cycle_num=None, show_timestamp=True):
    """
    Format sensor data into a clean table.
    
    Args:
        sensor_data_list: List of sensor data dictionaries
        cycle_num: Optional cycle number to display
        show_timestamp: Whether to show timestamp in header
        
    Returns:
        str: Formatted table as string
    """
    if not sensor_data_list:
        return "📭 No sensor data available"
    
    # Prepare table headers
    headers = ["🔧 Sensor ID", "📊 Value", "📍 Location", "✅ Status"]
    
    # Prepare table rows
    rows = []
    for data in sensor_data_list:
        sensor_id = data.get('sensor_id', 'Unknown')
        value = data.get('value', 'N/A')
        unit = data.get('unit', '')
        location = data.get('location', 'Unknown')
        status = data.get('status', 'Unknown')
        
        # Format value based on sensor type
        if data.get('sensor_type') == 'motion':
            value_str = "🚶 DETECTED" if value == 1 else "🔇 NO MOTION"
        else:
            value_str = f"{value} {unit}"
        
        # Add status emoji
        status_str = "🟢 Online" if status == 'online' else "🔴 Offline"
        
        rows.append([sensor_id, value_str, location, status_str])
    
    # Create table
    table = tabulate(rows, headers=headers, tablefmt="grid", stralign="left")
    
    # Add header if cycle number provided
    if cycle_num is not None:
        timestamp = datetime.now().strftime("%H:%M:%S") if show_timestamp else ""
        header = f"\n🔄 Cycle {cycle_num}"
        if timestamp:
            header += f" | {timestamp}"
        header += " | Reading sensors...\n"
        table = header + table
    
    return table


def format_system_status_table(online_sensors, total_sensors, uptime_seconds):
    """
    Format system status into a table.
    
    Args:
        online_sensors: Number of online sensors
        total_sensors: Total number of sensors
        uptime_seconds: System uptime in seconds
        
    Returns:
        str: Formatted status table
    """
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
    
    # Prepare status data
    status_data = [
        ["📡 Sensors Online", f"{online_sensors}/{total_sensors}", f"({percentage:.1f}%)"],
        ["⏱️ System Uptime", uptime_str, ""],
        ["🔋 System Status", "🟢 Running" if percentage > 50 else "🟡 Degraded", ""]
    ]
    
    headers = ["📊 Metric", "📈 Value", "💹 Details"]
    
    return "\n" + tabulate(status_data, headers=headers, tablefmt="grid", stralign="left")


def format_simple_table(data, headers, title=None):
    """
    Format simple data into a table.
    
    Args:
        data: List of lists/tuples for table rows
        headers: List of column headers
        title: Optional title for the table
        
    Returns:
        str: Formatted table as string
    """
    table = tabulate(data, headers=headers, tablefmt="grid", stralign="left")
    
    if title:
        title_line = f"\n📋 {title}\n"
        table = title_line + table
    
    return table