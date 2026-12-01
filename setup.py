import setuptools

with open("README.md", "r") as fh:
    long_description = fh.read()

setuptools.setup(
    name="python-aidot",
    # Local build: 0.3.59 plus the receive_data timeout fix, until a release
    # carries it. "+braystone.1" still satisfies a "python-aidot==0.3.59" pin.
    version="0.3.59+braystone.1",
    author="aidotdev2024",
    url="https://github.com/Aidot-Development-Team/python-aidot",
    description="aidot control wifi lights",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=setuptools.find_packages(),
    install_requires=[
        "aiohttp",
        "cryptography",
        "dacite",
        "requests",
    ],
    classifiers=(
        "Programming Language :: Python :: 3.12",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ),
)
