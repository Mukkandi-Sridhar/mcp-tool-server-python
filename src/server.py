from fastmcp import FastMCP

# Create MCP Server
mcp = FastMCP(
    name="CalculatorServer",
    instructions="Provides simple math tools"
)

@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b
