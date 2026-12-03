from setuptools import setup, find_packages

setup(
    name="asuran",
    version="0.0.1",
    description="A Python package (placeholder).",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="kactlabs",
    url="https://github.com/kactlabs/asuran",
    packages=find_packages(),
    python_requires=">=3.8",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
