# Minimal AI Agent

A lightweight Python application demonstrating how to build an AI agent using the Groq API. The agent can answer conversational questions or autonomously use tools (Web Search and Calculator) to gather information before generating a final response.

## Features

- **Tool Calling**: Autonomously decides when to use tools.
- **Web Search Tool**: Uses `ddgs` (DuckDuckGo Search) to fetch real-time web results.
- **Calculator Tool**: Safely evaluates mathematical expressions.
- **Groq Integration**: Powered by the fast `llama-3.1-8b-instant` model.

## Prerequisites

- Python 3.8+
- A Groq API key (get one at [console.groq.com](https://console.groq.com))

## Installation & Setup

1. **Clone or download the project**
   Navigate to the project directory:
   ```bash
   cd "Agent assignment"
   ```

2. **Install dependencies**
   Install the required Python packages from `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure the Environment**
   - Copy the `.env.example` file and rename it to `.env`.
   - Open `.env` and add your Groq API key:
     ```
     GROQ_API_KEY=your_actual_api_key_here
     ```

## Usage

Run the main application script:

```bash
python main.py
```

The terminal will prompt you for input. You can type natural language questions:

- **Direct Answer**: "What is the capital of France?"
- **Math Tool**: "What is 452 multiplied by 17?"
- **Search Tool**: "Who is the current Prime Minister of India?"
- **Exit**: Type `quit` or `exit` to close the application.

## Project Structure

- `main.py` - The entry point and interactive command-line interface.
- `agent.py` - Core logic for the agent, including the two-step API tool-calling loop.
- `utils.py` - Implementations of the Python tool functions (`search_web`, `calculate`) and their JSON schemas for the LLM.
- `.env` - Environment variables configuration (ignored by version control).
- `requirements.txt` - Project dependencies list.
