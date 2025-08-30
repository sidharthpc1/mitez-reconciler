from setuptools import setup, find_packages

setup(
    name="mitez",
    version="0.1.0",
    description="Mitez — fuzzy reconciliation for tabular data",
    packages=find_packages(exclude=("tests", "examples")),
    install_requires=["pandas", "openpyxl"],
    python_requires=">=3.8",
    author="Your Name",
    license="MIT",
)
