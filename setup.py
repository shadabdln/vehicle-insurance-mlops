from setuptools import setup, find_packages

setup(
    name="src",
    version="0.0.1",
    author="Vikash Das",
    author_email="vikashdas770@gmail.com",
    packages=find_packages()
)
from setuptools import setup, find_packages

setup(
    name="src",
    version="0.1.0",
    author="Shadab Ansari",
    description="End-to-end MLOps pipeline for vehicle insurance cross-sell prediction",
    author_email="shadabahamed63@gmail.com",
    packages=find_packages(include=["src", "src.*"]),
)
