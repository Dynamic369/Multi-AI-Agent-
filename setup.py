from setuptools import setup,find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="Multi AI Agent System",
    version="0.1",
    aurthor="Pradum Gupta",
    packages = find_packages(),
    install_requires = requirements,
)