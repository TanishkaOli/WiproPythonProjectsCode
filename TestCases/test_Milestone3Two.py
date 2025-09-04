import pytest

# The function to test (copy this or import if separate)
def validate_device_setup(device_type, wifi_signal_strength, installation_location, firmware_version):
    valid_device_types = ["Smart Light", "Smart Thermostat", "Smart Lock"]
    valid_locations = ["Living Room", "Bedroom", "Kitchen"]

    if device_type not in valid_device_types:
        raise Exception("Invalid device type.")

    if wifi_signal_strength < 3:
        raise Exception("Wi-Fi signal strength is too weak.")

    if installation_location not in valid_locations:
        raise Exception("Invalid installation location.")

    if firmware_version < 2.0:
        raise Exception("Firmware version is outdated.")

    return (wifi_signal_strength * firmware_version) / 2

# Tests start here

def test_valid_input():
    assert validate_device_setup("Smart Light", 4, "Living Room", 2.5) == 5.0

def test_invalid_device_type():
    with pytest.raises(Exception) as excinfo:
        validate_device_setup("Smart Camera", 4, "Living Room", 2.5)
    assert "Invalid device type" in str(excinfo.value)

def test_weak_wifi():
    with pytest.raises(Exception) as excinfo:
        validate_device_setup("Smart Thermostat", 2, "Bedroom", 2.5)
    assert "Wi-Fi signal strength is too weak" in str(excinfo.value)

def test_invalid_location():
    with pytest.raises(Exception) as excinfo:
        validate_device_setup("Smart Lock", 4, "Garage", 2.5)
    assert "Invalid installation location" in str(excinfo.value)

def test_old_firmware():
    with pytest.raises(Exception) as excinfo:
        validate_device_setup("Smart Light", 4, "Kitchen", 1.9)
    assert "Firmware version is outdated" in str(excinfo.value)

def test_signal_quality_index_calculation():
    result = validate_device_setup("Smart Thermostat", 5, "Bedroom", 3.0)
    assert result == (5 * 3.0) / 2
