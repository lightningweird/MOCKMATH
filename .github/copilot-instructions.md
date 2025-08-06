<!-- Use this file to provide workspace-specific custom instructions to Copilot. For more details, visit https://code.visualstudio.com/docs/copilot/copilot-customization#_use-a-githubcopilotinstructionsmd-file -->

# Mock Anomaly Detectors Project

This is a Python project for testing anomaly detection algorithms. The project provides:

- Simple, lightweight anomaly detectors for financial/time series data
- Pluggable detector architecture using a registry pattern
- Test detectors for system validation
- Easy integration with existing models

## Key Components

- **Detectors**: Functions that take data and return anomaly confidence scores (0-1)
- **Registry**: Central registry for easy detector discovery and access
- **Testing utilities**: Always/never detectors and chaos monkey for testing

## Code Style Guidelines

- Keep detectors simple and focused on single responsibility
- All detectors should return float values between 0 and 1
- Handle edge cases gracefully (empty data, insufficient data points)
- Include proper docstrings with Args and Returns sections
- Use defensive programming practices (avoid division by zero, etc.)

## Detector Interface

All detectors should follow this pattern:
```python
def my_detector(data):
    """Brief description of what this detector does
    
    Args:
        data: Input data (can be list of numbers or dicts)
        
    Returns:
        float: Anomaly confidence score (0-1)
    """
    # Implementation here
    return score
```
