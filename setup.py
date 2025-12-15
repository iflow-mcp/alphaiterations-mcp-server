from setuptools import setup, find_packages

with open("README.MD", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="alphaiterations-mcp-server",
    version="0.1.0",
    author="Alpha Iterations",
    author_email="info@alphaiterations.com",
    description="MCP Server with LangGraph Agent",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/iflow-mcp/alphaiterations-mcp-server",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.10",
    install_requires=[
        "fastmcp>=2.0",
        "langchain",
        "langgraph",
        "langchain-mcp-adapters",
        "httpx",
        "uvicorn",
        "openai",
        "requests",
        "python-dotenv",
        "setuptools>=61.0",
        "wheel",
    ],
    entry_points={
        "console_scripts": [
            "alphaiterations-mcp-server=mcp_server:main",
        ],
    },
)