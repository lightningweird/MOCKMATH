# Mock Anomaly Detectors

A collection of simple, lightweight anomaly detection algorithms designed for testing and integration with existing models. This project provides a pluggable architecture for anomaly detection with various detector implementations.

## Features

- **Multiple Detector Types**: Bollinger Bands, RSI, Volume Spike detection
- **Testing Utilities**: Chaos monkey, always/never detectors for system validation
- **Plugin Architecture**: Easy to integrate with existing models via registry pattern
- **Simple Interface**: All detectors return normalized confidence scores (0-1)

## Quick Start

```python
from anomaly_detectors import get_detector, list_detectors

# Get available detectors
print(list_detectors())
# ['bollinger', 'rsi', 'volume_spike', 'chaos_monkey', 'always_anomaly', 'never_anomaly']

# Use a specific detector
detector = get_detector('bollinger')
price_data = [100, 102, 101, 105, 103, 108, 110, 107, 112, 115]
anomaly_score = detector(price_data)
print(f"Anomaly confidence: {anomaly_score:.3f}")
```

## Detector Types

### Financial Detectors
- **`bollinger_detector`**: Detects prices outside 2 standard deviations
- **`rsi_detector`**: Identifies overbought/oversold conditions using RSI logic
- **`volume_spike_detector`**: Detects unusual volume spikes

### Testing Detectors
- **`chaos_monkey_detector`**: Returns random scores for testing consensus
- **`always_anomaly_detector`**: Always returns high confidence (0.95)
- **`never_anomaly_detector`**: Always returns low confidence (0.05)

## Data Format

Detectors accept flexible input formats:
- List of numbers: `[100, 102, 101, 105, ...]`
- List of dictionaries: `[{'price': 100, 'volume': 1000000}, ...]`

## Running Tests

```bash
python test_detectors.py
```

This will run all detectors on sample data and show their anomaly confidence scores.

## Integration

The detector registry makes it easy to integrate with existing models:

```python
from anomaly_detectors import DETECTOR_REGISTRY

# Get all detectors
all_detectors = DETECTOR_REGISTRY

# Use in your model
for name, detector_func in all_detectors.items():
    score = detector_func(your_data)
    if score > 0.5:
        print(f"Anomaly detected by {name}: {score:.3f}")
```

## Requirements

- Python 3.6+
- No external dependencies (uses only standard library)

## Project Structure

```
MOCKMATH/
├── anomaly_detectors.py    # Main detector implementations
├── test_detectors.py       # Test script and examples
├── README.md              # This file
└── .github/
    └── copilot-instructions.md  # GitHub Copilot instructions
```

## License

This is a mock/testing project - use as needed for your testing purposes.
