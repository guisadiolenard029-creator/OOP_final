"""Packaging information for coincise."""

from pathlib import Path

from setuptools import find_packages, setup

README = (Path(__file__).parent / "README.md").read_text(encoding="utf-8")

setup(
    name="coincise",
    version="0.1.0",
    description="Summarize daily expenses by category and by month.",
    long_description=README,
    long_description_content_type="text/markdown",
    author="Group DS2A-G5",
    url="https://github.com/guisadiolenard029-creator/OOP_final",
    license="MIT",
    packages=find_packages(include=["coincise", "coincise.*"]),
    python_requires=">=3.9",
    install_requires=[],
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
)
