from setuptools import setup,find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="FLIPKART RECOMMENDER",
    version="0.0.1",
    author="Anurag",
    packages=find_packages(),
    install_requires = requirements,
)

# pip install -e .
# OR
# keep "" -e . " in rwquirements.txt , and then -> pip install -r requirements.txt