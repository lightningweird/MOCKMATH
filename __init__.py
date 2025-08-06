"""
Mock Anomaly Detectors Package

A collection of simple anomaly detection algorithms for testing and integration.
"""

from .anomaly_detectors import (
    bollinger_detector,
    rsi_detector,
    volume_spike_detector,
    chaos_monkey_detector,
    always_anomaly_detector,
    never_anomaly_detector,
    DETECTOR_REGISTRY,
    get_detector,
    list_detectors
)

__version__ = "1.0.0"
__author__ = "Trading Strategy Team"

__all__ = [
    'bollinger_detector',
    'rsi_detector', 
    'volume_spike_detector',
    'chaos_monkey_detector',
    'always_anomaly_detector',
    'never_anomaly_detector',
    'DETECTOR_REGISTRY',
    'get_detector',
    'list_detectors'
]
