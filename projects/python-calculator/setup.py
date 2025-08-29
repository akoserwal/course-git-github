"""
Setup script for Python Calculator

This setup.py file demonstrates proper Python package configuration
and is used throughout the Git & GitHub course to show version control
of Python projects.
"""

from setuptools import setup, find_packages
import os

# Read README file for long description
def read_readme():
    """Read README.md file for package description."""
    try:
        with open("README.md", "r", encoding="utf-8") as fh:
            return fh.read()
    except FileNotFoundError:
        return "A Python calculator for learning Git and GitHub workflows."

# Read version from package
def get_version():
    """Extract version from package __init__.py."""
    version = {}
    with open(os.path.join("calculator", "__init__.py")) as fp:
        exec(fp.read(), version)
    return version.get('__version__', '1.0.0')

# Read requirements from file
def get_requirements():
    """Read requirements from requirements.txt."""
    try:
        with open("requirements.txt", "r") as f:
            requirements = f.read().splitlines()
        # Filter out comments and empty lines
        return [req for req in requirements if req and not req.startswith("#")]
    except FileNotFoundError:
        return ["pytest>=7.0.0"]

setup(
    name="python-calculator-git-course",
    version=get_version(),
    author="Git & GitHub Course",
    author_email="course@example.com",
    description="A Python calculator demonstrating Git and GitHub workflows",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/python-calculator",
    project_urls={
        "Bug Tracker": "https://github.com/yourusername/python-calculator/issues",
        "Documentation": "https://github.com/yourusername/python-calculator/docs",
        "Source Code": "https://github.com/yourusername/python-calculator",
    },
    packages=find_packages(exclude=["tests*"]),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Education",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Education",
        "Topic :: Software Development :: Version Control :: Git",
        "Topic :: Scientific/Engineering :: Mathematics",
    ],
    python_requires=">=3.8",
    install_requires=get_requirements(),
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
            "mypy>=1.0.0",
            "pre-commit>=3.0.0",
        ],
        "gui": [
            "tkinter",  # Usually included with Python
        ],
        "web": [
            "flask>=2.3.0",
            "fastapi>=0.95.0",
        ],
        "plotting": [
            "matplotlib>=3.7.0",
            "numpy>=1.24.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "calculator=main:main",
            "python-calc=main:main",
        ],
    },
    include_package_data=True,
    package_data={
        "calculator": ["*.txt", "*.md"],
    },
    keywords=[
        "calculator",
        "git",
        "github",
        "education",
        "mathematics",
        "version-control",
        "python",
        "learning",
    ],
    zip_safe=False,
)