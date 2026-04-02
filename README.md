# 🧮 MCP Tool Server Python (FastMCP)

A robust, modular, and fully functional example of building a **Model Context Protocol (MCP)** server using Python and the `fastmcp` library. This project serves as an excellent foundation for understanding how to expose simple tools via the MCP protocol and intuitively interact with them using an MCP client.

---

## 🎯 Architecture Overview

The codebase is organized neatly to mimic a production environment, separating server logic from client execution:

```text
mcp-tool-server-python/
├── src/
│   ├── __init__.py
│   ├── server.py        # Defines the FastMCP Server and registers tools
│   └── client.py        # Instantiates the Client and runs interactions
├── main.py              # Application entry point
├── requirements.txt     # Project dependencies
├── .gitignore
└── README.md
```

## ✨ Key Features

- **Nested & Modular Setup:** Clean architecture separating `server` dependencies from `client` execution.
- **Dynamic Tool Discovery:** Clients can query the server at runtime to learn which tools and schemas are available.
- **Type-hinted Definitions:** Tools strictly rely on Python's native type hinting (`a: int, b: int`) allowing automatic schema generation.
- **Async Execution:** Asynchronous core flow using `asyncio` for non-blocking operations.

## 🛠 Required Prerequisites

- Python 3.9+ installed natively or within a Conda/Virtual environment.
- Git (for cloning this repository)

## 🚀 Quickstart Guide

### 1. Clone the Repository
```bash
git clone https://github.com/Mukkandi-Sridhar/mcp-tool-server-python.git
cd mcp-tool-server-python
```

### 2. Install Dependencies
It's recommended to utilize a virtual environment:
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

Install the required library (`fastmcp`):
```bash
pip install -r requirements.txt
```

### 3. Run the Application
Execute the `main.py` directly. This will invoke the client, which in turn spins up the server, discovers registered tools, and executes test mathematical operations.

```bash
python main.py
```

## 💻 Expected Output

Upon successful execution, the terminal will dynamically list registered tools and provide accurate mathematical outputs:

```text
Available tools:
- add
- subtract

Add Result: 15
Subtract Result: 7
```

## 🧠 What's Next? (Scaling for AI Agent Roles)

To turn this into an industry-grade LLM project, you can easily expand the `src/server.py` file to attach real-world logic inside the `@mcp.tool` definitions:
- **Database/Vector Search Tools:** Querying PostgreSQL / Pinecone for internal documents.
- **Web Browsing Agents:** Passing URL fetching abilities to an LLM.
- **File System Readers:** Parsing local PDF or configuration files.

## 📄 License
This codebase is released under the MIT License. Feel free to use it for personal applications or expand it for production workflows.
