# utils.py - Tools and schemas used by the agent
# The duckduckgo_search package has been renamed to 'ddgs'
from ddgs import DDGS

def search_web(query):
    """Searches DuckDuckGo and returns top 3 results."""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=3))
        
        if not results:
            return "No web results found."
        
        # Format each result as 'Title: Snippet'
        formatted = [f"Title: {r['title']}\nSnippet: {r['body']}" for r in results]
        return "\n\n".join(formatted)
    except Exception as e:
        return f"Search error: {e}"


def calculate(expression):
    """Safely evaluates a basic math expression."""
    try:
        # eval with empty builtins is safe for basic math
        return str(eval(expression, {"__builtins__": {}}, {}))
    except Exception as e:
        return f"Calc error: {e}"


# Tool schemas tell the LLM what tools exist and how to call them
tools_schema = [
    {
        "type": "function",
        "function": {
            "name": "search_web",
            "description": "Search the web for real-time facts, news or information.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Search query"}
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Evaluate a math expression, e.g. '2 + 2' or '10 * 5'.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {"type": "string", "description": "Math expression to evaluate"}
                },
                "required": ["expression"],
            },
        },
    }
]

# Maps tool name (from LLM) -> Python function
available_tools = {
    "search_web": search_web,
    "calculate": calculate
}
