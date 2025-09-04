def temperature_adjustment(external_temp, sunlight):
    """
    Calculates temperature adjustment based on external temperature and sunlight.
    Initial internal temperature is considered 0.
    Returns the temperature adjustment (can be positive, negative, or zero).
    """
    if external_temp < 15:
        if sunlight < 3000:
            return 5
        else:
            return 0
    elif 15 <= external_temp <= 25:
        if sunlight < 2000:
            return 3
        elif 2000 <= sunlight <= 4000:
            return 0
        else:  # sunlight > 4000
            return -2
    else:  # external_temp > 25
        if sunlight > 5000:
            return -4
        elif 3000 <= sunlight <= 5000:
            return -2
        else:
            return 0

def main():
    try:
        ext_temp = float(input("Enter external temperature (°C): "))
        sunlight = float(input("Enter sunlight (lux): "))

        adjustment = temperature_adjustment(ext_temp, sunlight)
        print(f"Temperature adjustment: {adjustment}°C")

    except ValueError:
        print("Error: Please enter valid numeric values for temperature and sunlight.")

# ----------------- TESTS -----------------

def test_below_15_low_sunlight():
    assert temperature_adjustment(10, 2500) == 5

def test_below_15_high_sunlight():
    assert temperature_adjustment(10, 3500) == 0

def test_15_to_25_low_sunlight():
    assert temperature_adjustment(20, 1500) == 3

def test_15_to_25_medium_sunlight():
    assert temperature_adjustment(20, 2500) == 0

def test_15_to_25_high_sunlight():
    assert temperature_adjustment(20, 4500) == -2

def test_above_25_very_high_sunlight():
    assert temperature_adjustment(30, 6000) == -4

def test_above_25_medium_sunlight():
    assert temperature_adjustment(30, 4000) == -2

def test_above_25_low_sunlight():
    assert temperature_adjustment(30, 2500) == 0

if __name__ == "__main__":
    main()
