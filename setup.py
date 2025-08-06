"""Setup script for mock-anomaly-detectors package."""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="mock-anomaly-detectors",
    version="1.0.0",
    author="Trading Strategy Team",
    description="Simple, lightweight anomaly detection algorithms for testing purposes",
    long_description=long_description,
    long_description_content_type="text/markdown",
    py_modules=["anomaly_detectors"],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Office/Business :: Financial",
        "Topic :: Scientific/Engineering :: Information Analysis",
    ],
    python_requires=">=3.6",
    keywords="anomaly detection, financial data, testing, plugin",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/mock-anomaly-detectors/issues",
        "Source": "https://github.com/yourusername/mock-anomaly-detectors",
    },
)
