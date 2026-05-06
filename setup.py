from setuptools import setup


setup(
    name = 'custom_generators',
    version = '1.0.0',
    packages = [
        "custom_datasources",
        "custom_datasources.streaming",
        "strategies",
        "strategies.constants",
    ]
)