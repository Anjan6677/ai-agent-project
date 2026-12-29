from mcp.server.mcpserver import MCPServer
from tools import calculator, word_count, current_date

mcp = MCPServer("anjan-tools")

@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers"""
    return calculator(a, b)

@mcp.tool()
def count_words(text: str) -> int:
    """Count words in text"""
    return word_count(text)

@mcp.tool()
def today() -> str:
    """Get today's date"""
    return current_date()

if __name__ == "__main__":
    mcp.run()
