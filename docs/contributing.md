# 🤝 Contributing Guide

## Welcome Contributors!

We welcome contributions from developers of all skill levels. This guide will help you get started with contributing to the TERNION MQTT Demo project.

## Getting Started

### 1. Fork and Clone

```bash
# Fork the repository on GitHub
# Then clone your fork
git clone https://github.com/yourusername/ternion-emqx-demo.git
cd ternion-emqx-demo
```

### 2. Development Setup

```bash
# Create development environment
python -m venv dev_env
source dev_env/bin/activate  # Linux/macOS
# or
dev_env\Scripts\activate  # Windows

# Install development dependencies
pip install -r console/requirements.txt
pip install -r gui/requirements.txt

# Install development tools
pip install black flake8 pytest
```

### 3. Create Feature Branch

```bash
git checkout -b feature/amazing-feature
# or
git checkout -b bugfix/fix-connection-issue
# or
git checkout -b docs/improve-readme
```

## Development Guidelines

### Code Style

#### Python Code Formatting

```bash
# Use Black for code formatting
black console/ gui/ --line-length 88

# Check code style with flake8
flake8 console/ gui/ --max-line-length 88
```

#### Import Organization

```python
# Standard library imports
import os
import sys
import json
from datetime import datetime

# Third-party imports
import paho.mqtt.client as mqtt
import flet as ft
from dotenv import load_dotenv

# Local application imports
from config import settings
from services.mqtt_service import MQTTService
```

#### Documentation

```python
def publish_sensor_data(client, sensor_id, value, unit):
    """
    Publish sensor data to MQTT topic.

    Args:
        client (mqtt.Client): MQTT client instance
        sensor_id (str): Unique sensor identifier
        value (float): Sensor reading value
        unit (str): Unit of measurement

    Returns:
        bool: True if published successfully, False otherwise

    Raises:
        ConnectionError: If MQTT client is not connected
    """
    pass
```

### Project Structure

#### Adding New Console Examples

```bash
console/examples/
├── 01_basic_connection.py
├── 02_simple_publisher.py
├── 03_simple_subscriber.py
├── 04_iot_sensor_simulator.py
└── 05_your_new_example.py  # Follow naming convention
```

#### Adding GUI Components

```bash
gui/components/
├── __init__.py
├── sensor_card.py
├── connection_panel.py
└── your_component.py  # Add new UI components here
```

#### Configuration Changes

```python
# Add new settings to config/settings.py
class Config:
    # Existing settings...

    # New feature settings
    NEW_FEATURE_ENABLED = os.getenv('NEW_FEATURE_ENABLED', 'false').lower() == 'true'
    NEW_FEATURE_PARAM = os.getenv('NEW_FEATURE_PARAM', 'default_value')
```

## Contribution Types

### 🐛 Bug Fixes

#### Before Submitting

1. Check if the bug is already reported in Issues
2. Test with the latest code
3. Identify minimal reproduction steps

#### Bug Fix Process

```bash
# Create bug fix branch
git checkout -b bugfix/connection-timeout-issue

# Make your changes
# Test thoroughly
python -m pytest tests/

# Commit with clear message
git commit -m "Fix connection timeout in MQTT service

- Increase connection timeout to 30 seconds
- Add retry logic for failed connections
- Update error handling for timeout scenarios

Fixes #123"
```

### ✨ New Features

#### Feature Development

```bash
# Plan your feature
# - Update documentation first
# - Write tests
# - Implement feature
# - Update examples if needed

# Example: Adding new sensor type
# 1. Update console/examples/04_iot_sensor_simulator.py
# 2. Add sensor logic
# 3. Update GUI to handle new sensor
# 4. Add documentation
# 5. Write tests
```

#### Feature Template

```python
# New sensor type example
def generate_co2_sensor_data(sensor_id, timestamp):
    """
    Generate CO2 sensor data with realistic patterns.

    CO2 levels vary based on:
    - Time of day (lower at night)
    - Day of week (higher on weekdays)
    - Room occupancy simulation
    """
    base_co2 = 400  # Outdoor baseline
    # Add your logic here
    return {
        "sensor_id": sensor_id,
        "sensor_type": "co2",
        "value": co2_level,
        "unit": "ppm",
        "timestamp": timestamp,
        "status": "online"
    }
```

### 📚 Documentation

#### Documentation Structure

```bash
docs/
├── quick-start.md
├── examples.md
├── configuration.md
├── troubleshooting.md
├── contributing.md  # This file
└── api-reference.md  # Add API docs here
```

#### Documentation Guidelines

- Use clear, concise language
- Include code examples
- Add screenshots for GUI features
- Update table of contents
- Test all commands and examples

### 🧪 Testing

#### Test Structure

```bash
tests/
├── __init__.py
├── test_mqtt_service.py
├── test_sensor_simulation.py
├── test_configuration.py
└── test_gui_components.py
```

#### Writing Tests

