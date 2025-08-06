"""
Test script for anomaly detectors

This script demonstrates how to use the various anomaly detectors
and shows their output on sample data.
"""

from anomaly_detectors import (
    DETECTOR_REGISTRY,
    get_detector,
    list_detectors,
    bollinger_detector,
    rsi_detector,
    volume_spike_detector
)


def generate_sample_data():
    """Generate sample financial-like data for testing"""
    # Normal trending data with some volatility
    base_data = [100, 102, 101, 105, 103, 108, 110, 107, 112, 115, 
                 118, 120, 122, 125, 123, 128, 130, 135, 140, 145]
    
    # Add some anomalous data points
    anomalous_data = base_data + [180, 185, 190, 160, 155]  # Price spike then drop
    
    # Data with volume information
    volume_data = [
        {'price': price, 'volume': 1000000 + (i * 10000)} 
        for i, price in enumerate(base_data)
    ]
    # Add volume spike
    volume_data.append({'price': 150, 'volume': 5000000})  # Volume anomaly
    
    return {
        'normal': base_data,
        'anomalous': anomalous_data,
        'with_volume': volume_data
    }


def test_all_detectors():
    """Test all registered detectors with sample data"""
    sample_data = generate_sample_data()
    
    print("Mock Anomaly Detectors Test Results")
    print("=" * 50)
    
    for data_name, data in sample_data.items():
        print(f"\nTesting with {data_name} data:")
        print("-" * 30)
        
        for detector_name in list_detectors():
            detector = get_detector(detector_name)
            if detector:
                score = detector(data)
                status = "🚨 ANOMALY" if score > 0.5 else "✅ Normal"
                print(f"{detector_name:15}: {score:.3f} {status}")
            else:
                print(f"{detector_name:15}: ERROR - Detector not found")


def test_specific_detector(detector_name, data):
    """Test a specific detector with custom data"""
    detector = get_detector(detector_name)
    if detector:
        score = detector(data)
        print(f"{detector_name} score: {score:.3f}")
        return score
    else:
        print(f"Detector '{detector_name}' not found")
        return None


if __name__ == "__main__":
    test_all_detectors()
    
    print("\n" + "=" * 50)
    print("Custom Test Example:")
    print("-" * 20)
    
    # Example of using specific detector
    custom_data = [10, 11, 10, 12, 11, 10, 50, 12, 11]  # Price spike at index 6
    print(f"Custom data: {custom_data}")
    test_specific_detector('bollinger', custom_data)
