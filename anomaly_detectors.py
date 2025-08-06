"""
STUPID SIMPLE TEST DETECTORS - Just to test the system works

This module provides various anomaly detection algorithms for testing purposes.
Each detector returns a confidence score between 0 and 1, where:
- 0 = no anomaly detected
- 1 = strong anomaly detected

Usage:
    from anomaly_detectors import bollinger_detector, rsi_detector, volume_spike_detector
    
    # Example data
    price_data = [100, 102, 101, 105, 103, 108, 110, 107, 112, 115]
    anomaly_score = bollinger_detector(price_data)
"""

import random


def bollinger_detector(data):
    """Detect if price is outside 2 standard deviations
    
    Args:
        data: List of price data (numbers) or list of dicts with 'price' key
        
    Returns:
        float: Anomaly confidence score (0-1)
    """
    if not data:
        return 0
    
    prices = [d.get('price', d) if isinstance(d, dict) else d for d in data[-20:]]
    if len(prices) < 20:
        return 0
    
    mean = sum(prices) / len(prices)
    std = (sum((x - mean) ** 2 for x in prices) / len(prices)) ** 0.5
    current = prices[-1]
    
    distance = abs(current - mean) / (std + 0.0001)  # Avoid division by zero
    return min(distance / 3, 1.0)  # Normalize to 0-1


def rsi_detector(data):
    """Detect overbought/oversold using basic RSI logic
    
    Args:
        data: List of price data (numbers) or list of dicts with 'price' key
        
    Returns:
        float: Anomaly confidence score (0-1)
    """
    if not data:
        return 0
    
    prices = [d.get('price', d) if isinstance(d, dict) else d for d in data[-14:]]
    if len(prices) < 2:
        return 0
    
    gains = sum(max(prices[i] - prices[i-1], 0) for i in range(1, len(prices)))
    losses = sum(max(prices[i-1] - prices[i], 0) for i in range(1, len(prices)))
    
    if losses == 0:
        return 1.0 if gains > 0 else 0
    
    rs = gains / losses
    rsi = 100 - (100 / (1 + rs))
    
    # Anomaly if RSI < 30 or > 70
    if rsi < 30 or rsi > 70:
        return abs(rsi - 50) / 50  # Normalize
    return 0


def volume_spike_detector(data):
    """Detect volume spikes
    
    Args:
        data: List of data with 'volume' key or defaults to 1000000
        
    Returns:
        float: Anomaly confidence score (0-1)
    """
    if not data:
        return 0
    
    volumes = [d.get('volume', 1000000) if isinstance(d, dict) else 1000000 for d in data[-10:]]
    if len(volumes) < 2:
        return 0
    
    avg_volume = sum(volumes[:-1]) / len(volumes[:-1])
    current_volume = volumes[-1]
    
    spike_ratio = current_volume / (avg_volume + 1)
    return min(spike_ratio / 3, 1.0) if spike_ratio > 1.5 else 0


def chaos_monkey_detector(data):
    """Random chaos - just for testing consensus
    
    Args:
        data: Any data (ignored)
        
    Returns:
        float: Random anomaly confidence score (0-1)
    """
    return random.random()  # Completely random 0-1


def always_anomaly_detector(data):
    """Always returns high confidence - for testing
    
    Args:
        data: Any data (ignored)
        
    Returns:
        float: Always returns 0.95
    """
    return 0.95


def never_anomaly_detector(data):
    """Never finds anomalies - for testing
    
    Args:
        data: Any data (ignored)
        
    Returns:
        float: Always returns 0.05
    """
    return 0.05


# Registry of all available detectors for easy plugin access
DETECTOR_REGISTRY = {
    'bollinger': bollinger_detector,
    'rsi': rsi_detector,
    'volume_spike': volume_spike_detector,
    'chaos_monkey': chaos_monkey_detector,
    'always_anomaly': always_anomaly_detector,
    'never_anomaly': never_anomaly_detector,
}


def get_detector(name):
    """Get a detector function by name
    
    Args:
        name (str): Name of the detector
        
    Returns:
        function: The detector function or None if not found
    """
    return DETECTOR_REGISTRY.get(name.lower())


def list_detectors():
    """Get list of available detector names
    
    Returns:
        list: List of available detector names
    """
    return list(DETECTOR_REGISTRY.keys())


if __name__ == "__main__":
    # Example usage
    test_data = [100, 102, 101, 105, 103, 108, 110, 107, 112, 115, 
                 118, 120, 122, 125, 123, 128, 130, 135, 140, 145]
    
    print("Mock Anomaly Detectors Test")
    print("=" * 30)
    
    for detector_name, detector_func in DETECTOR_REGISTRY.items():
        score = detector_func(test_data)
        print(f"{detector_name:15}: {score:.3f}")
