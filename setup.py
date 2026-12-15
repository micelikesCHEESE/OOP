"""Packaging information for MopPy."""

from pathlib import Path

from setuptools import find_packages, setup

README = (Path(__file__).parent / "README.md").read_text(encoding="utf-8")

setup(
    name="moppy",
    version="0.1.0",
    description="A Python data cleaning package.",
    long_description=README,
    long_description_content_type="text/markdown",
    author="Group G-2",
    url="https://github.com/micelikesCHEESE/OOP",
    license="MIT",
    packages=find_packages(include=["data_cleaning", "data_cleaning.*"]),
    python_requires=">=3.6",
    install_requires=[],
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
        "Topic :: Scientific/Engineering :: Information Analysis",
        "Topic :: Text Processing",
    ],
)