```python
import pytest
from unittest.mock import Mock, patch
from services.mqtt_service import MQTTService

def test_mqtt_connection():
    """Test MQTT service connection."""
    service = MQTTService()

    # Mock the MQTT client
    with patch('paho.mqtt.client.Client') as mock_client:
        mock_client.return_value.connect.return_value = 0

        result = service.connect('localhost', 1883)

        assert result is True
        mock_client.return_value.connect.assert_called_once()

def test_sensor_data_format():
    """Test sensor data generation format."""
    from examples.sensor_utils import generate_temperature_data

    data = generate_temperature_data('TEMP_001', '2025-10-10T10:00:00Z')

    required_fields = ['sensor_id', 'sensor_type', 'value', 'unit', 'timestamp']
    for field in required_fields:
        assert field in data

    assert data['sensor_type'] == 'temperature'
    assert isinstance(data['value'], (int, float))
```

#### Running Tests

```bash
# Run all tests
python -m pytest tests/

# Run specific test file
python -m pytest tests/test_mqtt_service.py

# Run with coverage
pip install pytest-cov
python -m pytest --cov=services tests/
```

## Commit Guidelines

### Commit Message Format

```
<type>(<scope>): <description>

<body>

<footer>
```

### Types

- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

### Examples

```bash
# Good commit messages
git commit -m "feat(gui): add real-time chart component

- Implement live data visualization
- Add configurable time ranges
- Support multiple sensor types
- Include zoom and pan functionality

Closes #45"

git commit -m "fix(mqtt): handle connection timeouts gracefully

- Add 30-second timeout for connections
- Implement exponential backoff retry
- Update error messages for clarity

Fixes #67"

git commit -m "docs(examples): add CO2 sensor simulation guide

- Document new sensor type implementation
- Include configuration examples
- Add troubleshooting section"
```

## Pull Request Process

### 1. Before Submitting

#### Checklist

- [ ] Code follows project style guidelines
- [ ] Tests pass locally
- [ ] Documentation updated if needed
- [ ] Examples tested and working
- [ ] CHANGELOG.md updated
- [ ] No sensitive information committed

#### Self Review

```bash
# Review your changes
git diff main...your-branch

# Check for common issues
grep -r "TODO\|FIXME\|XXX" your-files
grep -r "print(" your-files  # Remove debug prints
```

### 2. Create Pull Request

#### Title Format

```
[Type] Brief description

Examples:
[Feature] Add CO2 sensor simulation
[Bug Fix] Resolve MQTT connection timeout
[Docs] Update troubleshooting guide
```

#### Description Template

```markdown
## Description

Brief description of changes

## Type of Change

- [ ] Bug fix (non-breaking change that fixes an issue)
- [ ] New feature (non-breaking change that adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] Documentation update

## Testing

Describe how you tested these changes:

- [ ] Unit tests pass
- [ ] Integration tests pass
- [ ] Manual testing completed
- [ ] Examples verified

## Screenshots (if applicable)

Add screenshots for GUI changes

## Checklist

- [ ] Code follows project style
- [ ] Self-reviewed the code
- [ ] Added tests for new functionality
- [ ] Updated documentation
- [ ] No breaking changes (or marked as such)
```

### 3. Review Process

#### Addressing Feedback

```bash
# Make requested changes
git add .
git commit -m "address review feedback: improve error handling"

# Push updates
git push origin your-branch
```

#### Code Review Focus Areas

- **Functionality**: Does it work as intended?
- **Code Quality**: Is it readable and maintainable?
- **Performance**: Any performance implications?
- **Security**: No security vulnerabilities?
- **Documentation**: Adequate documentation?

## Development Workflow

### Local Development

```bash
# Start EMQX for testing
docker run -d --name dev-emqx -p 1883:1883 -p 18083:18083 drsanti/emqx:latest

# Run console app for testing
cd console
python main.py

# Run GUI app for testing (separate terminal)
cd gui
source flet_env/bin/activate
python main.py

# Monitor logs
tail -f *.log
```

### Integration Testing

```bash
# Test complete workflow
# 1. Start broker
# 2. Start GUI
# 3. Start sensor simulator
# 4. Verify data flow
# 5. Test error scenarios
```

## Community Guidelines

### Communication

- Be respectful and inclusive
- Provide constructive feedback
- Help others learn and grow
- Follow the code of conduct

### Getting Help

- Check existing issues and documentation first
- Provide detailed problem descriptions
- Include system information and logs
- Be patient and respectful

### Recognition

Contributors will be:

- Listed in CONTRIBUTORS.md
- Mentioned in release notes
- Acknowledged in documentation

## Release Process

### Version Numbering

We follow [Semantic Versioning](https://semver.org/):

- `MAJOR.MINOR.PATCH`
- Major: Breaking changes
- Minor: New features (backward compatible)
- Patch: Bug fixes (backward compatible)

### Release Checklist

- [ ] All tests pass
- [ ] Documentation updated
- [ ] CHANGELOG.md updated
- [ ] Version numbers updated
- [ ] Release notes prepared
- [ ] Tag created and pushed

Thank you for contributing to the TERNION MQTT Demo project! Your contributions help make IoT and MQTT more accessible to developers worldwide. 🎉
