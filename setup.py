from setuptools import setup

setup(
    name="agentmemory",
    version="0.1.0",
    py_modules=["agentmemory"],
    install_requires=[],
    entry_points={
        "console_scripts": [
            "agentmemory=agentmemory:main",
        ],
    },
)