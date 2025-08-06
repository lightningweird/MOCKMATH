"""
Integration Examples for Trading Strategies

This file shows how to integrate the mock anomaly detectors
with your existing trading strategies or models.
"""

# Example 1: Direct import and usage
def example_basic_usage():
    """Basic usage example"""
    from anomaly_detectors import get_detector, list_detectors
    
    # Your price data
    price_data = [100, 102, 101, 105, 103, 108, 110, 107, 112, 115, 120, 125]
    
    # Use specific detector
    bollinger = get_detector('bollinger')
    if bollinger is None:
        print("Error: Bollinger detector not found")
        return False
        
    anomaly_score = bollinger(price_data)
    
    if anomaly_score > 0.5:
        print(f"⚠️ Anomaly detected! Score: {anomaly_score:.3f}")
        return True
    return False


# Example 2: Consensus-based detection
def example_consensus_detection(data, threshold=0.5, min_detectors=2):
    """Use multiple detectors for consensus-based anomaly detection"""
    from anomaly_detectors import DETECTOR_REGISTRY
    
    # Skip test detectors for real analysis
    real_detectors = {k: v for k, v in DETECTOR_REGISTRY.items() 
                     if k not in ['chaos_monkey', 'always_anomaly', 'never_anomaly']}
    
    anomaly_votes = 0
    scores = {}
    
    for name, detector in real_detectors.items():
        score = detector(data)
        scores[name] = score
        if score > threshold:
            anomaly_votes += 1
    
    consensus = anomaly_votes >= min_detectors
    return {
        'anomaly_detected': consensus,
        'votes': anomaly_votes,
        'total_detectors': len(real_detectors),
        'scores': scores
    }


# Example 3: Integration with trading signal
def example_trading_integration(price_data, volume_data=None):
    """Example of how to integrate with trading signals"""
    from anomaly_detectors import get_detector
    
    # Prepare data with volume if available
    if volume_data:
        data = [{'price': p, 'volume': v} for p, v in zip(price_data, volume_data)]
    else:
        data = price_data
    
    # Get detectors
    bollinger = get_detector('bollinger')
    rsi = get_detector('rsi')
    volume_spike = get_detector('volume_spike') if volume_data else None
    
    # Calculate scores with safety checks
    bollinger_score = bollinger(data) if bollinger else 0
    rsi_score = rsi(data) if rsi else 0
    volume_score = volume_spike(data) if volume_spike else 0
    
    # Trading logic
    signals = {
        'price_anomaly': bollinger_score > 0.6,
        'momentum_anomaly': rsi_score > 0.7,
        'volume_anomaly': volume_score > 0.5,
        'composite_score': (bollinger_score + rsi_score + volume_score) / 3
    }
    
    return signals


# Example 4: Custom detector wrapper
class AnomalyDetectorWrapper:
    """Wrapper class for easier integration with existing systems"""
    
    def __init__(self, detector_names=None):
        from anomaly_detectors import DETECTOR_REGISTRY, get_detector
        
        if detector_names is None:
            # Use only real detectors by default
            detector_names = ['bollinger', 'rsi', 'volume_spike']
        
        self.detectors = {name: get_detector(name) for name in detector_names 
                         if get_detector(name) is not None}
    
    def detect(self, data, return_individual=False):
        """Run all detectors and return results"""
        results = {}
        for name, detector in self.detectors.items():
            if detector is not None:
                results[name] = detector(data)
        
        if return_individual:
            return results
        
        # Return average score
        if not results:
            return 0.0
        return sum(results.values()) / len(results)
    
    def is_anomaly(self, data, threshold=0.5):
        """Simple boolean anomaly check"""
        return self.detect(data) > threshold


if __name__ == "__main__":
    # Test examples
    test_data = [100, 102, 101, 105, 103, 108, 110, 107, 112, 115, 130, 125]
    
    print("Integration Examples")
    print("=" * 40)
    
    # Basic usage
    print("1. Basic Usage:")
    is_anomaly = example_basic_usage()
    print(f"   Anomaly detected: {is_anomaly}")
    
    # Consensus detection
    print("\n2. Consensus Detection:")
    consensus = example_consensus_detection(test_data)
    print(f"   {consensus}")
    
    # Trading integration
    print("\n3. Trading Integration:")
    signals = example_trading_integration(test_data)
    print(f"   Signals: {signals}")
    
    # Wrapper class
    print("\n4. Wrapper Class:")
    detector = AnomalyDetectorWrapper(['bollinger', 'rsi'])
    score = detector.detect(test_data)
    is_anomaly = detector.is_anomaly(test_data)
    print(f"   Average Score: {score:.3f}, Is Anomaly: {is_anomaly}")
