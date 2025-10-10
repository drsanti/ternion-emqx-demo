"""
TERNION MQTT Client
===================

Main entry point for the MQTT client examples.
Choose from various examples to learn MQTT basics and IoT concepts.
"""

import sys
import os

# Add the current directory to Python path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def show_menu():
    """Display the main menu."""
    print("🌟 TERNION MQTT Client Examples")
    print("=" * 60)
    print("� SETUP REQUIRED: Start EMQX server first!")
    print("   Run: docker run -d --name ternion.emqx \\")
    print("        -p 1883:1883 -p 18083:18083 \\")
    print("        drsanti/emqx:latest")
    print("   Dashboard: http://localhost:18083 (admin/public)")
    print("=" * 60)
    print("�📚 Choose an example to run:")
    print()
    print("1️⃣  Basic Connection     - Connect to MQTT broker")
    print("2️⃣  Simple Publisher     - Send messages to topics")
    print("3️⃣  Simple Subscriber    - Receive messages from topics")
    print("4️⃣  IoT Sensor Simulator - Advanced multi-sensor simulation")
    print()
    print("0️⃣  Exit")
    print("=" * 60)

def run_example(choice):
    """Run the selected example."""
    examples = {
        '1': 'examples.01_basic_connection',
        '2': 'examples.02_simple_publisher',
        '3': 'examples.03_simple_subscriber',
        '4': 'examples.04_iot_sensor_simulator'
    }
    
    if choice in examples:
        try:
            module_name = examples[choice]
            print(f"🚀 Running {module_name}...")
            print()
            
            # Import and run the example
            module = __import__(module_name, fromlist=['main'])
            module.main()
            
        except ImportError as e:
            print(f"❌ Error importing example: {e}")
        except Exception as e:
            print(f"❌ Error running example: {e}")
    else:
        print("❌ Invalid choice. Please try again.")

def main():
    """Main function."""
    while True:
        try:
            show_menu()
            choice = input("Enter your choice (0-4): ").strip()
            
            if choice == '0':
                print("👋 Goodbye!")
                break
            elif choice in ['1', '2', '3', '4']:
                run_example(choice)
                input("\n⏸️  Press Enter to return to menu...")
            else:
                print("❌ Invalid choice. Please enter 0-4.")
                
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    main()