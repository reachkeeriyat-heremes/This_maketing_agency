# BuildFlow Agent - Delay Prediction Test
"""Simple construction delay prediction model for testing."""

def predict_delay(location, weather, traffic_factor):
    """Predict construction delay percentage."""
    
    # Base delay
    base_delay = 10
    
    # Weather impact
    if weather.lower() in ['rain', 'storm']:
        base_delay += 20
    
    # Traffic factor
    if traffic_factor > 0.7:
        base_delay += 15
    
    # Location
    if 'urban' in location.lower():
        base_delay += 10
    
    return min(base_delay, 100)

if __name__ == "__main__":
    result = predict_delay("urban construction", "rain", 0.8)
    print(f"Delay prediction: {result}%")
