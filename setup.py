from setuptools import setup

setup(
    name="jsave",
    version="0.1.0",
    py_modules=["jsave"],
    install_requires=[],
    python_requires=">=3.8",
    url="https://github.com/fstroes/jsave",
    author="Frederik Stroes",
    description="Minimal library for sequential NDJSON logging with auto-backup and truncation",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)

